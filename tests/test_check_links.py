import importlib.util
import socket
import urllib.error
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "check_links", Path(__file__).parent.parent / "scripts" / "check_links.py"
)
check_links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_links)


def test_finds_links_and_skips_placeholders():
    text = (
        "[a](https://docs.github.com/x#part) <https://brew.sh> "
        "[b](https://vault.example.com) [c](docs/a.md) `https://not-a-link.test`"
    )
    assert check_links.links(text) == {"https://docs.github.com/x", "https://brew.sh"}


def http_error(code):
    return urllib.error.HTTPError("https://x", code, "", None, None)


@pytest.mark.parametrize(
    "error,state",
    [
        (http_error(404), "broken"),
        (http_error(410), "broken"),
        (http_error(403), "unchecked"),
        (http_error(503), "unchecked"),
        (urllib.error.URLError(socket.gaierror()), "broken"),
        (urllib.error.URLError("refused"), "unchecked"),
        (TimeoutError(), "unchecked"),
    ],
)
def test_only_missing_pages_and_hosts_fail(monkeypatch, error, state):
    def fail(*args, **kwargs):
        raise error

    monkeypatch.setattr(check_links.urllib.request, "urlopen", fail)
    assert check_links.check("https://x") == state
