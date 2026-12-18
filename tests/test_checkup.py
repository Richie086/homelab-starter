import importlib.util
import json
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "checkup", Path(__file__).parent.parent / "scripts" / "checkup.py"
)
checkup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checkup)

A = "00:00:5E:00:53:01"
B = "00:00:5E:00:53:02"


def host(ip, mac="", hostname=""):
    return {"ip": f"192.168.1.{ip}", "mac": mac, "hostname": hostname}


def save(folder, stamp, hosts, net="192.168.1.0/24"):
    stem = folder / f"scan-{stamp}"
    stem.with_suffix(".json").write_text(json.dumps(hosts), encoding="utf-8")
    stem.with_suffix(".md").write_text(f"# Network inventory: {net}\n", encoding="utf-8")


def test_new_and_missing():
    added, missing = checkup.compare([host(10), host(11)], [host(10), host(12)])
    assert added == [host(12)]
    assert missing == [host(11)]


def test_same_mac_on_a_new_address_is_the_same_device():
    assert checkup.compare([host(10, A)], [host(20, A.lower())]) == ([], [])


def test_different_mac_on_the_same_address_is_reported():
    assert checkup.compare([host(10, A)], [host(10, B)]) == ([host(10, B)], [host(10, A)])


def test_falls_back_to_address_when_one_scan_has_no_mac():
    assert checkup.compare([host(10, A)], [host(10)]) == ([], [])


def test_compares_only_the_same_subnet(tmp_path):
    save(tmp_path, "20260101-000000", [host(10)])
    save(tmp_path, "20260102-000000", [host(10)], net="10.0.0.0/24")
    save(tmp_path, "20260103-000000", [host(10)])
    older, newer, net = checkup.latest_pair(tmp_path)
    assert (older.stem, newer.stem, net) == (
        "scan-20260101-000000",
        "scan-20260103-000000",
        "192.168.1.0/24",
    )


def test_needs_two_scans(tmp_path):
    save(tmp_path, "20260101-000000", [host(10)])
    with pytest.raises(checkup.CheckupError):
        checkup.latest_pair(tmp_path)


@pytest.mark.parametrize("content", ["not json", "5", "{}", '""', '["x"]', '[{"mac": "x"}]'])
def test_refuses_a_bad_report(tmp_path, content):
    report = tmp_path / "scan-20260101-000000.json"
    report.write_text(content, encoding="utf-8")
    with pytest.raises(checkup.CheckupError):
        checkup.load(report)


def test_output_strips_markup_from_device_names(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(checkup, "REPORTS", tmp_path)
    save(tmp_path, "20260101-000000", [host(10)])
    save(tmp_path, "20260102-000000", [host(10), host(11, hostname="<img>\x1b[31m`x`")])
    assert checkup.main([]) == 0
    out = capsys.readouterr().out
    assert "New devices: 1" in out
    assert not set("<>[`\x1b") & set(out)


def test_a_stranger_on_an_old_address_is_reported():
    old, new = [host(23, hostname="printer")], [host(23, hostname="stranger")]
    assert checkup.compare(old, new) == (new, old)


def test_shared_mac_reports_the_right_address():
    added, missing = checkup.compare([host(50, A)], [host(20, A), host(50, A)])
    assert (added, missing) == ([host(20, A)], [])


def test_another_subnet_can_be_named(tmp_path):
    save(tmp_path, "20260101-000000", [host(10)])
    save(tmp_path, "20260102-000000", [host(10)])
    save(tmp_path, "20260103-000000", [host(10)], net="10.0.0.0/24")
    with pytest.raises(checkup.CheckupError):
        checkup.latest_pair(tmp_path)
    older, newer, _ = checkup.latest_pair(tmp_path, "192.168.1.0/24")
    assert (older.stem, newer.stem) == ("scan-20260101-000000", "scan-20260102-000000")


def test_main_fails_without_reports(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(checkup, "REPORTS", tmp_path)
    assert checkup.main([]) == 1
    assert "need two" in capsys.readouterr().err
