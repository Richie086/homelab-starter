import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

scripts = Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(scripts))
spec = importlib.util.spec_from_file_location("install_linux", scripts / "install_linux.py")
il = importlib.util.module_from_spec(spec)
spec.loader.exec_module(il)


@pytest.fixture(autouse=True)
def no_side_effects(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("ran a command")

    monkeypatch.setattr(subprocess, "run", boom)
    monkeypatch.setattr(il.urllib.request, "urlopen", boom)
    monkeypatch.setattr(il.os, "geteuid", lambda: 1000, raising=False)


def test_os_release_parses_quotes(tmp_path):
    f = tmp_path / "os-release"
    f.write_text('ID=ubuntu\nID_LIKE="debian"\nNAME="Ubuntu"\n')
    assert il.os_release(str(f))["NAME"] == "Ubuntu"


@pytest.mark.parametrize("info,expected", [
    ({"ID": "ubuntu"}, True),
    ({"ID": "linuxmint", "ID_LIKE": "ubuntu debian"}, True),
    ({"ID": "fedora", "ID_LIKE": "rhel"}, False),
    ({}, False),
])
def test_debian_detection(info, expected):
    assert il.is_debian_like(info) is expected


def test_refuses_non_debian(monkeypatch, capsys):
    monkeypatch.setattr(il, "os_release", lambda: {"ID": "fedora"})
    monkeypatch.setattr(il.os, "geteuid", lambda: 1000, raising=False)
    assert il.main(["--dry-run"]) == 2
    assert "Ubuntu and Debian" in capsys.readouterr().out


def test_refuses_root(monkeypatch, capsys):
    monkeypatch.setattr(il, "os_release", lambda: {"ID": "ubuntu"})
    monkeypatch.setattr(il.os, "geteuid", lambda: 0, raising=False)
    assert il.main(["--dry-run"]) == 2
    assert "not root" in capsys.readouterr().out


def test_dry_run_changes_nothing(monkeypatch, capsys):
    monkeypatch.setattr(il, "os_release", lambda: {"ID": "ubuntu"})
    monkeypatch.setattr(il.os, "geteuid", lambda: 1000, raising=False)
    assert il.main(["--dry-run"]) == 0  # any subprocess call would raise
    out = capsys.readouterr().out
    assert "nothing changed" in out and "VS Code" in out


def test_declining_changes_nothing(monkeypatch):
    monkeypatch.setattr(il, "os_release", lambda: {"ID": "ubuntu"})
    monkeypatch.setattr(il.os, "geteuid", lambda: 1000, raising=False)
    monkeypatch.setattr("builtins.input", lambda _: "n")
    assert il.main([]) == 1


def test_plan_order_and_opt_outs():
    names = il.build_plan(True, True).names()
    assert names[0] == "Update apt"
    assert names[-1].endswith("anthropic.claude-code")
    assert any("Chrome" in n for n in names) and any("Claude Code installer" in n for n in names)
    slim = il.build_plan(False, False).names()
    assert not any("Chrome" in n or "Claude Code installer" in n for n in slim)


def test_sources_pin_signing_keys():
    assert "signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg" in il.gh_source("amd64")
    assert "Signed-By: /etc/apt/keyrings/packages.microsoft.asc" in il.vscode_source()


def test_failed_step_reports_and_stops(monkeypatch, capsys):
    monkeypatch.setattr(il, "os_release", lambda: {"ID": "ubuntu"})
    monkeypatch.setattr(il.os, "geteuid", lambda: 1000, raising=False)
    plan = il.Plan()
    plan.add("first", lambda: (_ for _ in ()).throw(subprocess.CalledProcessError(1, "x")))
    plan.add("second", lambda: pytest.fail("ran after a failure"))
    monkeypatch.setattr(il, "build_plan", lambda *a: plan)
    assert il.main(["--yes"]) == 1
    assert "Failed: first" in capsys.readouterr().out
