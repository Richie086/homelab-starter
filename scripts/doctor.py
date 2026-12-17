#!/usr/bin/env python3
"""Check the setup and say what to fix. Reads only; changes nothing.

Never prints keys, tokens or your email address.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

OK, WARN, FAIL = "ok", "warn", "FAIL"
REPO = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]*)/[A-Za-z0-9_.-]+")


def run(argv: list[str]) -> tuple[int, str]:
    try:
        result = subprocess.run(
            argv, capture_output=True, encoding="utf-8", errors="replace", check=False, timeout=30
        )
    except (OSError, subprocess.TimeoutExpired):
        return 127, ""
    return result.returncode, result.stdout.strip()


def git_config(key: str) -> str:
    code, out = run(["git", "config", "--global", "--get", key])
    return out if code == 0 else ""


def vscode_settings() -> Path:
    if os.name == "nt":
        return Path(os.environ.get("APPDATA", "")) / "Code" / "User" / "settings.json"
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/Code/User/settings.json"
    return Path.home() / ".config/Code/User/settings.json"


def check_tools() -> list[tuple[str, str, str]]:
    results = []
    version = ".".join(map(str, sys.version_info[:2]))
    state = OK if sys.version_info >= (3, 10) else FAIL
    results.append((state, f"Python {version}", "install Python 3.10 or later"))
    for tool, needed in [("git", FAIL), ("gh", FAIL), ("nmap", WARN), ("pre-commit", WARN)]:
        found = shutil.which(tool) is not None
        results.append((OK if found else needed, tool, f"install {tool} (see your system's page)"))
    if shutil.which("gh"):
        signed_in = run(["gh", "auth", "status"])[0] == 0
        results.append((OK if signed_in else WARN, "signed in to GitHub", "run: gh auth login"))
    return results


def check_git() -> list[tuple[str, str, str]]:
    email = git_config("user.email")
    signing = (
        git_config("commit.gpgsign") == "true"
        and git_config("gpg.format") == "ssh"
        and bool(git_config("user.signingkey"))
    )
    private = email.endswith("@users.noreply.github.com")
    return [
        (OK if git_config("user.name") else FAIL, "Git name", "set user.name"),
        (OK if email else FAIL, "Git email", "set user.email"),
        (OK if private else WARN, "Git email is private", "use your GitHub noreply address"),
        (OK if signing else WARN, "commit signing", "see docs/keys.md"),
    ]


def check_manual_mode(settings: Path) -> list[tuple[str, str, str]]:
    try:
        text = settings.read_text(encoding="utf-8")
    except OSError:
        text = ""
    live = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("//"))
    manual = re.search(r'"claudeCode\.initialPermissionMode"\s*:\s*"default"', live)
    return [(OK if manual else WARN, "new chats start in Manual", "see docs/working-with-claude.md")]


def check_repo(repo: str) -> list[tuple[str, str, str]]:
    fix = f"run: protect_repo.py {repo}"
    code, automerge = run(["gh", "api", f"repos/{repo}", "-q", ".allow_auto_merge"])
    if code != 0:
        return [(FAIL, f"read {repo}", "check the name and that gh is signed in")]
    code, rules = run(["gh", "api", f"repos/{repo}/rules/branches/main", "-q", ".[].type"])
    types = set(rules.split()) if code == 0 else set()
    return [
        (OK if automerge == "false" else FAIL, "auto-merge off", fix),
        (OK if "pull_request" in types else FAIL, "main requires a pull request", fix),
        (OK if "non_fast_forward" in types else FAIL, "main refuses force-push", fix),
        (OK if "required_status_checks" in types else WARN, "main requires checks", fix),
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", help="owner/name: also check that repo's protection")
    args = ap.parse_args(argv)
    if args.repo and not REPO.fullmatch(args.repo):
        print(f"error: expected owner/name, got {args.repo!r}", file=sys.stderr)
        return 2
    results = check_tools() + check_git() + check_manual_mode(vscode_settings())
    if args.repo:
        results += check_repo(args.repo)
    for state, name, fix in results:
        print(f"{state:4}  {name}" + ("" if state == OK else f"  ->  {fix}"))
    return 1 if any(state == FAIL for state, _, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
