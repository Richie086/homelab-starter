# YubiKey with your phone (optional)

Read [what a YubiKey is and the first steps](yubikey-start.md) first. The key works on phones the same way as on a computer; only how you connect it differs.

> **Not tried yet.** Not tested on real phones. Which model you have decides which connection works.

## Which connection

| Your key | iPhone | Android |
|---|---|---|
| Has **NFC** (the "NFC" models) | tap it on the top back of the phone | tap it on the back, near the NFC antenna (its spot varies by phone) |
| Has **USB-C** | plug in directly (iPhone 15 or later) | plug in directly |
| Has **USB-A** only | needs an adapter | needs an adapter |
| Has **Lightning** | plug in (older iPhones) | n/a |

If you're unsure which you have, the key's page on [yubico.com](https://www.yubico.com/) lists its connections.

## Signing in on the phone

1. Open the app or site that wants the key (browser, Google, Bitwarden and so on).
2. When it asks, hold the key to the phone or plug it in.
3. Enter the PIN if asked, then touch the key.

Sign in once at a time. Don't leave the key stuck to the phone's case or pressed against it.

## The Yubico Authenticator app

It does something different from signing in. It:

- shows **one-time codes** (the six-digit kind) stored on a YubiKey 5, read over NFC or USB;
- lets you manage the key (PIN, passkeys) over NFC or USB.

It does **not** hold your passkeys on the phone, and it isn't needed for ordinary sign-in with the key. The cheaper Security Key models can't store codes.

Get it from the official store only: [Yubico's page](https://www.yubico.com/products/yubico-authenticator/) links the right one for iPhone and Android.

## Phone passkeys are a separate thing

Your phone can hold its own passkeys (iCloud Keychain, Google Password Manager). They sync through your account and don't live on the YubiKey. Keep your YubiKey as a spare way in, not your only one.

## If it doesn't work

- Move the key slowly on the phone's back; NFC spots are small.
- Remove the case, or the key's keyring.
- Try the USB-C connection if the key has one.
- Then a recovery code, or [lost security key](troubleshooting.md#lost-security-key).
