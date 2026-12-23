import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("ui", Path(__file__).parent.parent / "scripts" / "ui.py")
ui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui)


def test_plain_when_not_a_terminal(capsys):
    assert ui.color_on() is False  # pytest captures stdout
    assert ui.paint("x", ui.CYAN) == "x"
    assert ui.gradient("abc") == "abc"
    ui.step(1, 2, "name")
    assert "\x1b" not in capsys.readouterr().out


def test_no_color_env_wins(monkeypatch):
    monkeypatch.setattr(ui.sys.stdout, "isatty", lambda: True)
    monkeypatch.setenv("NO_COLOR", "1")
    assert ui.color_on() is False


def test_animation_can_be_switched_off(monkeypatch):
    monkeypatch.setattr(ui.sys.stdout, "isatty", lambda: True)
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "xterm")
    assert ui.anim_on() is True
    monkeypatch.setenv("HOMELAB_NO_ANIM", "1")
    assert ui.anim_on() is False and ui.color_on() is True


def test_progress_bar_bounds():
    assert ui.progress_bar(0, 4).count("█") == 0
    assert ui.progress_bar(4, 4).count("░") == 0


def test_scripts_stay_plain_when_piped(capsys, monkeypatch):
    # doctor's report is pasted into public issues: it must never carry escape codes.
    spec = importlib.util.spec_from_file_location("doctor", Path(__file__).parent.parent / "scripts" / "doctor.py")
    doctor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(doctor)
    monkeypatch.setattr(doctor, "check_tools", lambda: [("ok", "git", "")])
    monkeypatch.setattr(doctor, "check_git", lambda: [("warn", "x", "fix it")])
    monkeypatch.setattr(doctor, "check_manual_mode", lambda _: [])
    for flags in ([], ["--report"]):
        doctor.main(flags)
        assert "\x1b" not in capsys.readouterr().out
    monkeypatch.setattr(doctor.ui, "color_on", lambda: True)
    monkeypatch.setattr(doctor.ui, "anim_on", lambda: False)
    doctor.main(["--report"])
    assert "\x1b" not in capsys.readouterr().out
