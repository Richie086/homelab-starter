# YubiKey: sign in without a password (optional)

Read [what a YubiKey is and the first steps](yubikey-start.md) first. Do the second-step setup on an account ([Google](yubikey-google.md), [Bitwarden](yubikey-bitwarden.md)) before this.

> **Not tried yet.** Not tested on real keys. Dropping a password is the step most likely to lock you out. Keep your password and recovery codes until you've tested the key more than once.

## What "passwordless" means here

A **passkey** stored on your YubiKey proves who you are, so the site doesn't ask for a password. You plug in or tap the key, enter its PIN, and touch it. The PIN stays on the key.

A **second-step security key** is different: you still type your password first, then use the key.

## How it differs from a second step

| | Second step | Passkey on the key |
|---|---|---|
| Password typed? | yes | no |
| Needs the PIN? | sometimes | always |
| Takes a slot on the key? | no | yes; a key stores a limited number of passkeys |
| If you lose the key | password still works | you need another key or recovery codes |

## When it's a good idea

- You have **two keys**, both registered, and recovery codes saved outside the account.
- You've signed in with each key at least twice, in a private window.
- The account lets you keep a fallback (a password, or recovery codes).

## When to wait

- You have one key.
- You don't remember the PIN. **Eight wrong tries lock the FIDO2 side**, and a reset erases every passkey on the key.
- The site would remove your password entirely (for example Microsoft's "passwordless account"). Read what it changes first.

## Steps

1. Pick the account and find its **Passkeys** or **Security keys** page ([Google passkeys](https://myaccount.google.com/signinoptions/passkeys), for example).
2. Choose to create a passkey and pick **security key** or **another device**.
3. Plug in the key, enter its PIN, touch it, and name the passkey after the key ("YubiKey A").
4. Repeat with the second key.
5. In a private window, sign in using only the key. Do it twice.
6. Leave the password in place for now. Remove it only once you're sure.

## If it goes wrong

Use a recovery code or your second key, then [lost security key](troubleshooting.md#lost-security-key) if one is gone. If the PIN is blocked, reset the key (in [Yubico Authenticator](https://www.yubico.com/products/yubico-authenticator/) or your browser's security key settings) only after you've saved recovery paths for every account that used it.
