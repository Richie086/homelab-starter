# Skills and MCP servers

**Optional. Not tried yet.** Written from the tools' own documentation, not from a run on a real machine.

Two ways to extend Claude Code:

- A **skill** is a folder with a `SKILL.md` file of instructions. Claude loads it when a task fits, or you run it by name, like `/grilling`.
- An **MCP server** is a program Claude can call as a tool, such as one that reads your calendar or a database.

Both run with **your** access. A skill can tell Claude to run commands; a server can read what it is pointed at. Read before you install, and prefer few over many.

## Before you install anything

Check each item, in this order. Stop at the first "no".

1. **Source:** is it public, with a name you can look up, and recent commits?
2. **License:** is it one you can use (MIT, Apache-2.0, similar)?
3. **Read it:** open every file. For a skill, that means `SKILL.md` and anything it ships. Look for `allowed-tools` (lets Claude run tools without asking) and for lines starting with `` !` `` (a shell command that runs when the skill loads).
4. **Telemetry:** does the installer or server report usage? Turn it off, or skip it.
5. **Scope:** install for one project first, not for every project.

An installer that runs unpinned code (`npx some-tool@latest`) is a server-style risk too: you are running whatever is published at that moment.

## Skills

### Where they live

| Where | Path | Applies to |
|---|---|---|
| Personal | `~/.claude/skills/<name>/SKILL.md` | all your projects on this machine |
| Project | `.claude/skills/<name>/SKILL.md` | that repo only |
| Plugin | inside a plugin | wherever the plugin is enabled, as `/plugin-name:skill-name` |

(Windows: `%USERPROFILE%\.claude\skills`.) In Claude Code, `/skills` lists what is loaded. If a new skill doesn't show, run `/reload-skills`.

### Example: Matt Pocock's skills

[mattpocock/skills](https://github.com/mattpocock/skills) is a public, MIT-licensed set of skills. Its README lists them in groups. A few that suit this tutorial:

| Skill | What it does |
|---|---|
| `grill-me` | questions you about a plan until the design is settled |
| `grilling` | the interview method `grill-me` uses |
| `diagnosing-bugs` | a step-by-step loop for hard bugs |
| `research` | investigates a question and saves a cited report |
| `handoff` | summarizes a chat so another session can continue |
| `wizard` | writes a guided script for steps only you can do |

**Do the checklist first,** on that repo's README and the skills you want. Then install the way its README gives for Claude Code:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

This installs the whole set as a plugin, so `grill-me` and `grilling` arrive together. If you install a single skill by another route, install `grilling` too, because `grill-me` relies on it. The README also offers `npx skills@latest add mattpocock/skills -a <agent>`; that runs unpinned code, so read what it fetched first. After installing, run `/skills` and look for the new names. The README says to run `/setup-matt-pocock-skills` once per repo for its engineering skills; read what that skill asks before you answer.

I have not run these commands. If one fails, the project's README is the source of truth.

### Other skills worth a look

- **Anthropic's own** are published at [anthropics/skills](https://github.com/anthropics/skills) and in the official plugin marketplace (`/plugin`). Same checklist applies.
- **This repo's** skills are in `.claude/skills/`: `/setup`, `/checkup` and `/quiz`.
- **Make your own** when you repeat the same instructions: a folder, a `SKILL.md` with a name and a one-line description, and your steps.

### Remove or switch off

- A personal or project skill: delete its folder.
- A plugin's skills: `/plugin`, then disable or uninstall it.
- To keep a skill but stop Claude running it on its own, add `disable-model-invocation: true` to its frontmatter.

## MCP servers

### What they are

A server gives Claude new tools. A **remote** server runs elsewhere and you connect by URL. A **local** (stdio) server is a program that starts on your computer, so it has your user's access to files and network. Anything a server returns, such as a web page or a ticket, can contain text written to steer Claude. That is **prompt injection**, so be stricter with servers that fetch content you don't control.

### Add, list and remove

```bash
claude mcp add --transport http <name> <https-url>          # a remote server
claude mcp add --transport stdio <name> -- <command> <args> # a local program
claude mcp list                  # servers and their health
claude mcp get <name>            # details of one
claude mcp remove <name>
```

Inside a session, `/mcp` shows status, signs you in, and toggles a server off without removing it. If a server needs a sign-in, `claude mcp login <name>` runs it. Run `claude mcp logout <name>` before `claude mcp remove <name>`, because removing a server does not revoke its stored token.

### Scope

| Scope | Flag | Stored | Shared in the repo |
|---|---|---|---|
| Local (default) | `--scope local` | `~/.claude.json` | no |
| Project | `--scope project` | `.mcp.json` at the repo root | yes |
| User | `--scope user` | `~/.claude.json` | no |

Start with local. A repo's `.mcp.json` can name servers that start on your machine, so Claude Code asks you to approve each one the first time. Read what it would run before you approve, and treat a `.mcp.json` in someone else's repo as code.

### Secrets

Never type a token into the chat, and never commit one to `.mcp.json`. Where a server needs a key, reference an environment variable in the config, such as `"Authorization": "Bearer ${MY_API_KEY}"`, and set that variable from your password manager or Vault when you start Claude ([secrets](secrets.md)). Don't paste a key on the `claude mcp add` command line either: it lands in your shell history.

### Keep a server out of a project

For a repo that doesn't need a server, deny it in `.claude/settings.local.json` (kept out of git), using the pattern `mcp__<server>` in the permission deny list, and switch it off in `/mcp`. A local server still launches until you switch it off there.

### Check list for each server

The checklist above, plus:

- Which tools does it add? Do any write, send or delete?
- What does it connect to, and with whose login?
- Can you give it a read-only account?
- Will you notice if it changes? Pin a version where you can.

## You're done when

- `/skills` lists a skill you chose on purpose, and you can say where its folder is.
- You can remove it again.
- `claude mcp list` shows only servers you added, and you can say what each one is allowed to touch.

## Not covered

Choosing particular MCP servers, building your own skill or server in depth, and any team-wide or managed setup.
