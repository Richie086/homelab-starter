# Where to keep your repositories

```text
~/Repositories/
├── own/           your repositories, one folder each
├── third-party/   other people's code you clone to read or run
└── own-archive/   your old projects, out of the way
```

`~` is your home folder (Windows: `%USERPROFILE%`). Make it once:

| System | Command |
|---|---|
| Linux, macOS | `mkdir -p ~/Repositories/{own,third-party,own-archive}` |
| Windows (PowerShell) | `foreach ($d in "own","third-party","own-archive") { mkdir "$env:USERPROFILE\Repositories\$d" -Force }` |

Why bother: you, and Claude, can tell at a glance whose code it is.

## Third-party code is untrusted

```bash
cd ~/Repositories/third-party
git clone https://github.com/<owner>/<repo>.git
```

- Open it in **Restricted Mode** first, and leave it there if you're only reading.
- Before trusting it, read its `CLAUDE.md`, `AGENTS.md`, `.claude/` and `.vscode/`: they can steer an assistant or run commands.
- Don't run its install scripts before reading them.

On Windows, keep `Repositories` outside OneDrive.
