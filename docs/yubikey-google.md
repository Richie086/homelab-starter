# Add a YubiKey to Google (optional)

Read [what a YubiKey is and the first steps](yubikey-start.md) first. Menus change; if a screen doesn't match, use [Google's help](https://support.google.com/accounts/answer/6103523).

> **Not tried yet.** Not tested on a real account. Keep your current sign-in until the key works.

## Before you start

- Be signed in to your Google account on a computer, in Chrome, Edge, Firefox or Safari.
- Have your key and, ideally, a second one.
- Save your backup codes: open [2-Step Verification](https://myaccount.google.com/signinoptions/two-step-verification), find **Backup codes**, and store them in your password manager or on paper.

## As a second step (start here)

1. Open [2-Step Verification](https://myaccount.google.com/signinoptions/two-step-verification) and sign in again if asked.
2. Choose **Add security key** (it may sit under **Passkeys and security keys**).
3. Follow the prompts: plug the key in, enter its PIN if asked, and touch it.
4. Name it, for example "YubiKey A".
5. Repeat for the second key.
6. Sign out and back in, in a private window, to check it works. A new key may take up to a few days to count everywhere.

## As a passkey (can replace the password)

Open [Passkeys](https://myaccount.google.com/signinoptions/passkeys) and choose **Create a passkey**, then pick **Use another device** or **security key**. You'll sign in with the key's PIN and a touch, with no password.

Passkeys need the PIN. A forgotten PIN means a reset, which erases every passkey on the key. Keep the second step too, with your password, until passkeys feel routine.

## Advanced Protection (optional, stricter)

Google's [Advanced Protection](https://landing.google.com/advancedprotection/) requires security keys and limits recovery, so it's harder to get back in if you lose both. Only turn it on with two working keys and your recovery path written down.

## If it goes wrong

- Key not recognised: try another USB port, and remove other keys.
- Locked out: use a backup code, or [Google's recovery](https://support.google.com/accounts/answer/7682439).
- Lost a key: [lost security key](troubleshooting.md#lost-security-key), then remove it in the same Google page.
