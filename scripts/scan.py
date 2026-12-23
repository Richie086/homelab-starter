#!/usr/bin/env python3
"""Inventory a private IPv4 network with nmap and save a local report."""

from __future__ import annotations

import argparse
import ipaddress
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ui

PRIVATE = [ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")]
MAX_ADDRESSES = 1024
REPORTS = Path(__file__).resolve().parent.parent / "reports"
WINDOWS = os.name == "nt"


class ScanError(Exception):
    pass


def validate_target(text: str) -> ipaddress.IPv4Network:
    try:
        net = ipaddress.IPv4Network(text, strict=False)
    except ValueError as exc:
        raise ScanError(f"not an IPv4 address or subnet: {text!r}") from exc
    if not any(net.subnet_of(p) for p in PRIVATE):
        raise ScanError(f"{net} is not a private network; only scan your own LAN")
    if net.num_addresses > MAX_ADDRESSES:
        raise ScanError(f"{net} is too large; use /22 or smaller")
    return net


def clean(text: str | None) -> str:
    """Device-supplied text: printable only, no Markdown or HTML syntax, capped."""
    kept = "".join(c for c in text or "" if c.isprintable() and c not in "|<>[]`*\\!")
    return kept[:80]


def parse(xml_text: str) -> list[dict]:
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise ScanError("nmap returned unreadable output") from exc
    hosts = []
    for host in root.findall("host"):
        status = host.find("status")
        if status is None or status.get("state") != "up":
            continue
        addrs = {a.get("addrtype"): a for a in host.findall("address")}
        if "ipv4" not in addrs:
            continue
        name = host.find("hostnames/hostname")
        mac = addrs.get("mac")
        services = []
        for port in host.findall("ports/port"):
            state = port.find("state")
            if state is None or state.get("state") != "open":
                continue
            svc = port.find("service")
            info = {} if svc is None else svc.attrib
            product = " ".join(v for v in (info.get("product"), info.get("version")) if v)
            services.append(
                {
                    "port": int(port.get("portid")),
                    "name": clean(info.get("name")),
                    "product": clean(product),
                }
            )
        hosts.append(
            {
                "ip": str(ipaddress.IPv4Address(addrs["ipv4"].get("addr"))),
                "hostname": clean(None if name is None else name.get("name")),
                "mac": "" if mac is None else clean(mac.get("addr")),
                "vendor": "" if mac is None else clean(mac.get("vendor")),
                "services": services,
            }
        )
    if not hosts:
        raise ScanError("no live hosts found; check the subnet")
    return sorted(hosts, key=lambda h: ipaddress.IPv4Address(h["ip"]))


def to_markdown(net: str, hosts: list[dict], when: str) -> str:
    lines = [
        f"# Network inventory: {net}",
        "",
        f"Scanned {when}. {len(hosts)} devices answered.",
        "Names come from the devices and may be wrong.",
        "",
        "| IP | Hostname | Vendor | MAC | Open ports | What it is |",
        "|---|---|---|---|---|---|",
    ]
    for h in hosts:
        ports = ", ".join(
            f"{s['port']} {s['name']}" + (f" ({s['product']})" if s["product"] else "")
            for s in h["services"]
        )
        lines.append(f"| {h['ip']} | {h['hostname']} | {h['vendor']} | {h['mac']} | {ports} | |")
    return "\n".join(lines) + "\n"


def run_nmap(net: ipaddress.IPv4Network, sudo: bool) -> str:
    if not shutil.which("nmap"):
        raise ScanError("nmap is not installed or not on PATH (see the install page for your system in docs/)")
    argv = ["nmap", "-sV", "--version-light", "--top-ports", "100", "-oX", "-", str(net)]
    if sudo:
        argv.insert(0, "sudo")
    result = subprocess.run(
        argv, capture_output=True, encoding="utf-8", errors="replace", check=False
    )
    if result.returncode != 0:
        raise ScanError(f"nmap failed with exit code {result.returncode}: {result.stderr.strip()}")
    return result.stdout


def write_private(path: Path, text: str) -> None:
    # The mode protects the file on Linux and macOS; Windows relies on the folder's permissions.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("subnet", help="your LAN, e.g. 192.168.1.0/24")
    ap.add_argument("--sudo", action="store_true", help="Linux/macOS: get MAC addresses via sudo")
    args = ap.parse_args(argv)
    try:
        if args.sudo and WINDOWS:
            raise ScanError("--sudo is for Linux and macOS; on Windows use an Administrator terminal")
        net = validate_target(args.subnet)
        print(f"Scanning {net}; this can take a few minutes...", file=sys.stderr)
        hosts = parse(run_nmap(net, args.sudo))
    except ScanError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    now = datetime.now()
    REPORTS.mkdir(mode=0o700, exist_ok=True)
    stem = REPORTS / f"scan-{now:%Y%m%d-%H%M%S}"
    write_private(stem.with_suffix(".md"), to_markdown(str(net), hosts, f"{now:%Y-%m-%d %H:%M}"))
    write_private(stem.with_suffix(".json"), json.dumps(hosts, indent=2))
    print(ui.paint(f"{len(hosts)} devices. Report: {stem}.md", ui.GREEN, True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
