"""Install what the tutorial needs on Ubuntu or Debian.

Installs: git, Python 3 with pip, venv and pipx, nmap, pre-commit, the GitHub CLI,
VS Code, Google Chrome, Claude Code and the Claude Code extension for VS Code.

Run as your normal user (it asks for sudo when needed):
    python3 scripts/install_linux.py            # shows the plan, asks, then installs
    python3 scripts/install_linux.py --dry-run  # shows the plan and changes nothing

It adds two third-party apt sources (GitHub's and Microsoft's) and downloads Chrome's
.deb and Claude Code's installer from their vendors over HTTPS. Standard library only.
"""

import argparse
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui  # noqa: E402

KEYRINGS = "/etc/apt/keyrings"
GH_KEY = "https://cli.github.com/packages/githubcli-archive-keyring.gpg"
MS_KEY = "https://packages.microsoft.com/keys/microsoft.asc"
CHROME_DEB = "https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb"
CLAUDE_INSTALLER = "https://claude.ai/install.sh"
EXTENSION = "anthropic.claude-code"

APT_PACKAGES = [
    "ca-certificates", "curl", "git", "python3", "python3-pip", "python3-venv",
    "pipx", "nmap",
]


def os_release(path: str = "/etc/os-release") -> dict[str, str]:
    info: dict[str, str] = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if "=" in line:
                    k, _, v = line.strip().partition("=")
                    info[k] = v.strip('"')
    except OSError:
        pass
    return info


def is_debian_like(info: dict[str, str]) -> bool:
    ids = {info.get("ID", "")} | set(info.get("ID_LIKE", "").split())
    return bool(ids & {"debian", "ubuntu"})


def apt_arch() -> str:
    return {"x86_64": "amd64", "aarch64": "arm64"}.get(platform.machine(), platform.machine())


def gh_source(arch: str) -> str:
    return (
        f"deb [arch={arch} signed-by={KEYRINGS}/githubcli-archive-keyring.gpg] "
        "https://cli.github.com/packages stable main\n"
    )


def vscode_source() -> str:
    return (
        "Types: deb\nURIs: https://packages.microsoft.com/repos/code\nSuites: stable\n"
        f"Components: main\nArchitectures: amd64,arm64,armhf\nSigned-By: {KEYRINGS}/packages.microsoft.asc\n"
    )


class Plan:
    """A list of named steps; each step is a function run only after confirmation."""

    def __init__(self) -> None:
        self.steps: list[tuple[str, object]] = []

    def add(self, name: str, fn) -> None:
        self.steps.append((name, fn))

    def names(self) -> list[str]:
        return [n for n, _ in self.steps]


def sudo(*cmd: str, stdin: str | None = None) -> None:
    subprocess.run(["sudo", *cmd], input=stdin, text=stdin is not None, check=True)


def download(url: str) -> str:
    _, suffix = os.path.splitext(os.path.basename(url.split("?", 1)[0]))
    fd, path = tempfile.mkstemp(prefix="homelab-", suffix=suffix)
    try:
        with os.fdopen(fd, "wb") as out, urllib.request.urlopen(url, timeout=120) as resp:
            shutil.copyfileobj(resp, out)
    except BaseException:
        os.unlink(path)
        raise
    return path


def sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def install_key(url: str, name: str) -> None:
    tmp = download(url)
    try:
        sudo("install", "-d", "-m", "755", KEYRINGS)
        sudo("install", "-m", "644", tmp, f"{KEYRINGS}/{name}")
    finally:
        os.unlink(tmp)


def build_plan(chrome: bool, claude_cli: bool) -> Plan:
    plan = Plan()
    plan.add("Update apt", lambda: sudo("apt-get", "update"))
    plan.add(f"Install {', '.join(APT_PACKAGES)}", lambda: sudo("apt-get", "install", "-y", *APT_PACKAGES))

    def gh() -> None:
        install_key(GH_KEY, "githubcli-archive-keyring.gpg")
        sudo("tee", "/etc/apt/sources.list.d/github-cli.list", stdin=gh_source(apt_arch()))
        sudo("apt-get", "update")
        sudo("apt-get", "install", "-y", "gh")

    plan.add("Add GitHub's apt repository and install gh", gh)

    def code() -> None:
        install_key(MS_KEY, "packages.microsoft.asc")
        sudo("tee", "/etc/apt/sources.list.d/vscode.sources", stdin=vscode_source())
        sudo("apt-get", "update")
        sudo("apt-get", "install", "-y", "code")

    plan.add("Add Microsoft's apt repository and install VS Code", code)

    if chrome:
        def chrome_install() -> None:
            deb = download(CHROME_DEB)
            try:
                os.chmod(deb, 0o644)
                sudo("apt-get", "install", "-y", deb)
            finally:
                os.unlink(deb)

        plan.add("Download and install Google Chrome (amd64 only)", chrome_install)

    plan.add(
        "Install pre-commit with pipx",
        lambda: (
            subprocess.run(["pipx", "install", "--force", "pre-commit"], check=True),
            subprocess.run(["pipx", "ensurepath"], check=True),
        ),
    )

    if claude_cli:
        def claude() -> None:
            script = download(CLAUDE_INSTALLER)
            try:
                ui.info(f"Claude Code installer: {os.path.getsize(script)} bytes, sha256 {sha256(script)}")
                subprocess.run(["bash", script], check=True)
            finally:
                os.unlink(script)

        plan.add("Run Anthropic's Claude Code installer", claude)

    plan.add(
        f"Install the VS Code extension {EXTENSION}",
        lambda: subprocess.run(["code", "--install-extension", EXTENSION, "--force"], check=True),
    )
    return plan


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="show the plan and change nothing")
    ap.add_argument("--yes", action="store_true", help="don't ask before installing")
    ap.add_argument("--no-chrome", action="store_true", help="skip Google Chrome")
    ap.add_argument("--no-claude-cli", action="store_true", help="skip the Claude Code command (the extension has its own copy)")
    args = ap.parse_args(argv)

    ui.banner("HOMELAB // STARTER", "linux installer")
    if os.geteuid() == 0:
        ui.fail("Run this as your normal user, not root. It asks for sudo when needed.")
        return 2
    if not is_debian_like(os_release()):
        ui.fail("This script is for Ubuntu and Debian. On another system, follow docs/linux.md by hand.")
        return 2

    chrome = not args.no_chrome
    if chrome and apt_arch() != "amd64":
        ui.warn("Chrome's package is amd64 only; skipping it.")
        chrome = False
    plan = build_plan(chrome, not args.no_claude_cli)

    print("\nThis will:")
    for i, name in enumerate(plan.names(), 1):
        ui.info(f"{i}. {name}")
    print("\nIt does not set your Git name or email, or sign you in to anything.")
    if args.dry_run:
        ui.ok("Dry run: nothing changed.")
        return 0
    if not args.yes and input("\nContinue? [y/N] ").strip().lower() != "y":
        ui.warn("Nothing changed.")
        return 1

    total = len(plan.steps)
    for i, (name, fn) in enumerate(plan.steps, 1):
        ui.step(i, total, name)
        try:
            fn()
        except (subprocess.CalledProcessError, OSError) as e:
            ui.fail(f"Failed: {name} ({e.__class__.__name__}). Fix that and run the script again; it is safe to re-run.")
            return 1
        ui.ok("done")
    print("\n" + ui.gradient("  SYSTEM READY  "))
    print("\nOpen a new terminal, then:")
    print('  git config --global user.name "<your name>"')
    print('  git config --global user.email "<id+you>@users.noreply.github.com"')
    print("  gh auth login")
    return 0


if __name__ == "__main__":
    sys.exit(main())
