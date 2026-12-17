# Working with Claude

Same on every system; on a Mac, use `Cmd` where this says `Ctrl`.

## Before your first message

1. **Set the permission mode to Manual**, using the mode selector in the chat box. New installs may start in **auto mode**, where Claude edits and runs things without asking you each time.
2. Open VS Code's settings (`Ctrl+Shift+P`, "Preferences: Open User Settings (JSON)") and add:

```json
{
  "telemetry.telemetryLevel": "off",
  "security.workspace.trust.enabled": true,
  "extensions.autoUpdate": "off",
  "claudeCode.initialPermissionMode": "default"
}
```

The last line makes new chats start in Manual mode; a project's settings can't do that for the extension. With auto-update off, update VS Code and extensions yourself, regularly.

## Habits

- **Permission prompts are your control.** Read each one. Say no when unsure and ask why it wants that.
- **Plan first** for anything bigger than one small change (plan mode).
- **`CLAUDE.md` files are standing instructions:** one for you, one per project.
- **Claude can see your open file and selection.** Close anything holding a secret.
- **Terminal:** read a command before you run it, especially a pasted one.
- **Privacy:** check your Claude account's settings, including whether your chats may be used for training.

Official docs: <https://code.claude.com/docs/en/vs-code>
