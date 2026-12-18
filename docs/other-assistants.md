# Other AI assistants (optional)

You don't need more than one. Add another if you want a second opinion or already pay for it. Commands and plans change often, so install from the official page. Checked December 2026.

## Read this first

- **This tutorial's guardrails are Claude Code's.** `.claude/settings.json` does nothing for another tool. Set each tool's approval mode yourself: ask before acting, no full access.
- **What protects you with every tool:** the GitHub [ruleset and commit hook](git-safety.md), and [keys that need you](keys.md).
- **Each one sends your code to its own company.** Check the data and training settings before opening a private project.
- **Read an install script before you run it**, and prefer a package or a VS Code extension.
- Run one assistant at a time on a folder, or they overwrite each other.

## OpenAI Codex

In VS Code press `Ctrl+Shift+X`, search **Codex**, check the publisher is **OpenAI** (ID `openai.chatgpt`), install and sign in with your ChatGPT account (the extension is listed from the **paid** Plus plan). In the control under the message box, choose **Ask for approval**. [Official guide](https://developers.openai.com/codex/ide).

## Grok

xAI's [Grok Build](https://x.ai/build) runs in a terminal, so use VS Code's (`` Ctrl+` ``). It has a limited free tier; more use is **paid** ([costs](costs.md)). `grok inspect` shows which rule files it found.

## Cursor

[Cursor](https://cursor.com/download) is a separate editor based on VS Code, not an extension, with a free tier and **paid** plans. Your settings and the Claude Code extension can come along. It also has a terminal agent. Turn on **Privacy Mode** if you don't want your code used for training.

## Share your rules

Many tools read `AGENTS.md`. Keep one set of rules in `CLAUDE.md` and add an `AGENTS.md` next to it:

```markdown
Read and follow CLAUDE.md in this folder.
```

Codex reads global rules from `~/.codex/AGENTS.md`. A rule file is guidance, not a lock.
