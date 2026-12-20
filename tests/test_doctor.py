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


def test_report_leaks_nothing(monkeypatch, capsys):
    noisy = "tool 1.2.3 /home/someone user@example.com laptop.example.com 192.168.1.5"
    monkeypatch.setattr(doctor, "run", lambda argv: (0, noisy))
    monkeypatch.setattr(doctor.shutil, "which", lambda tool: f"/home/someone/bin/{tool}")
    fake_git(monkeypatch, {"user.name": "Some One", "user.email": "user@example.com"})
    doctor.main(["--report", "--repo", "someone/private-lab"])
    out = capsys.readouterr().out
    assert "git: 1.2.3" in out and "main requires checks" in out
    for secret in ("someone", "Some One", "private-lab", "laptop", "192.168", "/home", "@"):
        assert secret not in out


@pytest.mark.parametrize("result", [(1, "error at /home/someone 9.9"), (0, "no version here")])
def test_unreadable_version_is_unknown(monkeypatch, result):
    monkeypatch.setattr(doctor.shutil, "which", lambda tool: tool)
    monkeypatch.setattr(doctor, "run", lambda argv: result)
    assert doctor.version_of("git") == "unknown"


def test_report_hides_the_name_of_an_unreadable_repo(monkeypatch):
    results = [(doctor.FAIL, "read someone/private-lab", "check the name")]
    monkeypatch.setattr(doctor, "run", lambda argv: (1, ""))
    out = doctor.report(results, "someone/private-lab")
    assert "read your repo" in out and "private-lab" not in out


def test_settings_that_are_not_utf8_do_not_crash(tmp_path):
    settings = tmp_path / "settings.json"
    settings.write_text('{"a": 1}', encoding="utf-16")
    assert doctor.check_manual_mode(settings)[0][0] == doctor.WARN


def test_report_never_shows_a_traceback(monkeypatch, capsys):
    def boom():
        raise RuntimeError("/home/someone")

    monkeypatch.setattr(doctor, "check_tools", boom)
    assert doctor.main(["--report"]) == 1
    captured = capsys.readouterr()
    assert captured.out == "doctor failed: RuntimeError\n" and captured.err == ""


def test_report_does_not_echo_a_bad_repo_name(capsys):
    assert doctor.main(["--report", "--repo", "/home/someone"]) == 2
    assert "someone" not in capsys.readouterr().err
