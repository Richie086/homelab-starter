# Sounds: know when Claude is done, and set reminders

## Put the chime somewhere stable

A hook or timer runs by itself, so point it at your own copy, not at a repo that changes when you pull. From this repo's folder:

| System | Command |
|---|---|
| Linux, macOS | `mkdir -p ~/.claude/scripts && cp scripts/chime.py ~/.claude/scripts/` |
| Windows | `mkdir $env:USERPROFILE\.claude\scripts -Force; copy scripts\chime.py $env:USERPROFILE\.claude\scripts\` |

Test it: `python3 ~/.claude/scripts/chime.py` (Windows: `py $env:USERPROFILE\.claude\scripts\chime.py`).

## A chime when Claude finishes or needs you

A **hook** is a command Claude Code runs by itself at a set moment. `Stop` fires when a reply finishes, `Notification` when Claude is waiting for you. Add this to `~/.claude/settings.json` (Windows: `%USERPROFILE%\.claude\settings.json`), keeping anything already there:

```json
{
  "hooks": {
    "Stop": [
      { "hooks": [{ "type": "command", "command": "python3 ~/.claude/scripts/chime.py" }] }
    ],
    "Notification": [
      { "hooks": [{ "type": "command", "command": "python3 ~/.claude/scripts/chime.py" }] }
    ]
  }
}
```

On Windows use the full path: `py C:/Users/<you>/.claude/scripts/chime.py`.

- Hooks run with your permissions, without asking. Read any hook before you add it, and check a project's `.claude/` for hooks before you trust the folder.
- Start a new chat after editing. If the VS Code panel stays quiet, check `/hooks` and the [hooks documentation](https://code.claude.com/docs/en/hooks).

**Spoken alerts:** swap the command for `spd-say "Claude is done"` (Linux, needs `speech-dispatcher`) or `say "Claude is done"` (macOS). If you have Claude read whole replies aloud, keep it on your own machine and strip out anything that looks like a secret first.

## Alarms at set times

Examples for weekdays at 07:00 and 23:00. The computer must be on and awake.

**Linux (systemd):** copy [the service](../templates/alarms/chime.service) and [the timer](../templates/alarms/chime.timer) to `~/.config/systemd/user/`, then:

```bash
systemctl --user daemon-reload
systemctl --user enable --now chime.timer
systemctl --user list-timers chime.timer
```

**macOS (launchd):** copy [the plist](../templates/alarms/com.example.chime.plist) to `~/Library/LaunchAgents/`, replace `<you>` with your user name, then `launchctl load ~/Library/LaunchAgents/com.example.chime.plist`.

**Windows (Task Scheduler):** in PowerShell, one command per time:

```powershell
schtasks /Create /TN "chime-morning" /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 07:00 /TR "pyw $env:USERPROFILE\.claude\scripts\chime.py"
```

Remove it with `schtasks /Delete /TN "chime-morning"`.

The macOS and Windows alarm steps are untested.
