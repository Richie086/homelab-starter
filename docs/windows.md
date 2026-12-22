# Windows setup

Windows 10 (1809 or later) or 11.

**Paid:** Claude Code needs a paid Claude plan or a Console account. Read [costs](costs.md) before you sign in.

## Native Windows or WSL2?

Use **native Windows** to start. WSL2 (Linux inside Windows) sits on its own virtual network by default, so a scan from it won't see your home network. You can add WSL2 later for server work; then follow [the Linux page](linux.md) inside it and keep scanning from Windows.

## 1. VS Code and tools

**Shortcut:** [scripts/install-windows.ps1](../scripts/install-windows.ps1) installs Git, VS Code, Claude Code and the Claude Code extension in one run (it needs a copy of this repo; otherwise use the commands below). It has not been tried on Windows yet.

In **PowerShell** (not as Administrator), one line at a time:

```powershell
winget install --id Microsoft.VisualStudioCode
winget install --id Git.Git
winget install --id GitHub.cli
winget install --id Python.Python.3.13
```

- **Nmap:** download the Windows installer from <https://nmap.org/download.html> and keep **Npcap** ticked (the scan needs it; the winget copy of Nmap is years old).
- **Tell Git who you are,** with your GitHub `noreply` address (GitHub, Settings, Emails) so your real one isn't published: `git config --global user.name "<your name>"`, then `git config --global user.email "<id+you>@users.noreply.github.com"`.
- Close and reopen VS Code and PowerShell so they pick up the new tools.
- For the commit hooks: `py -m pip install --user pre-commit`, then run it as `py -m pre_commit`.
- Check: `git --version`, `gh --version`, `py --version`, `nmap --version`.
- If `python` opens the Microsoft Store, use `py`.

**Git for Windows matters.** With it, Claude Code runs commands in Git Bash. Without it, it uses PowerShell, and command rules written for Bash don't apply. This repo's rules cover both.

## 2. Claude Code extension

In VS Code press `Ctrl+Shift+X`, search **Claude Code**, check the publisher is **Anthropic** (ID `anthropic.claude-code`), and install. It includes its own copy of Claude Code, so there is nothing else to install. **Paid:** you need a paid Claude plan or a Console account ([costs](costs.md)).

## 3. Get this repo

On GitHub click **Use this template** (not Fork: a fork doesn't run the checks until you enable them). Sign in, then clone **your** copy into [the folder layout](folders.md):

```powershell
gh auth login
mkdir "$env:USERPROFILE\Repositories\own", "$env:USERPROFILE\Repositories\third-party" -Force
cd "$env:USERPROFILE\Repositories\own"
git clone https://github.com/<your-account>/homelab-starter.git
code homelab-starter
```

Check your setup at any time with `py scripts\doctor.py`. It only reads, and says what to fix. Add `--report` for a version to paste into an issue.

Keep it on a local drive, outside OneDrive, so your scan reports aren't uploaded. VS Code asks whether you trust the folder. Read `CLAUDE.md` and `.claude/` first (Restricted Mode), then trust it.

## 4. Open Claude

Click the Claude icon at the top right of the editor and sign in. Follow [working with Claude](working-with-claude.md), then type `/setup`.

**You're done when** the Claude panel opens in VS Code, you are signed in, and `py scripts\doctor.py` finishes with nothing marked `FAIL`. Then type `/setup`.

## Windows notes

| Thing | Where or how |
|---|---|
| Your global rules | `%USERPROFILE%\.claude\CLAUDE.md` |
| Find your subnet | `ipconfig`: an "IPv4 Address" of `192.168.1.23` with mask `255.255.255.0` means `192.168.1.0/24` |
| Scan | `py scripts\scan.py 192.168.1.0/24` |
| Scan with MAC addresses | open PowerShell **as Administrator**, `cd` to the repo, run the same command. There is no `--sudo` |
| Microphone for [voice](voice.md) | Settings, Privacy & security, Microphone: access on, and allowed for desktop apps |
| Get a new address from the router | `ipconfig /release`, then `ipconfig /renew` (as Administrator if refused); clear DNS answers with `ipconfig /flushdns` |
| Set a fixed address | Settings, Network & internet, your connection, **IP assignment**, Edit, **Manual**; **Automatic (DHCP)** to undo |

- Where other pages say `python3`, use `py`.
- Windows Firewall or antivirus may ask about Nmap. Allow it for private networks only.
- Report files are protected by your user folder's permissions, not by the file mode the script sets. Don't put the repo in a shared folder.
- PowerShell saves a command history. Never type a password into a command.
- **Signing with a security key?** Git for Windows brings its own SSH. If signing fails, point it at Windows' copy: `git config --global gpg.ssh.program "C:/Windows/System32/OpenSSH/ssh-keygen.exe"` (not tried here).
