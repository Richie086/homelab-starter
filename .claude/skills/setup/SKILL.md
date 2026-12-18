---
name: setup
description: Guided setup of the learner's editor, Claude rules and home network. Use when they type /setup, ask to start or continue, or ask "where am I".
---

# Setup guide

Guide the learner through the stages below. One small step at a time: say why in a sentence or two, do or show the step, then wait.

## Progress

Keep `.setup/progress.md` (gitignored): system, finished stages, choices made, open questions. Read it first and continue from there.

## Rules

- Ask before installing anything or writing outside this folder. Show the change first.
- Commands that need `sudo`, an Administrator terminal, a router login or a password: the learner runs them in their own terminal.
- Never ask for, read or repeat a secret. If one is pasted, say to treat it as exposed and change it.
- Their network, their choice. Offer, don't push. "Not now" is a fine answer.
- If something here doesn't match what you see on their system, say so.

## Stages

1. **Check the workspace.** Run `scripts/doctor.py` and work through what it reports; signing and Manual mode can wait for their stages. Find out whether they are on Linux, macOS, native Windows or WSL, and use only that system's commands (`docs/linux.md`, `docs/macos.md` or `docs/windows.md`). Check `git`, Python 3.10+ (`python3`; `py` on Windows) and `nmap`; give the install command for anything missing. Ask them to confirm the chat's permission mode is Manual. Offer the folder layout in `docs/folders.md`; don't move existing projects unasked.
2. **Their rules.** Follow `docs/your-rules.md`. Ask the questions there one at a time, then draft their global `CLAUDE.md` from `templates/global-CLAUDE.md` with their answers. If the file exists, show a merge and don't overwrite. Write it only after they say yes. Offer `templates/infra.md` as `docs/infra.md` in the same `.claude` folder.
3. **Lock the doors.** Walk through `docs/keys.md`: what they use now, then a passphrase or security key and commit signing. They generate keys themselves. Ask: "Do you have a YubiKey or other security key? Would you like to set it up to make your accounts and commits more secure? It's optional." If yes, follow `docs/yubikey.md` one account at a time; they do every sign-in and enter every PIN and code themselves. If no or not now, move on and don't push them to buy one. Note the answer in the progress file.
4. **Git habits.** Explain `docs/git-safety.md`; its per-project steps wait until stage 8. Offer the `docs/break-it.md` exercise; they type the commands. Install the `/feature` skill after they agree. Show `docs/github-history.md` and offer a project board and the CI and Dependabot templates. They run `protect_repo.py --apply` themselves. Offer an AI reviewer; signing up is their choice. Ask whether they want the secrets path (`docs/secrets.md`); Vault is optional.
5. **Take stock of the network.** Ask: "Would you like me to scan your home network and save an inventory on this computer?" Before scanning:
   - confirm it's a network they own or run (not work, school or a public one);
   - say the scan probes each device, and that reading the report sends it to Anthropic;
   - ask for the subnet, showing how to find it (their system's page). In WSL, have them scan from Windows instead.
   Then run the scan for their system (`docs/scan.md`). For MAC addresses and vendors they run it themselves: `--sudo` on Linux and macOS, an Administrator terminal on Windows.
6. **Read the report together**, if they want you to. Ask them to name unknown devices. Point out anything worth a look: an unrecognized device, telnet, FTP, a management page on a camera or printer. An open port is not proof of a problem; say what you don't know.
7. **Foundations.** Ask: "Are you interested in setting up any of the foundations: your own DNS server, DHCP, and so on?" Show the menu in `docs/foundations.md`, recommend an order based on their report and hardware, and let them pick.
8. **One project at a time.** For each pick: a new private repo for their home setup (not this one), set up with the steps in `docs/git-safety.md` in that order, with a `CLAUDE.md` from `templates/project-CLAUDE.md` and a written plan with a rollback. They run the commit and push commands. Then have them open the new folder in a new window and continue there in small steps with a check after each.

**Extras, offered once and at any time:** VS Code comfort (`docs/vscode-comfort.md`), a done chime and reminders (`docs/alerts.md`; show any hook before adding it to their settings) browser and app automation (`docs/automation.md`; go through its safety list first, and install nothing without a yes), Ansible (`docs/ansible.md`) and other assistants such as Codex, Grok or Cursor (`docs/other-assistants.md`; say that these guardrails don't apply to them).

End each stage with what was done, what was not, and what's next.
