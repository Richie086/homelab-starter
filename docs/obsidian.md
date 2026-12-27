# Obsidian: documenting your lab with Claude and Hermes Agent

**Optional. Not tried yet.** Written from the tools' own documentation, not from a run on a real machine.

[Obsidian](https://obsidian.md) is a notes app. Your notes are plain Markdown files in an ordinary folder, called a **vault**. Because they are just files, Claude Code can read and write them, and so can Hermes Agent. There is nothing to connect and no plugin to install.

## What goes in the vault

Write down what future you will forget:

- what each device is, and where it lives (use names, not passwords)
- what you changed, when, and why
- the steps you took, so you can repeat or undo them
- what broke, and how you fixed it

## What never goes in a note

Passwords, tokens, recovery codes, private keys, and anything from `reports/` or `.setup/` that you wouldn't post publicly. Write where a secret lives ("in my password manager, item `router`"), never the secret. Claude can read every file in a folder you open, so a secret in a note is in front of it.

## 1. Make a vault outside this repo

This repo is public and its `reports/` describe your network. Keep your notes in their own folder, next to your other repos ([folders](folders.md)):

- **Linux, macOS:** `mkdir -p ~/Repositories/own/lab-notes`
- **Windows (PowerShell):** `mkdir "$env:USERPROFILE\Repositories\own\lab-notes" -Force`

Install Obsidian from <https://obsidian.md/download>, choose **Open folder as vault**, and pick `lab-notes`. If you want history, make the folder a **private** Git repo, with the same protections as your other repos ([git safety](git-safety.md)). Don't keep the vault in OneDrive or another synced folder unless you are happy for those notes to leave your machine.

## 2. Use it with Claude

1. In VS Code, open the `lab-notes` folder (the same folder Obsidian uses).
2. Add a short `CLAUDE.md` at its top, so Claude knows the house rules:

   ```markdown
   # Lab notes

   - Plain Markdown. Link notes with [[wikilinks]].
   - One note per device or topic. Start each with a one-line summary.
   - Never write passwords, tokens or keys here. Say where they are stored.
   - Date every change entry (YYYY-MM-DD).
   - Ask before deleting or renaming a note.
   ```

3. Ask Claude things like:
   - "Write up what we just changed on the router as a dated entry in `changes.md`."
   - "Make a note for each device in this scan, summary only, no addresses I haven't listed."
   - "Which notes mention backups? List any that look out of date."
4. Read what it wrote, in Obsidian or in the diff, before you keep it. Claude's notes can be wrong.

Obsidian shows changes made on disk within a moment, so you can keep both open.

## 3. Use it with Hermes Agent

[Hermes Agent](https://github.com/NousResearch/hermes-agent) is a separate, self-hosted agent from Nous Research. Setting it up is not covered here: use [its own docs](https://hermesagent.com/docs/). Hermes has two places to keep things, and they do different jobs:

| | What it is | Use it for |
|---|---|---|
| **Memory** | `MEMORY.md` and `USER.md` in `~/.hermes/memories/`, about 2,200 and 1,375 characters | a few short facts it should always know |
| **Your vault** | your Markdown notes | everything else, looked up when needed |

Memory is tiny on purpose, so don't try to put your lab in it. Put the lab in the vault, and keep one line in memory saying where it is.

Hermes ships with a bundled `obsidian` skill that reads, searches, creates and appends to notes directly in the files. To point it at your vault, set `OBSIDIAN_VAULT_PATH` in `~/.hermes/.env` (it defaults to `~/Documents/Obsidian Vault`):

```bash
OBSIDIAN_VAULT_PATH=/home/<you>/Repositories/own/lab-notes
```

Use the full path, not `~`, and not another variable. Hermes' own docs warn that its file tools don't expand `$OBSIDIAN_VAULT_PATH`. Then check:

```bash
hermes doctor
hermes skills list
```

You should see the `obsidian` skill listed. Then ask Hermes, for example, to add a dated entry to `changes.md`.

Care:

- **One writer at a time.** If Claude and Hermes edit the same note at once, one overwrites the other. Commit before you switch, if the vault is a Git repo.
- **Check what it writes,** the same as with Claude. A note an agent wrote is not a fact.
- **Don't give it secrets** to "remember". Memory is stored in plain files too.

## You're done when

- Obsidian opens `lab-notes` and shows a note you made.
- Claude, opened on the same folder, adds a dated entry that appears in Obsidian.
- If you use Hermes: `hermes skills list` shows `obsidian`, and it adds an entry to the same note.

## Not covered

Obsidian plugins and MCP servers (each would need its source, license and telemetry checked first), sync services, and installing Hermes Agent.
