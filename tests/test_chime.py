import importlib.util
import io
import subprocess
import wave
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "chime", Path(__file__).parent.parent / "scripts" / "chime.py"
)
chime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chime)


def test_wav_is_short_and_valid():
    with wave.open(io.BytesIO(chime.make_wav())) as w:
        assert 0 < w.getnframes() / w.getframerate() < 2


@pytest.mark.skipif(chime.os.name == "nt", reason="Windows uses winsound")
def test_no_player_still_exits_cleanly(monkeypatch):
    monkeypatch.setattr(chime, "player", lambda: None)
    assert chime.main() == 0


@pytest.mark.skipif(chime.os.name == "nt", reason="Windows uses winsound")
def test_failing_player_still_exits_cleanly(monkeypatch):
    def fail(*args, **kwargs):
        raise subprocess.CalledProcessError(1, "player")

    monkeypatch.setattr(chime, "player", lambda: "player")
    monkeypatch.setattr(chime.subprocess, "run", fail)
    assert chime.main() == 0
