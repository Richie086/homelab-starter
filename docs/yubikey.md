# Use a YubiKey (optional)

Skip this if you don't have one; nothing else here needs it. If you do, it is one of the best security upgrades you can make: a sign-in tied to the real website can't be phished, and using the key needs your touch. Other FIDO2 keys mostly work the same way. **Paid hardware** ([costs](costs.md)).

New to YubiKeys? Start with [what it is and why bother](yubikey-start.md), then add it to [Google](yubikey-google.md) or [Bitwarden](yubikey-bitwarden.md).

Menus change. If a screen doesn't match, follow the vendor's page linked in that section.

> **Not tried yet.** These steps haven't been tested, and a mistake can lock you out. Keep another way in until you have checked each one.

## First, so you don't get locked out

1. **Get two keys** and register both everywhere, one kept somewhere else. A key can't be copied.
2. **Set a PIN** with [Yubico Authenticator](https://www.yubico.com/products/yubico-authenticator/). Too many wrong tries block it, and resetting the key erases its sign-ins.
3. **Save each account's recovery codes** in your password manager or on paper.
4. **Test in a private window**, while still signed in elsewhere.

Don't touch the key unless you just started something that needs it. Type the PIN only into your system's or browser's own prompt, never into a chat.

## Sign your commits

A signature shows that a commit was made with your key. Make a key that asks for the PIN and a touch, on each YubiKey:

```bash
ssh-keygen -t ed25519-sk -O verify-required
```

If that fails on an older YubiKey, use `-t ecdsa-sk`. Then tell Git to sign, and add the public key to GitHub, as in [keys that need you](keys.md#sign-your-commits). Your next pull request's commits should show "Verified".

Your system may need one more step: [Linux](linux.md#linux-notes), [macOS](macos.md#keys-on-a-mac), [Windows](windows.md#windows-notes).

## Your accounts

A **passkey** on the key signs you in without typing a password. As a **second step**, the key is used after the password.

| Account | Where to add the key | Notes |
|---|---|---|
| GitHub | Settings, Password and authentication | separate from the SSH key above |
| Google | [2-Step Verification](https://myaccount.google.com/signinoptions/two-step-verification); [help](https://support.google.com/accounts/answer/6103523); for passwordless, [create a passkey](https://myaccount.google.com/signinoptions/passkeys) | a new key may take up to 7 days to work |
| Microsoft, personal | [Advanced security options](https://account.live.com/proofs/manage), add a way to sign in; [help](https://support.microsoft.com/en-us/accounts-billing/security/create-save-passkey) | turning on "passwordless account" removes the password |
| Microsoft 365 (**paid**), work or school | [Security info](https://mysignins.microsoft.com/security-info), add a sign-in method; [help](https://support.microsoft.com/en-us/accounts-billing/work-school/set-up-a-security-key-as-your-verification-method) | your administrator must allow it |
| Password manager | its security or two-step login settings | save its recovery code outside the manager |

If you run the Microsoft 365 tenant yourself, turn on **Passkey (FIDO2)** under Authentication methods in the Entra admin center, and keep a separate emergency administrator.

Adding a key doesn't switch off weaker ways in. Once both keys work, remove SMS codes where the account allows it.

## Vault or OpenBao

Vault's [login MFA](https://developer.hashicorp.com/vault/docs/auth/login-mfa) has no security key option. Two ways to use a YubiKey anyway:

- **Better: sign in through an identity provider** (Vault's OIDC auth method) that requires the key, such as Entra ID or a self-hosted one like Authentik or Keycloak.
- **Simpler: a one-time code** (TOTP) as Vault's MFA, with its secret stored on a YubiKey 5 through Yubico Authenticator. Codes can be phished; the cheaper Security Key models can't store them.

Keep a break-glass login and the unseal keys [outside Vault](secrets.md#level-3-vault-or-openbao).

## Signing in to your computer

The easiest place to lock yourself out. Do the accounts first.

- **Linux:** Yubico's [`pam-u2f` guide](https://support.yubico.com/s/article/Ubuntu-Linux-login-guide-U2F) adds the key to `sudo` or login, on top of your password. Keep a second terminal with a root shell open until it works.
- **macOS:** a YubiKey 5 can be [paired as a smart card](https://support.yubico.com/s/article/YubiKey-for-macOS-login-Advanced-topics). Leave password sign-in allowed.
- **Windows:** security key sign-in is for work computers joined to Microsoft Entra ID, not ordinary local accounts.

## Lost a key?

Follow [lost security key](troubleshooting.md#lost-security-key). Keeping a list of where each key is registered makes it quick.
