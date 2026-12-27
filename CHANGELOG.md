# Changelog

Format: [Keep a Changelog](https://keepachangelog.com).

## [Unreleased]

### Changed
- `doctor.py`, `scan.py`, `checkup.py` and `protect_repo.py` use the neon terminal style. Plain output is unchanged when piped, with `NO_COLOR`, and for `--report`.
- README: a note for Alicia with the steps to install Git, clone this repo and run the Windows install script.
- Voice guide: dictation with the microphone button is tried on Ubuntu, and the guide leads with it.
- **Security:** pre-commit hooks are pinned to commit SHAs, here and in the template.

### Added
- README: lists the GitHub security protections turned on for this repo. **Security:** Dependabot security updates are now enabled.
- `docs/skills-and-mcp.md`: optional guide to installing Claude skills (with Matt Pocock's as the example) and MCP servers safely. Written from the tools' docs; not tried yet.
- `docs/obsidian.md`: optional guide to documenting your lab in Obsidian with Claude and with Hermes Agent. Written from the tools' docs; not tried yet.
- `docs/clone.md`: how to clone a repo on Windows, macOS and Linux, with common errors. Not tried by a first-time learner yet.
- `CONTRIBUTING.md`: the repo takes feedback through issues only for now, and says what never to post.
- YubiKey guide pages for passwordless sign-in, phones, Proxmox, Windows sign-in and commit signing. Optional, not tried yet.
- `scripts/install_linux.py`: installs the tutorial's prerequisites on Ubuntu and Debian, with a neon terminal style (`scripts/ui.py`). `--dry-run` shows the plan. Not tried on a clean machine yet.
- YubiKey guide for beginners: what it is and why it helps, the PIN and two keys, and adding a key to Google and to Bitwarden. Optional, not tried yet.
- README: a flow diagram of the path from opening the repo to finishing `/setup`.
- Beginner help: terminal words in the glossary, a "command not found" fix, a "you're done when" check on each system page, a "Stuck?" box in the README, and a paid-plan warning at the top of each system page.
- `scripts/install-windows.ps1`: installs Git, VS Code, Claude Code and its VS Code extension with winget. Not tried on Windows yet.
- Optional voice guide: dictation in the Claude panel, with safety habits and what hearing replies takes. Not tried yet.
- A half-page script for first testers: what to do, note down and send back.
- `doctor.py --report`: setup state to paste into a stuck issue, without names or paths.
- Knowledge checks with hidden answers, and a `/quiz` skill.
- **Security:** Ansible playbook that baselines a new Ubuntu or Debian machine (key-only SSH, firewall, automatic security updates).
- Guide to choosing a NAS, with snapshots, replication and an off-site copy.
- A costs page, and "Paid" labels where paid products are recommended.
- "I got stuck here" issue template and an external link check in CI.
- "Not tried yet" warnings on the YubiKey and when-it-breaks pages.
- `/checkup` skill and `scripts/checkup.py`: new and missing devices since the previous scan.
- "When it breaks" page: DNS server down, DHCP rollback and a lost security key.
- Guide to automating browsers and apps: Claude in Chrome, Playwright, computer use and MCP bridges.
- Optional YubiKey guide (commit signing, account sign-in, Vault), offered during `/setup`.
- Backup and restore guide with restic; backups now come before DNS in the foundations order.
- "Break it on purpose" exercise for seeing the hooks and ruleset refuse mistakes.
- Suggested folder layout for your own and third-party repositories.
- Netdata monitoring guide.
- Optional guide to Codex, Grok and Cursor, and an `AGENTS.md`.
- VS Code comfort, sounds and reminders, and Ansible guides, with `scripts/chime.py` and templates.
- `scripts/doctor.py`, a read-only check of the setup.
- macOS setup guide, macOS tests in CI, and **Security:** deny rules for reading the macOS keychain.
- Linux and Windows install guides, `/setup` skill, rule templates, network scan and foundations guide.
- **Security:** keys, Git protection and secrets guides, `protect_repo.py`, `/feature` skill, hook and settings templates.
