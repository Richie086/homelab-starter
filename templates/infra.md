# Infrastructure rules

Copy to `docs/infra.md` in your `.claude` folder.

- **The repo is the source of truth.** A change made by hand is written back the same day.
- **Dry run before apply**, where the tool has one.
- **Rollback first**: write how to undo a change before making it. Snapshot before risky ones.
- **Keep a way back in.** On remote access or firewall changes, keep the session open and prove a fresh login works before removing the old path.
- **Check the running state, not the config file** (`ss -tlnp`, `sshd -T`, `dig`, `docker compose ps`).
- **One service at a time**, healthy before the next.
- **Prove it works, not that it started**: end with a real check from a client.
- **Temporary means dated**: open ports and debug flags get a removal date.
- **Fail secure**: an unclear state in login or access control denies.
- **Backups** are copied off the machine and restored once to prove they work.
- **Shell scripts**: `set -euo pipefail`; safe to run twice; never overwrite what a person added.
