"""This repo is public: catch personal details and broken links."""

import ipaddress
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent.parent
FILES = [
    ROOT / f
    for f in subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard"],
        cwd=ROOT,
        capture_output=True,
        encoding="utf-8",
        check=True,
    ).stdout.splitlines()
]


def text_files():
    return [f for f in FILES if f.name != "uv.lock" and "tests" not in f.parts]


def read(f):
    return f.read_text(encoding="utf-8")


def test_no_personal_details():
    patterns = [r"[\w.+-]+@[\w-]+\.(?:com|net|org)\b", r"/home/[a-z]", r"[A-Za-z]:\\Users\\\w"]
    for f in text_files():
        for p in patterns:
            for m in re.finditer(p, read(f)):
                allowed = m.group() == "git@github.com" or m.group().endswith("@example.com")
                assert allowed, f"{f.name}: {m.group()}"


def test_only_example_addresses():
    generic = ("127.0.0.1", "192.168.1.", "192.168.0.0", "10.0.0.0", "172.16.0.0", "255.255.255.0")
    for f in text_files():
        for m in re.finditer(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", read(f)):
            ip = str(ipaddress.ip_address(m.group()))
            assert ip.startswith(generic), f"{f.name}: {ip}"


def test_relative_links_resolve():
    for f in (f for f in FILES if f.suffix == ".md"):
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", read(f)):
            if "://" not in target:
                assert (f.parent / target).exists(), f"{f.name}: {target}"


def test_reports_are_ignored():
    for path in ("reports/scan.md", ".setup/progress.md"):
        subprocess.run(["git", "check-ignore", "-q", path], cwd=ROOT, check=True)


def test_every_quiz_question_has_an_answer():
    quiz = read(ROOT / "docs/quiz.md")
    questions = re.findall(r"^\*\*\d+\. .+\*\*$", quiz, re.MULTILINE)
    answers = re.findall(r"<summary>Answer</summary>\n\n\S.*\n\n</details>", quiz)
    assert questions and len(questions) == len(answers)


def test_baseline_playbook_cannot_shut_you_out():
    play = read(ROOT / "templates/ansible/baseline.yml")
    order = [
        "Check that the firewall will not shut you out",
        "ansible.posix.authorized_key",
        "PasswordAuthentication no",
        "rule: allow",
        "state: enabled",
    ]
    positions = [play.index(step) for step in order]
    assert positions == sorted(positions)
    assert "validate: /usr/sbin/sshd -t -f %s" in play
