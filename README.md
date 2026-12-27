# homelab-starter

Set up VS Code and Claude Code, give Claude sensible house rules, lock down keys and Git, take stock of your home network, and then build the basics (DNS, DHCP and more) one step at a time.

## Start here

Pick your system and follow its page to the end. It finishes with Claude open in your copy of this repo.

- **[Linux](docs/linux.md)**
- **[macOS](docs/macos.md)**
- **[Windows](docs/windows.md)**

**For Alicia:** here is how to install VS Code, Claude Code and the Claude Code extension for VS Code on Windows. The script lives in this repo, so first copy ("clone") the repo to your computer ([cloning on any system](docs/clone.md)). In PowerShell, one line at a time:

```powershell
winget install --id Git.Git
```

Close PowerShell and open it again, then:

```powershell
mkdir "$env:USERPROFILE\Repositories\own" -Force
cd "$env:USERPROFILE\Repositories\own"
git clone https://github.com/Richie086/homelab-starter.git
cd homelab-starter
powershell -ExecutionPolicy Bypass -File .\scripts\install-windows.ps1
```

`git clone` makes a folder called `homelab-starter` with everything in it. If it asks you to sign in to GitHub, do that in the window that opens. If anything goes wrong, tell me.

**Stuck?** Run `python3 scripts/doctor.py --report` (Windows: `py scripts\doctor.py --report`) and paste the output into an issue. It leaves out names and paths; read it before you post, and never include passwords, codes or keys. See [CONTRIBUTING.md](CONTRIBUTING.md) for what the repo accepts.
**New to cloning?** [How to clone a repo](docs/clone.md) covers Windows, macOS and Linux.
**New on Linux (Ubuntu or Debian)?** After you clone the repo, `python3 scripts/install_linux.py --dry-run` shows what the installer would do; drop `--dry-run` to run it.

**Stuck?** Run `python3 scripts/doctor.py --report` (Windows: `py scripts\doctor.py --report`) and paste the output into an issue. It leaves out names and paths; read it before you post, and never include passwords, codes or keys.

Then type **`/setup`**. Claude takes you through the rest, one step at a time.

Asked to try this out? Read [the tester page](docs/tester.md) first.

Prefer reading? Follow these in order:

1. [Working with Claude](docs/working-with-claude.md) and [where to keep your repositories](docs/folders.md)
2. [Your rules](docs/your-rules.md)
3. [Keys that need you](docs/keys.md); have a security key? [Use it everywhere](docs/yubikey.md) (optional)
4. [Git habits](docs/git-safety.md), then [issues, boards and Actions](docs/github-history.md); [break it on purpose](docs/break-it.md) to see it work
5. [Scan your network](docs/scan.md)
6. [The foundations](docs/foundations.md), including [backups](docs/backups.md) and [secrets and Vault](docs/secrets.md); keep [when it breaks](docs/troubleshooting.md) handy

## How it flows

```mermaid
flowchart TD
    A["Open the repo on GitHub<br/>README: Start here"] --> B{"Pick your system"}
    B --> L["Linux"]
    B --> M["macOS"]
    B --> W["Windows"]
    W -.-> X["Shortcut: scripts/install-windows.ps1<br/>one run instead of the install step"]
    L --> I["Install VS Code, Git and tools,<br/>then the Claude Code extension"]
    M --> I
    W --> I
    I --> G["Get the repo:<br/>Use this template, then clone your copy"]
    X -.-> G
    G --> O["Open the folder in VS Code<br/>read CLAUDE.md first, then trust it"]
    O --> C["Sign in to Claude<br/>needs a paid plan, see costs"]
    C --> U["Type /setup"]
    U --> S1["1 Check the workspace"] --> S2["2 Your rules"] --> S3["3 Lock the doors"] --> S4["4 Git habits"]
    S4 --> S5["5 Scan your network"] -.-> S6["6 Read the report"] -.-> S7["7 Foundations"] -.-> S8["8 One project at a time"]
    H["Stuck anywhere?<br/>run doctor.py --report and<br/>paste it into an issue"]
    classDef opt stroke-dasharray: 5 5
    class X,S5,S6,S7,H opt
```

Dashed boxes are optional or a shortcut. Extras (voice, YubiKey, alerts) are offered once, any time.

## Words used here

| Word | Meaning |
|---|---|
| **Repository (repo)** | a project folder whose history Git records |
| **Clone** | download your own working copy ([how](docs/clone.md)) |
| **Commit** | a saved, described set of changes |
| **Branch** | a separate line of work; `main` is the one that counts |
| **Pull request (PR)** | "please review and merge my branch" |
| **CI** | checks GitHub runs on every pull request |
| **Ruleset** | GitHub's rules for what may change `main` |
| **Subnet** | your home network's address range, like `192.168.1.0/24` |
| **Terminal** | a window where you type commands (PowerShell on Windows); it only finds new programs after you close and reopen it |
| **`cd`** | "change directory": move into a folder |
| **PATH** | the list of folders the terminal looks in for programs |
| **DNS** | turns names into addresses; the server that does it is your resolver |
| **DHCP** | hands each device its address |

Optional extras, any time: [talk to Claude by voice](docs/voice.md), [check yourself](docs/quiz.md) or `/quiz`, [choosing a NAS](docs/nas.md), [browser and app automation](docs/automation.md), [a YubiKey](docs/yubikey.md), [comfortable VS Code](docs/vscode-comfort.md), [sounds and reminders](docs/alerts.md), [Ansible](docs/ansible.md), [monitoring with Netdata](docs/monitoring.md), [other AI assistants](docs/other-assistants.md), [Obsidian notes with Claude and Hermes](docs/obsidian.md) and [skills and MCP servers](docs/skills-and-mcp.md).

## Before you begin

- **Claude Code needs a paid Claude plan.** Most other tools here are free; see [what costs money](docs/costs.md).
- **Your own network only.** Scan and change networks you own or run. Never a work, school, hotel or neighbor's network.
- **Claude sends what it reads to Anthropic.** That includes a scan report if you ask Claude to look at it.
- **Your scan stays on your machine.** `reports/` and `.setup/` are gitignored. Don't force-add them, above all in a public copy.
- **The guardrails are not a sandbox.** [`.claude/settings.json`](.claude/settings.json) blocks some commands by prefix. Use Manual mode and read each permission prompt.
- **Don't open a stranger's repo in Claude blind.** `CLAUDE.md` and `.claude/` steer the AI. Read them first.

The scripts' tests run on Linux, macOS and Windows in CI. The install steps have not been walked through on a clean machine; please open an issue with the **I got stuck here** template where they're wrong.

## What's here

| Path | What it is |
|---|---|
| `docs/linux.md`, `docs/macos.md`, `docs/windows.md` | install and first run, per system |
| `docs/clone.md` | how to clone a repo |
| `.claude/skills/setup/` | the guided `/setup` flow |
| `docs/quiz.md`, `/quiz` | knowledge checks |
| `templates/` | rules, `/feature` skill, hooks and settings to copy |
| `scripts/doctor.py` | checks your setup and says what to fix |
| `scripts/protect_repo.py` | require pull requests and turn off auto-merge on a repo |
| `scripts/chime.py` | a chime for Claude hooks and timed reminders |
| `scripts/checkup.py`, `/checkup` | new and missing devices since the last scan |
| `scripts/scan.py` | network inventory; needs Python 3.10+ and nmap |

## Development

```bash
uv sync
uv run ruff check
uv run pytest -q
pre-commit install   # gitleaks, no commits on main
```

The hooks are pinned to commits, and Dependabot doesn't update them here. Now and then run `pre-commit autoupdate --freeze` on a branch.

## Secrets

This repo uses no secrets and has no Vault paths. Don't add any.

GitHub protections on this repo: secret scanning and push protection, Dependabot alerts and security updates, and Dependabot version updates for GitHub Actions and Python packages (monthly, see `.github/dependabot.yml`). gitleaks also runs as a pre-commit hook and in CI. To check them: Settings, then Code security.

## Current status

- [x] Linux, macOS and Windows install guides
- [x] Guided `/setup` and rule templates
- [x] Network scan with a local report
- [x] Keys, Git protection, AI review and secrets guidance
- [x] `protect_repo.py --apply` run against a real repo
- [x] Foundations menu (DNS, DHCP and more)
- [ ] Backup guide's commands run end to end
- [ ] YubiKey guide's steps tried on each system and service
- [ ] Automation guide's steps tried
- [ ] Recovery steps in "when it breaks" rehearsed
- [ ] `/checkup` tried against real scans
- [ ] Baseline playbook tried on a real machine (tried on an Ubuntu 26.04 VM)
- [x] Break-on-purpose exercise (commit refusals tried; the push refusal not yet)
- [x] Knowledge checks (`/quiz` not tried by a learner yet)
- [ ] Walked through on a clean Linux machine
- [ ] Walked through on a clean Mac
- [ ] Walked through on a clean Windows machine

## License

[MIT](LICENSE)
