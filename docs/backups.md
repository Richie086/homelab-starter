# Backups you have restored

Set this up before DNS, DHCP or anything else you would miss. **A backup you have never restored is a guess.**

This uses [restic](https://restic.net/): free, open source, encrypted, and the same on Linux, macOS and Windows.

## What to save

- Your server's settings (on Linux, `/etc`) and each service's data.
- Your router's configuration export.
- Files that exist only on one computer, including anything Git doesn't track.
- Your password manager's **password-protected** export (not one tied to your account).

Stop a service, or use its own export, before copying its database. A copy of a database in use may not open. For Proxmox VMs, use its built-in backup.

## Where to put it

Aim for three copies, on two kinds of storage, one of them outside your home. Start with an external drive (**paid**), and unplug it afterwards: malware and mistakes can reach a drive that stays connected.

For a NAS to back up to, see [choosing a NAS](nas.md).

## Install

| System | Command |
|---|---|
| Ubuntu, Debian | `sudo apt install restic` |
| macOS | `brew install restic` |
| Windows | `winget install --id restic.restic` |

## First backup

Point restic at a folder on the drive. On Linux or macOS:

```bash
export RESTIC_REPOSITORY="<drive folder>/restic"
```

On Windows (PowerShell):

```powershell
$env:RESTIC_REPOSITORY = "<drive letter>:\restic"
```

Then, on any system:

```bash
restic init
restic backup <folder to save>
restic snapshots
```

`restic init` asks for a new password. **Put it in your password manager first.** Without it the backup cannot be read, by you or anyone. Type it at the prompt; don't put it in a script, a file in a repo, or the chat.

Put quotes around a path that has spaces.

Some files only an administrator can read, such as most of `/etc`:

- **Linux, macOS:** give them their own repository and run every command for it with `sudo`, naming it with `-r`, since `sudo` may drop the variable above: `sudo restic -r "<drive folder>/restic-system" init`. You also need `sudo` to compare and delete what you restore.
- **Windows:** use PowerShell opened as Administrator, and set `RESTIC_REPOSITORY` again there. `restic backup --use-fs-snapshot` also copies files that are open.

## Restore it now

Restore into a new, empty folder, never over the original:

```bash
restic restore latest --target <new empty folder> --verify
```

`latest` is the newest backup only. If you back up several folders separately, run `restic snapshots` and restore each one by its ID.

restic recreates the full path inside that folder. Open a few files. On Linux or macOS you can compare everything:

```bash
diff -r <folder you saved> <new empty folder>/<full path of that folder>
```

No output means they match (files changed since the backup will show). Delete the restored copy afterwards: it isn't encrypted.

**You're done when** you have opened restored files, and can get the password without the computer you backed up.

## Keep it going

Run this weekly, with a [reminder](alerts.md). A new terminal forgets `RESTIC_REPOSITORY`, so set it again first:

```bash
restic backup <folder to save>
restic check --read-data-subset=10%
```

`check` reads part of the stored data to catch a failing drive. To remove old snapshots and free space, look first at what would go:

```bash
restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 6 --dry-run
```

Then run it again with `--prune` in place of `--dry-run`. That deletes for good.

Restore something every few months, and after any big change.

Running it unattended means restic has to fetch the password itself. Use `--password-command` with your system's keychain or [Vault](secrets.md), not a plain password file.
