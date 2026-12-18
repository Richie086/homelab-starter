# Keys that need you

An AI assistant runs commands as you. If a key has no passphrase, it can log in anywhere that key works. Make logging in need **you**.

## Good: a passphrase

```bash
ssh-keygen -t ed25519
```

Set a passphrase. Note that an SSH agent then remembers the unlocked key, and every program you run can use it.

## Better: a YubiKey (or other FIDO2 security key)

**Paid hardware** ([costs](costs.md)).

```bash
ssh-keygen -t ed25519-sk -O verify-required
```

Each use needs the key's PIN and a touch. To use it for your accounts too, see [use a YubiKey](yubikey.md). **Don't touch it unless you just started something that needs it.** Buy two and register both, so a lost key doesn't lock you out.

## The agent

| System | Do this |
|---|---|
| Linux | `ssh-add -c <key>` asks you to confirm each use (needs an askpass program such as `ssh-askpass`). Some desktop keyrings load keys for you: check `ssh-add -l` |
| macOS | See [keys on a Mac](macos.md#keys-on-a-mac) |
| Windows | The OpenSSH Authentication Agent service **stores added keys and doesn't ask again**, even after a reboot. Don't `ssh-add` keys that reach servers; type the passphrase or use a security key |

Never turn on agent forwarding (`ForwardAgent`) to a machine you don't fully control.

Security keys on Windows and in Git Bash have version quirks. These steps are untested there: check with a throwaway use before you rely on it.

## Sign your commits

```bash
git config --global gpg.format ssh
git config --global user.signingkey <path to your .pub file>
git config --global commit.gpgsign true
```

On GitHub, add the public key **twice**: once as an authentication key, once as a signing key. Check on your first pull request: its commits show "Verified".

Keys only protect SSH remotes. If you cloned over HTTPS, switch with `git remote set-url origin git@github.com:<owner>/<repo>.git`. The `gh` login still works either way.

## What keys don't cover

Saved logins skip all of this: `gh`, cloud command-line tools, a password manager or vault session left unlocked, a browser Claude can drive. Log out or lock when you're done. See [Git habits](git-safety.md).
