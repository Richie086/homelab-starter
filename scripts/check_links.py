#!/usr/bin/env python3
"""Check that the external links in the Markdown files still exist.

Only a missing page or host fails. Sites that refuse automated visitors are
listed as unchecked.
"""

from __future__ import annotations

import http.client
import re
import socket
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
# One level of brackets is part of the address, as in .../A_(b).
LINK = re.compile(r"""(?:\]\(|<)(https://(?:[^\s()>"'`]|\([^\s()>"'`]*\))+)""")
PLACEHOLDER_HOSTS = ("example.com", "example.org", "localhost")
GONE = (404, 410)


def links(text: str) -> set[str]:
    """Markdown and <autolink> URLs, without placeholders."""
    found = set()
    for url in LINK.findall(text):
        if "<" in url:  # a <placeholder> for the reader to fill in
            continue
        try:
            host = urlsplit(url).hostname or ""
        except ValueError:
            host = url  # malformed: keep it, so it is reported
        if host and not any(host == h or host.endswith("." + h) for h in PLACEHOLDER_HOSTS):
            found.add(url.split("#")[0])
    return found


def check(url: str) -> str:
    """Return "ok", "broken" or "unchecked"."""
    request = urllib.request.Request(url, headers={"User-Agent": "link-check"})
    try:
        with urllib.request.urlopen(request, timeout=15):
            return "ok"
    except urllib.error.HTTPError as exc:
        return "broken" if exc.code in GONE else "unchecked"
    except urllib.error.URLError as exc:
        # Only "no such name" counts; a resolver hiccup doesn't.
        missing = isinstance(exc.reason, socket.gaierror) and exc.reason.errno == socket.EAI_NONAME
        return "broken" if missing else "unchecked"
    except (OSError, ValueError, http.client.HTTPException):
        return "unchecked"


def main() -> int:
    pages: dict[str, str] = {}
    for f in sorted(ROOT.rglob("*.md")):
        parts = f.relative_to(ROOT).parts
        if parts[0] in (".venv", "reports", ".setup", "node_modules"):
            continue
        for url in links(f.read_text(encoding="utf-8")):
            pages.setdefault(url, "/".join(parts))
    urls = sorted(pages)
    with ThreadPoolExecutor(max_workers=8) as pool:
        states = list(pool.map(check, urls))
    for url, state in zip(urls, states):
        if state != "ok":
            print(f"{state:9}  {url}  ({pages[url]})")
    print(f"{len(urls)} links, {states.count('broken')} broken")
    return 1 if "broken" in states else 0


if __name__ == "__main__":
    sys.exit(main())
