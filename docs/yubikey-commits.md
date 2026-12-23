# YubiKey: sign your GitHub commits (optional)

A signature shows a commit came from you. With a YubiKey the signing key never leaves the key, and each signature needs your touch (and PIN).

> **Not tried yet.** Not tested on every system.

The steps are already written. This page ties them together.

1. **Make the key** on each YubiKey, as in [use a YubiKey](yubikey.md#sign-your-commits): `ssh-keygen -t ed25519-sk -O verify-required`.
2. **Tell Git to sign** with it, and add the public key to GitHub **twice** (once to sign in, once as a signing key), as in [keys that need you](keys.md#sign-your-commits).
3. **Do your system's extra step:** [Linux](linux.md#linux-notes), [macOS](macos.md#keys-on-a-mac) or [Windows](windows.md#windows-notes).
4. **Check:** your next pull request's commits show **Verified**.

Expect a pause and a flashing key at each commit. That is the key waiting for your touch. Touch it only when you just ran `git commit`.

If the key isn't there when you commit, Git can't sign and the commit fails. Nothing is lost; plug the key in and try again.
