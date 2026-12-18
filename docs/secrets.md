# Secrets, and the path to Vault

Move up a level when the one you're on starts to hurt. Most people can stay at level 2 for a long time.

## Level 1: a password manager

Every password and token goes in one (Bitwarden is one; its free plan includes the phone apps, [extras are paid](costs.md)), with 2FA on. Nothing in text files, repos or chats. API tokens get the smallest scope and an expiry date.

## Level 2: scripts fetch, files don't store

A small wrapper reads the secret from the password manager when the script starts and passes it in the environment. No `.env` file with real values. You unlock and run it, not Claude.

## Level 3: Vault or OpenBao

Worth it when services need secrets while you aren't there, or you want per-app access and an audit trail. [HashiCorp Vault](https://developer.hashicorp.com/vault/tutorials) and [OpenBao](https://openbao.org/docs/) (an open-source fork) are close cousins; check Vault's license if that matters to you.

A path that doesn't bite:

1. **Play** with a dev server (`vault server -dev`). It forgets everything on exit, so use fake values only.
2. **Have backups and an always-on box first** ([foundations](foundations.md)).
3. **Deploy** with TLS, reachable from your network only.
4. **Keep unseal keys and the break-glass login outside Vault**, in your password manager or on paper.
5. **Stop using the root token.** Give yourself a normal login and each app its own read-only policy (AppRole).
6. **Back it up and restore once** before you depend on it.
7. **Keep a copy of each credential in your password manager**, for the day Vault is down.

Do this as its own private repo and take it one step at a time. Claude can explain and review it; you type every command that shows a secret.
