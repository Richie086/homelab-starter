# Linux setup

Written for Ubuntu and Debian. On other distributions use your package manager.

**Paid:** Claude Code needs a paid Claude plan or a Console account. Read [costs](costs.md) before you sign in.

**Shortcut:** `python3 scripts/install_linux.py` installs everything in sections 1 to 3 (VS Code, Git, Python tools, `gh`, Chrome, Claude Code and its extension) after showing you the plan and asking. Add `--dry-run` to see the plan without changing anything. You need a copy of this repo first (section 4); otherwise follow the steps below. It has not been tried on a clean machine yet.

## 1. VS Code

Download the `.deb` from <https://code.visualstudio.com/download>, then, in the download folder:

```bash
sudo apt install ./code_*.deb
```

Answer **Yes** when asked to add Microsoft's repository, so `apt` keeps it updated. Avoid the Flatpak build: it is sandboxed, and the terminal inside it can't see your system's tools normally.

## 2. Tools

```bash
sudo apt update
sudo apt install git python3 nmap pipx
pipx install pre-commit
pipx ensurepath
```

Install `gh`, the GitHub CLI, from [GitHub's own apt repository](https://github.com/cli/cli/blob/trunk/docs/install_linux.md): the versions in Ubuntu and Debian are too old.

Open a new terminal, then tell Git who you are. Use your GitHub `noreply` address (GitHub, Settings, Emails) so your real one isn't published:

```bash
git config --global user.name "<your name>"
git config --global user.email "<id+you>@users.noreply.github.com"
```

## 3. Claude Code extension

In VS Code press `Ctrl+Shift+X`, search **Claude Code**, check the publisher is **Anthropic** (ID `anthropic.claude-code`), and install. It includes its own copy of Claude Code, so there is nothing else to install. **Paid:** you need a paid Claude plan or a Console account ([costs](costs.md)).

## 4. Get this repo

On GitHub click **Use this template** (not Fork: a fork doesn't run the checks until you enable them). Sign in, then clone **your** copy into [the folder layout](folders.md):

```bash
gh auth login
mkdir -p ~/Repositories/{own,third-party}
cd ~/Repositories/own
git clone https://github.com/<your-account>/homelab-starter.git
code homelab-starter
```

Check your setup at any time with `python3 scripts/doctor.py`. It only reads, and says what to fix. Add `--report` for a version to paste into an issue.

VS Code asks whether you trust the folder. Read `CLAUDE.md` and `.claude/` first (Restricted Mode), then trust it.

## 5. Open Claude

Click the Claude icon at the top right of the editor and sign in. Follow [working with Claude](working-with-claude.md), then type `/setup`.

**You're done when** the Claude panel opens in VS Code, you are signed in, and `python3 scripts/doctor.py` finishes with nothing marked `FAIL`. Then type `/setup`.

## Linux notes

| Thing | Where or how |
|---|---|
| Your global rules | `~/.claude/CLAUDE.md` |
| Find your subnet | `ip -4 route`, a line like `192.168.1.0/24 dev ...` |
| Scan | `python3 scripts/scan.py 192.168.1.0/24` |
| Scan with MAC addresses | add `--sudo`, and run it yourself in the terminal |
| Microphone for [voice](voice.md) | your sound settings: the right input device chosen and not muted |
| Get a new address from the router | reconnect the network, or `nmcli connection up "<name>"`; clear DNS answers with `resolvectl flush-caches` |
| Set a fixed address | your network settings, the connection, IPv4, **Manual**; **Automatic** to undo. `nmcli connection show --active` lists connection names |

- **Security key says "agent refused operation"?** GNOME's built-in SSH agent can't use `ed25519-sk` keys. Skip the agent for one command with `SSH_AUTH_SOCK= git commit`, or for a server with `IdentityAgent none` in `~/.ssh/config`.
