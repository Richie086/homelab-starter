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
        if not all(isinstance(h, dict) and isinstance(h.get("ip"), str) for h in hosts):
            raise ValueError
    except (OSError, ValueError, TypeError) as exc:
        raise CheckupError(f"{report.name} is not a readable scan report") from exc
    return hosts


def latest_pair(folder: Path) -> tuple[Path, Path, str]:
    """The newest report and the one before it that covers the same subnet."""
    reports = sorted(
        (p for p in folder.glob("scan-*.json") if re.fullmatch(r"scan-\d{8}-\d{6}", p.stem)),
        reverse=True,
    )
    if reports:
        net = subnet_of(reports[0])
        for older in reports[1:]:
            if net and subnet_of(older) == net:
                return older, reports[0], net
    raise CheckupError("need two scans of the same subnet; run scan.py again")


def compare(old: list[dict], new: list[dict]) -> tuple[list[dict], list[dict]]:
    """Return (new devices, missing devices).

    A device is the same if its MAC address matches. The IP address is used
    only when one of the two scans has no MAC for it.
    """

    def mac(host: dict) -> str:
        return str(host.get("mac") or "").lower()

    missing = list(old)
    unmatched = []
    for host in new:
        same = next((o for o in missing if mac(host) and mac(o) == mac(host)), None)
        if same:
            missing.remove(same)
        else:
            unmatched.append(host)
    added = []
    for host in unmatched:
        same = next(
            (o for o in missing if o["ip"] == host["ip"] and not (mac(o) and mac(host))), None
        )
        if same:
            missing.remove(same)
        else:
            added.append(host)
    return added, missing


def describe(host: dict) -> str:
    parts = [clean(host.get(k)) for k in ("ip", "hostname", "vendor", "mac")]
    return "  " + "  ".join(p for p in parts if p)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.parse_args(argv)
    try:
        older, newer, net = latest_pair(REPORTS)
        old, new = load(older), load(newer)
    except CheckupError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    added, missing = compare(old, new)
    print(f"{clean(net)}: {older.stem} compared with {newer.stem}")
    for title, hosts in (("New", added), ("Missing", missing)):
        print(f"{title} devices: {len(hosts)}")
        for host in hosts:
            print(describe(host))
    if not all(h.get("mac") for h in old + new):
        print("Some devices have no MAC address, so an address change can look like a new device.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
