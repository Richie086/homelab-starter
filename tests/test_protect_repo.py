import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "protect", Path(__file__).parent.parent / "scripts" / "protect_repo.py"
)
protect = importlib.util.module_from_spec(spec)
spec.loader.exec_module(protect)


def rules(ruleset):
    return {r["type"]: r.get("parameters") for r in ruleset["rules"]}


def fake_gh(calls, existing=(), current=None, visibility="private", refuse_rulesets=False):
    def fake(verb, path, body=None):
        calls.append((verb, path, body))
        if "rulesets" in path:
            if refuse_rulesets:
                raise protect.GhError("upgrade your plan")
            return (current or {"rules": []}) if path.endswith("/rulesets/7") else list(existing)
        return {"visibility": visibility}

    return fake


EXISTING = [{"id": 7, "name": protect.RULESET}]


def test_ruleset_has_no_bypass_and_requires_pr():
    ruleset = protect.build_ruleset(0, ["ci"], True)
    assert ruleset["bypass_actors"] == []
    assert set(rules(ruleset)) == {
        "deletion",
        "non_fast_forward",
        "pull_request",
        "required_signatures",
        "required_status_checks",
    }


def test_checks_are_pinned_to_github_actions():
    params = rules(protect.build_ruleset(0, ["ci", "windows"], True))["required_status_checks"]
    assert [c["context"] for c in params["required_status_checks"]] == ["ci", "windows"]
    assert {c["integration_id"] for c in params["required_status_checks"]} == {15368}


def test_approval_covers_the_last_push():
    params = rules(protect.build_ruleset(1, [], False))["pull_request"]
    assert params["required_approving_review_count"] == 1
    assert params["require_last_push_approval"] is True


def test_dry_run_calls_nothing(monkeypatch):
    monkeypatch.setattr(protect, "gh", lambda *a: pytest.fail("gh ran"))
    assert protect.main(["owner/repo"]) == 0


@pytest.mark.parametrize("repo", ["repo", "a/b/c", "../x", "a/b?x=1", "-a/b"])
def test_refuses_bad_repo_names(repo, monkeypatch):
    monkeypatch.setattr(protect, "gh", lambda *a: pytest.fail("gh ran"))
    assert protect.main(["--apply", "--", repo]) == 1


@pytest.mark.parametrize(("existing", "method"), [([], "POST"), (EXISTING, "PUT")])
def test_apply_disables_auto_merge_and_upserts(existing, method, monkeypatch):
    calls = []
    monkeypatch.setattr(protect, "gh", fake_gh(calls, existing))
    assert protect.main(["owner/repo", "--apply"]) == 0
    assert calls[0][2]["allow_auto_merge"] is False
    assert [v for v, p, _ in calls if "rulesets" in p][-1] == method


def test_reports_failure(monkeypatch):
    def fail(*args):
        raise protect.GhError("forbidden")

    monkeypatch.setattr(protect, "gh", fail)
    assert protect.main(["owner/repo", "--apply"]) == 1


@pytest.mark.parametrize(
    ("flags", "code", "written"), [([], 1, False), (["--allow-weaker"], 0, True)]
)
def test_will_not_lower_approvals_by_accident(flags, code, written, monkeypatch):
    calls = []
    current = protect.build_ruleset(1, [], False)
    monkeypatch.setattr(protect, "gh", fake_gh(calls, EXISTING, current))
    assert protect.main(["owner/repo", "--apply", *flags]) == code
    assert any(v == "PUT" and "rulesets" in p for v, p, _ in calls) is written


def test_hardening_happens_even_if_the_ruleset_is_refused(monkeypatch):
    calls = []
    monkeypatch.setattr(protect, "gh", fake_gh(calls, refuse_rulesets=True))
    assert protect.main(["owner/repo", "--apply"]) == 1
    assert any(p == "repos/owner/repo/actions/permissions/workflow" for _, p, _ in calls)


@pytest.mark.parametrize(("visibility", "scans"), [("public", True), ("private", False)])
def test_harden_locks_actions_and_scans_public_repos(visibility, scans, monkeypatch):
    calls = []
    monkeypatch.setattr(protect, "gh", fake_gh(calls, visibility=visibility))
    protect.harden("owner/repo")
    bodies = [b for _, _, b in calls if b]
    assert {"default_workflow_permissions": "read", "can_approve_pull_request_reviews": False} in bodies
    assert any("security_and_analysis" in b for b in bodies) is scans
