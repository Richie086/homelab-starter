#!/usr/bin/env python3
"""Compare the two newest scans of a network and list new and missing devices.

Reads the reports that scan.py saved. Sends and changes nothing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ui

REPORTS = Path(__file__).resolve().parent.parent / "reports"
HEADER = "# Network inventory: "


class CheckupError(Exception):
    pass


def clean(value: object) -> str:
    """Device-supplied text: printable only, no Markdown or HTML syntax, capped."""
    return "".join(c for c in str(value or "") if c.isprintable() and c not in "|<>[]`*\\!")[:80]


def subnet_of(report: Path) -> str:
    """The subnet a .json report covers, from the .md saved beside it."""
    try:
        first = report.with_suffix(".md").read_text(encoding="utf-8").split("\n", 1)[0]
    except (OSError, UnicodeDecodeError):
        return ""
    return first[len(HEADER) :].strip() if first.startswith(HEADER) else ""


def load(report: Path) -> list[dict]:
    try:
        hosts = json.loads(report.read_text(encoding="utf-8"))
        if not isinstance(hosts, list) or not all(
            isinstance(h, dict) and isinstance(h.get("ip"), str) for h in hosts
        ):
            raise ValueError
    except (OSError, ValueError, TypeError) as exc:
        raise CheckupError(f"{report.name} is not a readable scan report") from exc
    return hosts


def latest_pair(folder: Path, wanted: str = "") -> tuple[Path, Path, str]:
    """The two newest reports of a subnet: the given one, else the newest report's."""
    reports = sorted(
        (p for p in folder.glob("scan-*.json") if re.fullmatch(r"scan-\d{8}-\d{6}", p.stem)),
        reverse=True,
    )
    net = wanted or (subnet_of(reports[0]) if reports else "")
    same = [p for p in reports if net and subnet_of(p) == net]
    if len(same) < 2:
        raise CheckupError(
            f"found {len(same)} scan(s) of {clean(net) or 'a known subnet'}; need two. "
            "Run scan.py again, or name another subnet"
        )
    return same[1], same[0], net


def compare(old: list[dict], new: list[dict]) -> tuple[list[dict], list[dict]]:
    """Return (new devices, missing devices).

    A device is the same if its MAC address matches. The IP address is used
    only when one of the two scans has no MAC for it and the names don't differ.
    """

    def value(host: dict, key: str) -> str:
        return str(host.get(key) or "").lower()

    def same_mac(a: dict, b: dict) -> bool:
        return bool(value(a, "mac")) and value(a, "mac") == value(b, "mac")

    def same_mac_and_ip(a: dict, b: dict) -> bool:
        return same_mac(a, b) and a["ip"] == b["ip"]

    def same_address(a: dict, b: dict) -> bool:
        names = value(a, "hostname"), value(b, "hostname")
        return (
            a["ip"] == b["ip"]
            and not (value(a, "mac") and value(b, "mac"))
            and (not all(names) or names[0] == names[1])
        )

    missing, added = list(old), list(new)
    # Surest match first, so a repeater sharing one MAC can't take another's place.
    for matches in (same_mac_and_ip, same_mac, same_address):
        for host in list(added):
            found = next((o for o in missing if matches(o, host)), None)
            if found:
                missing.remove(found)
                added.remove(host)
    return added, missing


def describe(host: dict) -> str:
    parts = [clean(host.get(k)) for k in ("ip", "hostname", "vendor", "mac")]
    return "  " + "  ".join(p for p in parts if p)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("subnet", nargs="?", default="", help="default: the newest scan's subnet")
    args = ap.parse_args(argv)
    # Device names may not fit the console's encoding, above all on Windows.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    try:
        older, newer, net = latest_pair(REPORTS, args.subnet)
        old, new = load(older), load(newer)
    except CheckupError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    added, missing = compare(old, new)
    print(ui.paint(f"{clean(net)}: {older.stem} compared with {newer.stem}", ui.CYAN, True))
    for title, hosts in (("New", added), ("Missing", missing)):
        print(ui.paint(f"{title} devices: {len(hosts)}", ui.GREEN if title == "New" else ui.YELLOW, True))
        for host in hosts:
            print(describe(host))
    # The scanning computer never has a MAC in its own scan, so one is normal.
    if any(sum(not h.get("mac") for h in scan) > 1 for scan in (old, new)):
        print(
            "Some devices have no MAC address. A device that changed address can look new, "
            "and a new one that took an old address can be missed."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
