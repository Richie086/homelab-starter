# Your rules

Rules are short instructions Claude reads at the start of every session. Start from [the template](../templates/global-CLAUDE.md) and answer:

1. How do you want replies: short or detailed?
2. Which scripting language do you want to read and maintain?
3. Where do your passwords live? If the answer is "a text file" or "my head", set up a password manager first (Bitwarden is one).
4. What should Claude never do without asking?
5. Do you use GitHub? If not, delete the workflow sections for now.

| System | Save it as |
|---|---|
| Linux and macOS | `~/.claude/CLAUDE.md` |
| Windows | `%USERPROFILE%\.claude\CLAUDE.md` |

Optionally copy [the infrastructure rules](../templates/infra.md) to `docs/infra.md` inside that `.claude` folder. If you don't, delete the Infrastructure section from your `CLAUDE.md`.

Add a rule when something goes wrong twice. Remove rules that never matter.
