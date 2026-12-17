#!/usr/bin/env python3
"""Play a short chime. Used when Claude finishes, and for timed reminders.

The sound is generated here, so there is nothing to download. Always exits 0,
so a missing audio player never gets in Claude's way.
"""

from __future__ import annotations

import io
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

RATE = 22050


def make_wav(notes: tuple[float, ...] = (660.0, 880.0), seconds: float = 0.25) -> bytes:
    frames = bytearray()
    for freq in notes:
        count = int(RATE * seconds)
        for i in range(count):
            fade = min(1.0, i / 400, (count - i) / 2000)
            sample = 0.3 * fade * math.sin(2 * math.pi * freq * i / RATE)
            frames += struct.pack("<h", int(sample * 32767))
    out = io.BytesIO()
    with wave.open(out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(bytes(frames))
    return out.getvalue()


def player() -> str | None:
    names = ["afplay"] if sys.platform == "darwin" else ["pw-play", "paplay", "aplay"]
    return next((found for n in names if (found := shutil.which(n))), None)


def play(data: bytes) -> bool:
    if os.name == "nt":
        import winsound

        winsound.PlaySound(data, winsound.SND_MEMORY)
        return True
    command = player()
    if command is None:
        return False
    # A private, freshly named file: never a predictable path in a shared folder.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "chime.wav"
        path.write_bytes(data)
        try:
            subprocess.run([command, str(path)], check=True, timeout=10, capture_output=True)
        except (OSError, subprocess.SubprocessError):
            return False
    return True


def main() -> int:
    try:
        played = play(make_wav())
    except (OSError, RuntimeError):
        played = False
    if not played:
        print("chime: no working audio player", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
