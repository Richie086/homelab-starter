# macOS setup

macOS 13 or later, Apple silicon or Intel. These steps have not been run on a real Mac yet; please open an issue where they're wrong.

**Paid:** Claude Code needs a paid Claude plan or a Console account. Read [costs](costs.md) before you sign in.

## 1. Homebrew

Homebrew installs the tools below. Follow <https://brew.sh>, and read the lines it prints at the end: they put `brew` on your `PATH`.

## 2. VS Code and tools

```bash
brew install --cask visual-studio-code
brew install git gh python nmap pre-commit openssh
```

Open VS Code, press `Cmd+Shift+P` and run **Shell Command: Install 'code' command in PATH**. Then open a new terminal.

Check that `which git ssh-keygen python3` shows Homebrew's copies (under `/opt/homebrew/bin`, or `/usr/local/bin` on Intel).

Tell Git who you are, with your GitHub `noreply` address (GitHub, Settings, Emails) so your real one isn't published:

```bash
git config --global user.name "<your name>"
git config --global user.email "<id+you>@users.noreply.github.com"
```

## 3. Claude Code extension

In VS Code press `Cmd+Shift+X`, search **Claude Code**, check the publisher is **Anthropic** (ID `anthropic.claude-code`), and install. It includes its own copy of Claude Code. **Paid:** you need a paid Claude plan or a Console account ([costs](costs.md)).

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

Click the Claude icon at the top right of the editor and sign in. Follow [working with Claude](working-with-claude.md) (use `Cmd` where it says `Ctrl`), then type `/setup`.

**You're done when** the Claude panel opens in VS Code, you are signed in, and `python3 scripts/doctor.py` finishes with nothing marked `FAIL`. Then type `/setup`.

## Keys on a Mac

Read [keys that need you](keys.md), with these differences.

- **Security keys need Homebrew's OpenSSH.** Apple's own `ssh-keygen` stops with "No FIDO SecurityKeyProvider specified".
- **Point Git at it,** because VS Code opened from the Dock may not see your `PATH`:
  ```bash
  git config --global gpg.ssh.program "$(brew --prefix)/bin/ssh-keygen"
  git config --global core.sshCommand "$(brew --prefix)/bin/ssh"
  ```
- **Don't add security keys to Apple's agent.** It can't sign with them ("agent refused operation"). Use them without an agent.
- **Don't store SSH passphrases in Keychain** (`--apple-use-keychain`, or `UseKeychain yes`) for keys that reach servers: anything running as you could then use them.

## Mac notes

| Thing | Where or how |
|---|---|
| Your global rules | `~/.claude/CLAUDE.md` |
| Find your subnet | `ipconfig getifaddr en0` (Wi-Fi on most Macs): for `192.168.1.23` it's usually `192.168.1.0/24` |
| Scan | `python3 scripts/scan.py 192.168.1.0/24` |
| Scan with MAC addresses | add `--sudo`, and run it yourself in the terminal |
| Microphone for [voice](voice.md) | System Settings, Privacy & Security, Microphone: **Visual Studio Code** on |
| Get a new address from the router | System Settings, Network, your connection, Details, TCP/IP, **Renew DHCP Lease**; clear DNS answers with `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` |
| Set a fixed address | System Settings, Network, your connection, Details, TCP/IP, **Configure IPv4: Manually**; **Using DHCP** to undo |

- **Scan finds nothing or only your Mac?** Newer macOS asks each app for access to the local network. Allow VS Code (or your terminal) under System Settings, Privacy & Security, Local Network.
- If `en0` gives no address, run `ifconfig` and look for the `inet` line of your active connection.
