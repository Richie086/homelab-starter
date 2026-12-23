"""Neon terminal styling shared by the scripts here. Standard library only.

Colour and animation switch themselves off when output isn't a terminal, when
NO_COLOR is set, or when HOMELAB_NO_ANIM is set (animation only). Nothing here
hides or delays an error message.

Preview:  python3 scripts/ui.py --demo
"""

import os
import random
import sys
import time

CYAN = (0, 240, 255)
MAGENTA = (255, 43, 214)
YELLOW = (252, 238, 10)
GREEN = (57, 255, 20)
RED = (255, 60, 90)
DIM = (120, 120, 150)
_BASIC = {CYAN: "36", MAGENTA: "35", YELLOW: "33", GREEN: "32", RED: "31", DIM: "90"}


def color_on() -> bool:
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ and os.environ.get("TERM") != "dumb"


def anim_on() -> bool:
    return color_on() and "HOMELAB_NO_ANIM" not in os.environ


def _truecolor() -> bool:
    return os.environ.get("COLORTERM", "") in ("truecolor", "24bit")


def paint(text: str, rgb: tuple[int, int, int], bold: bool = False) -> str:
    if not color_on():
        return text
    code = "38;2;{};{};{}".format(*rgb) if _truecolor() else _BASIC.get(rgb, "37")
    return f"\x1b[{'1;' if bold else ''}{code}m{text}\x1b[0m"


def gradient(text: str, a=CYAN, b=MAGENTA) -> str:
    if not color_on():
        return text
    if not _truecolor():
        half = len(text) // 2
        return paint(text[:half], a, True) + paint(text[half:], b, True)
    n = max(len(text) - 1, 1)
    out = []
    for i, ch in enumerate(text):
        t = i / n
        rgb = tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))
        out.append(f"\x1b[1;38;2;{rgb[0]};{rgb[1]};{rgb[2]}m{ch}")
    return "".join(out) + "\x1b[0m"


def _sleep(seconds: float) -> None:
    if anim_on():
        time.sleep(seconds)


def banner(title: str, subtitle: str = "") -> None:
    inner = max(len(title), len(subtitle)) + 6
    lines = [
        "╔" + "═" * inner + "╗",
        "║" + title.center(inner) + "║",
    ]
    if subtitle:
        lines.append("║" + subtitle.center(inner) + "║")
    lines.append("╚" + "═" * inner + "╝")
    print()
    for line in lines:
        print(gradient(line))
        _sleep(0.07)
    print(paint("  ░▒▓█ neon mode " + ("on" if color_on() else "off") + " █▓▒░", DIM))


def progress_bar(i: int, n: int, width: int = 24) -> str:
    filled = round(width * i / max(n, 1))
    return paint("█" * filled, CYAN) + paint("░" * (width - filled), DIM) + paint(f" {i}/{n}", DIM)


def step(i: int, n: int, name: str) -> None:
    print()
    if anim_on():
        for _ in range(3):
            noise = "".join(random.choice("▓▒░#%&@") if random.random() < 0.35 else c for c in name)
            sys.stdout.write("\r\x1b[2K" + paint(f"▌ {i:02d}/{n:02d} ▸ ", MAGENTA, True) + paint(noise, CYAN))
            sys.stdout.flush()
            time.sleep(0.05)
        sys.stdout.write("\r\x1b[2K")
    print(paint(f"▌ {i:02d}/{n:02d} ▸ ", MAGENTA, True) + paint(name, CYAN, True))
    print("  " + progress_bar(i - 1, n))


def ok(msg: str) -> None:
    print(paint("  ✔ ", GREEN, True) + msg)


def info(msg: str) -> None:
    print(paint("  ▸ ", CYAN) + msg)


def warn(msg: str) -> None:
    print(paint("  ⚠ ", YELLOW, True) + msg)


def fail(msg: str) -> None:
    print(paint("  ✖ ", RED, True) + msg)


if __name__ == "__main__":
    if "--demo" not in sys.argv:
        sys.exit(__doc__)
    banner("HOMELAB // STARTER", "linux installer")
    plan = ["Update apt", "Install git, python3, pipx", "Add GitHub's repository", "Install VS Code"]
    print()
    for i, name in enumerate(plan, 1):
        info(f"{i}. {name}")
    for i, name in enumerate(plan, 1):
        step(i, len(plan), name)
        _sleep(0.4)
        ok("done")
    warn("example warning")
    fail("example failure")
    print("\n" + gradient("  SYSTEM READY  ") + "\n")
