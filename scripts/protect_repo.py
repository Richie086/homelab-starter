#!/usr/bin/env python3
"""Lock down a GitHub repo: pull requests required, auto-merge off, safer Actions and alerts.

Dry run unless --apply. Needs the GitHub CLI (gh), signed in as a repo admin.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ui

RULESET = "default-branch-integrity"
ACTIONS_APP_ID = 15368  # only GitHub Actions may report a required check
REPO = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]*)/[A-Za-z0-9_.-]+")


class GhError(Exception):
    pass


def build_ruleset(approvals: int, checks: list[str], signatures: bool) -> dict:
    rules = [
        {"type": "deletion"},
        {"type": "non_fast_forward"},
        {
            "type": "pull_request",
            "parameters": {
                "required_approving_review_count": approvals,
                "dismiss_stale_reviews_on_push": True,
                "require_code_owner_review": False,
                "require_last_push_approval": approvals > 0,
                "required_review_thread_resolution": True,
            },
        },
    ]
    if signatures:
        rules.append({"type": "required_signatures"})
    if checks:
        rules.append(
            {
                "type": "required_status_checks",
                "parameters": {
                    "required_status_checks": [
                        {"context": c, "integration_id": ACTIONS_APP_ID} for c in checks
                    ],
                    "strict_required_status_checks_policy": True,
                },
            }
        )
    return {
        "name": RULESET,
        "target": "branch",
        "enforcement": "active",
        "bypass_actors": [],
        "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        "rules": rules,
    }


def gh(method: str, path: str, body: dict | None = None):
    argv = ["gh", "api", "--method", method, path]
    if body is not None:
        argv += ["--input", "-"]
    try:
        result = subprocess.run(
            argv,
            input=None if body is None else json.dumps(body),
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
    except FileNotFoundError as exc:
        raise GhError("the GitHub CLI (gh) is not installed") from exc
    if result.returncode != 0:
        raise GhError(result.stderr.strip() or f"gh exited with {result.returncode}")
    return json.loads(result.stdout or "null")


def harden(repo: str) -> None:
    gh("PATCH", f"repos/{repo}", {"allow_auto_merge": False, "delete_branch_on_merge": True})
    # Workflows get a read-only token and can't approve pull requests.
    gh(
        "PUT",
        f"repos/{repo}/actions/permissions/workflow",
        {"default_workflow_permissions": "read", "can_approve_pull_request_reviews": False},
    )
    gh("PUT", f"repos/{repo}/vulnerability-alerts")
    # Secret scanning is free on public repos; private ones need a paid add-on.
    if gh("GET", f"repos/{repo}")["visibility"] == "public":
        on = {"status": "enabled"}
        scanning = {"secret_scanning": on, "secret_scanning_push_protection": on}
        gh("PATCH", f"repos/{repo}", {"security_and_analysis": scanning})


def approvals_of(ruleset: dict) -> int:
    for rule in ruleset.get("rules", []):
        if rule["type"] == "pull_request":
            return rule["parameters"]["required_approving_review_count"]
    return 0


def apply(repo: str, ruleset: dict, allow_weaker: bool = False) -> None:
    existing = gh("GET", f"repos/{repo}/rulesets?includes_parents=false&per_page=100")
    ident = next((r["id"] for r in existing if r["name"] == RULESET), None)
    if ident is not None and not allow_weaker:
        current = approvals_of(gh("GET", f"repos/{repo}/rulesets/{ident}"))
        if current > approvals_of(ruleset):
            raise GhError(
                f"the repo already requires {current} approval(s); "
                "pass --approvals to match, or --allow-weaker"
            )
    if ident is None:
        gh("POST", f"repos/{repo}/rulesets", ruleset)
    else:
        gh("PUT", f"repos/{repo}/rulesets/{ident}", ruleset)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("repo", help="owner/name")
    ap.add_argument(
        "--approvals",
        type=int,
        choices=range(3),
        default=0,
        help="approvals needed; 0 if you work alone (you can't approve your own PR)",
    )
    ap.add_argument(
        "--check", action="append", help="CI job that must pass; repeatable (default: ci)"
    )
    ap.add_argument(
        "--allow-weaker", action="store_true", help="lower an existing approval count"
    )
    ap.add_argument("--no-check", action="store_true", help="the repo has no CI yet")
    ap.add_argument("--no-signatures", action="store_true", help="commit signing isn't set up")
    ap.add_argument("--apply", action="store_true", help="make the change")
    args = ap.parse_args(argv)
    if not REPO.fullmatch(args.repo):
        print(f"error: expected owner/name, got {args.repo!r}", file=sys.stderr)
        return 1
    checks = [] if args.no_check else args.check or ["ci"]
    ruleset = build_ruleset(args.approvals, checks, not args.no_signatures)
    if not args.apply:
        print(ui.paint(f"Dry run. On {args.repo} this would turn auto-merge off, make the Actions token", ui.YELLOW, True))
        print("read-only, turn on Dependabot alerts (and secret scanning if public),")
        print("and set this ruleset:")
        print(json.dumps(ruleset, indent=2))
        print("Run again with --apply to do it.")
        return 0
    try:
        # These work on every plan, so do them before a ruleset that may be refused.
        harden(args.repo)
    except GhError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        apply(args.repo, ruleset, args.allow_weaker)
    except GhError as exc:
        print(f"error: {exc}", file=sys.stderr)
        print(
            "Auto-merge, Actions and alert settings were applied; the branch ruleset was NOT. "
            "Private repos need a paid GitHub plan for rulesets.",
            file=sys.stderr,
        )
        return 1
    print(ui.paint(f"Protected {args.repo}. Check it under Settings, Rules.", ui.GREEN, True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
