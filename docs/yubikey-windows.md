# YubiKey and Windows sign-in (optional)

Read [what a YubiKey is and the first steps](yubikey-start.md) first.

> **Not tried yet, and the easiest place to lock yourself out.** Do your online accounts first. Keep your password or Windows Hello PIN, and a second key, as other ways in.

## What works where

| Your Windows sign-in | Sign in with a security key? |
|---|---|
| **Work or school** computer joined to Microsoft Entra ID | yes, if your administrator allows it |
| **Microsoft account** or **local account** on a home PC | not built in |

For a home PC, the practical use of the key is for **accounts and websites** you open from Windows, not the Windows sign-in itself. Windows Hello (PIN, fingerprint, face) remains the way in.

## Work or school computer

1. Your administrator turns on security key sign-in. Ask them.
2. In **Settings, Accounts, Sign-in options, Security key**, choose **Manage** to set the key's PIN, or add it under your account's [Security info](https://mysignins.microsoft.com/security-info).
3. At the sign-in screen choose **Sign-in options**, then the key icon, plug it in, enter the PIN and touch it.

## Home computer

Don't try to make the key replace your Windows password. Third-party tools exist, such as [Yubico's Windows sign-in options](https://www.yubico.com/products/), but they add moving parts and can lock you out of your own PC. If you try one, make a second administrator account first and keep your password.

Windows does help with websites: when a site asks for a passkey, Windows can use your YubiKey (see [passwordless](yubikey-passwordless.md)).

## If it goes wrong

- Use your password or Windows Hello PIN.
- If neither works on a work PC, your administrator can reset it.
- Lost a key: [lost security key](troubleshooting.md#lost-security-key).
