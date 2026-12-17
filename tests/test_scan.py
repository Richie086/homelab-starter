import importlib.util
import os
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "scan", Path(__file__).parent.parent / "scripts" / "scan.py"
)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

XML = """<nmaprun>
<host><status state="up"/>
<address addr="192.168.1.10" addrtype="ipv4"/>
<address addr="00:00:5E:00:53:01" addrtype="mac" vendor="Example"/>
<hostnames><hostname name="nas|&lt;img&gt;[x](y)"/></hostnames>
<ports>
<port protocol="tcp" portid="22"><state state="open"/><service name="ssh"/></port>
<port protocol="tcp" portid="23"><state state="closed"/></port>
</ports></host>
<host><status state="down"/><address addr="192.168.1.11" addrtype="ipv4"/></host>
</nmaprun>"""


@pytest.mark.parametrize(
    "target",
    ["8.8.8.0/24", "203.0.113.0/24", "10.0.0.0/8", "192.168.0.0/15", "--script=x", "example.com"],
)
def test_refuses_bad_targets(target):
    with pytest.raises(scan.ScanError):
        scan.validate_target(target)


def test_accepts_home_subnet():
    assert str(scan.validate_target("192.168.1.23/24")) == "192.168.1.0/24"


def test_parse_keeps_live_hosts_and_open_ports():
    (host,) = scan.parse(XML)
    assert host["ip"] == "192.168.1.10"
    assert [s["port"] for s in host["services"]] == [22]


def test_device_names_cannot_inject_markup():
    report = scan.to_markdown("192.168.1.0/24", scan.parse(XML), "now")
    row = report.splitlines()[-1]
    assert row.count("|") == 7
    assert "<" not in row and "[" not in row


@pytest.mark.parametrize("xml", ["not xml", "<nmaprun/>"])
def test_fails_closed(xml):
    with pytest.raises(scan.ScanError):
        scan.parse(xml)


def test_failed_scan_writes_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(scan, "REPORTS", tmp_path / "reports")
    monkeypatch.setattr(scan, "run_nmap", lambda net, sudo: "<nmaprun/>")
    assert scan.main(["192.168.1.0/24"]) == 1
    assert not (tmp_path / "reports").exists()


def test_sudo_flag_refused_on_windows(tmp_path, monkeypatch):
    monkeypatch.setattr(scan, "WINDOWS", True)
    monkeypatch.setattr(scan, "run_nmap", lambda net, sudo: pytest.fail("nmap ran"))
    assert scan.main(["192.168.1.0/24", "--sudo"]) == 1


def test_writes_both_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(scan, "REPORTS", tmp_path / "reports")
    monkeypatch.setattr(scan, "run_nmap", lambda net, sudo: XML)
    assert scan.main(["192.168.1.0/24"]) == 0
    assert sorted(f.suffix for f in (tmp_path / "reports").iterdir()) == [".json", ".md"]


@pytest.mark.skipif(os.name == "nt", reason="Windows has no POSIX file modes")
def test_report_is_private(tmp_path, monkeypatch):
    monkeypatch.setattr(scan, "REPORTS", tmp_path / "reports")
    monkeypatch.setattr(scan, "run_nmap", lambda net, sudo: XML)
    assert scan.main(["192.168.1.0/24"]) == 0
    assert all(f.stat().st_mode & 0o077 == 0 for f in (tmp_path / "reports").iterdir())
