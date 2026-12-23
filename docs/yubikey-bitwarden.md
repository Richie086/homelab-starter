# Add a YubiKey to Bitwarden (optional)

Read [what a YubiKey is and the first steps](yubikey-start.md) first. Menus change; check [Bitwarden's help](https://bitwarden.com/help/setup-two-step-login-fido/) if a screen differs.

> **Not tried yet.** Not tested on a real vault. A password manager holds everything, so rehearse this with a spare account first.

## Before you start

1. **Get the recovery code first.** In the Bitwarden web vault, open **Settings, Security, Two-step login** and choose **View recovery code**. Print it or write it down and keep it outside Bitwarden. It lets you in without the key, so guard it.
2. Have your key and, ideally, a second one.
3. Know that FIDO2 two-step login may need **Premium**. Check the plan page; free accounts can still use an authenticator app.

## Turn it on

1. In the web vault, go to **Settings, Security, Two-step login**.
2. Find **Passkey** (also shown as **FIDO2 WebAuthn**) and choose **Manage**.
3. Enter your master password, then **Read key** or **Add**, and follow the browser prompt: plug in, enter the PIN, touch.
4. Name the key. Add the second key the same way.
5. Close the page, then test: sign out, and sign in again in a private window.

Keep the authenticator app or email code as another method until both keys work.

## Good to know

- The key protects the **sign-in**. Your master password still unlocks the vault.
- The apps and the browser extension may ask for the key at sign-in.
- Mobile: see the phone page when it's written. NFC on a phone often works for sign-in.

## If it goes wrong

- Use the recovery code to turn off two-step login, then set it up again.
- Lost a key: [lost security key](troubleshooting.md#lost-security-key), and remove it on the same page.
