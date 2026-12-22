# YubiKey: what it is and why bother (optional)

You were given a YubiKey. You don't have to use it, and nothing else in this repo needs it. This page says what it does and how to start safely. The pages after it add it to your accounts.

> **Not tried yet.** These steps haven't been tested on real keys, and a mistake can lock you out of an account. Keep your current way of signing in until you've checked each step.

## What it is

A small USB (and often NFC) key. When a website or app asks "prove it's you", you plug the key in or tap it, and touch it. That's the whole routine.

## Why it's worth it

Most account break-ins start with a stolen password or a code someone was tricked into typing into a fake site.

- A password can be guessed, leaked or typed into a fake page.
- A text or app code can be read out to a scammer, or typed into a fake page that passes it on.
- A YubiKey **checks which website is asking**. On a fake page it simply doesn't answer. There is nothing for you to be tricked into giving away.
- Using it needs your **touch**, so malware on your computer can't use it silently.

That is why it's a good thing to have even when you already use a password manager.

## Words you'll see

| Word | Meaning |
|---|---|
| **FIDO2 / WebAuthn** | the standard that lets a website talk to your key. WebAuthn is the part browsers speak. |
| **Security key** | the key used as a **second step**, after your password |
| **Passkey** | a sign-in stored on the key (or your phone) that can replace the password. You touch the key and enter its PIN. |
| **PIN** | a code you set on the key itself. It stays on the key; websites never see it. |

## First steps, in this order

1. **Get a second key** if you can, and register both everywhere. Keep one at home or in a drawer. A key can't be copied, so a lost one with no spare means recovery codes or support tickets.
2. **Set a PIN** (4 to 63 characters; a short sentence is better than digits). Use [Yubico Authenticator](https://www.yubico.com/products/yubico-authenticator/) on a computer, or your browser's security key settings. Choose one you'll remember. **Eight wrong tries in a row lock the key's FIDO2 side**, and the only fix is a reset that erases every passkey on it. You'd then sign in with recovery codes and register the key again.
3. **Add it to one low-stakes account first**, [Google](yubikey-google.md) or your [password manager](yubikey-bitwarden.md), and save that account's **recovery codes** before you start.
4. **Test it in a private window** while you're still signed in elsewhere, so a mistake can be undone.
5. Once both keys work, turn off weaker ways in, such as text-message codes, where the account lets you.

Type the PIN only into your system's or browser's own prompt, never into a chat, email or web form.

## Keep in mind

- Don't touch the key unless you just started something that needs it.
- A second step (a security key) is added after your password. A passkey on the key can replace the password. Start with the second step.
- Every account should keep a recovery path that doesn't depend on one key.
- The blue **Security Key** models do the sign-in part only. The **YubiKey 5** models also store codes and more.

## Next

- [Add a key to Google](yubikey-google.md)
- [Add a key to a password manager (Bitwarden)](yubikey-bitwarden.md)
- [Sign in without a password](yubikey-passwordless.md)
- [Use it with your phone](yubikey-phone.md)
- [Proxmox sign-in](yubikey-proxmox.md)
- [Windows sign-in](yubikey-windows.md)
- [Sign your GitHub commits](yubikey-commits.md)
- [Everything else: signing commits, other accounts, Vault, your computer](yubikey.md)
- [Lost a key?](troubleshooting.md#lost-security-key)
