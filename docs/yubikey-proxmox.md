# YubiKey for Proxmox sign-in (optional)

Read [what a YubiKey is and the first steps](yubikey-start.md) first. This protects the Proxmox **web page** sign-in with a key as a second step.

> **Not tried yet, and a mistake can lock you out of your server's web page.** Rehearse on a spare node or with a spare user first. Menu names are from memory; Proxmox's [user management help](https://pve.proxmox.com/wiki/User_Management#pveum_tfa_auth) is the authority.

## Know before you start

- WebAuthn needs a **host name** and **HTTPS**, not a bare IP address. Open Proxmox at a name like `pve.example.com`, with a certificate your browser accepts.
- Settings and keys are for the whole cluster.
- The key protects the **web interface only**. It doesn't protect SSH or the console.
- Start with a **spare user**, not `root@pam`.

## 1. Tell Proxmox its name

In **Datacenter, Options, WebAuthn Settings**, set the **Relying Party ID** (your host name, with no `https://`) and the **Origin** (`https://pve.example.com:8006`).

## 2. Make recovery keys first

In **Datacenter, Permissions, Two Factor**, add **Recovery Keys** for the user and save them outside Proxmox (password manager or paper). Do this before you add the key.

## 3. Add the YubiKey

1. In the same **Two Factor** panel choose **Add**, then **WebAuthn**.
2. Pick the user, name the key, and follow the browser prompt: plug in, PIN, touch.
3. Add the second key as another entry.

## 4. Test

In a private window, sign in as the spare user. You should be asked for the key after the password. Only after both keys work and recovery keys are saved should you add one for `root@pam`, and keep a way in through the server's own console.

## If it goes wrong

- Locked out of the web page: use a recovery key, or the server's own console. A root user on the host can remove the entry with Proxmox's `pveum` tool (see the help linked above).
- "Origin" errors: the name in the address bar must match the Origin you set, exactly.
- Lost a key: [lost security key](troubleshooting.md#lost-security-key), and remove it in the same panel.
