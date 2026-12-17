import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "doctor", Path(__file__).parent.parent / "scripts" / "doctor.py"
)
doctor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(doctor)


def states(results):
    return {name: state for state, name, _ in results}


def fake_git(monkeypatch, values):
    monkeypatch.setattr(doctor, "git_config", lambda key: values.get(key, ""))


def test_unset_git_identity_fails(monkeypatch):
    fake_git(monkeypatch, {})
    result = states(doctor.check_git())
    assert result["Git name"] == result["Git email"] == doctor.FAIL
    assert result["commit signing"] == doctor.WARN


def test_public_email_warns_and_is_never_printed(monkeypatch):
    fake_git(monkeypatch, {"user.name": "n", "user.email": "someone@example.com"})
    results = doctor.check_git()
    assert states(results)["Git email is private"] == doctor.WARN
    assert "someone@example.com" not in str(results)


@pytest.mark.parametrize(
    ("text", "state"),
    [
        ('{"claudeCode.initialPermissionMode": "default"}', "ok"),
        ('{\n// "claudeCode.initialPermissionMode": "default"\n}', "warn"),
        ('{"claudeCode.initialPermissionMode": "auto"}', "warn"),
        (None, "warn"),
    ],
)
def test_manual_mode(tmp_path, text, state):
    settings = tmp_path / "settings.json"
    if text is not None:
        settings.write_text(text, encoding="utf-8")
    assert doctor.check_manual_mode(settings)[0][0] == state


def test_unprotected_repo_fails(monkeypatch):
    monkeypatch.setattr(doctor, "run", lambda argv: (0, "" if "rules" in argv[2] else "true"))
    result = states(doctor.check_repo("owner/repo"))
    assert result["auto-merge off"] == result["main requires a pull request"] == doctor.FAIL


def test_unreadable_repo_fails_closed(monkeypatch):
    monkeypatch.setattr(doctor, "run", lambda argv: (1, ""))
    assert [r[0] for r in doctor.check_repo("owner/repo")] == [doctor.FAIL]


def test_repo_check_only_reads(monkeypatch):
    calls = []
    monkeypatch.setattr(doctor, "run", lambda argv: calls.append(argv) or (0, "false"))
    doctor.check_repo("owner/repo")
    assert calls and not any(flag in argv for argv in calls for flag in ("--method", "-X", "-f"))


@pytest.mark.parametrize("repo", ["repo", "a/b/c", "a/b?x=1"])
def test_refuses_bad_repo_names(repo, monkeypatch):
    monkeypatch.setattr(doctor, "run", lambda argv: pytest.fail("ran a command"))
    assert doctor.main(["--repo", repo]) == 2
