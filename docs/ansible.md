# Automate with Ansible

Ansible describes how machines should be set up, then makes them match. Start once you have more than one machine or you've done the same steps twice.

## Install

The machine that runs Ansible must be Linux or macOS. **On Windows, use WSL2.**

| System | Command |
|---|---|
| Ubuntu, Debian, WSL2 | `sudo apt install pipx`, then `pipx install --include-deps ansible` and `pipx inject --include-apps ansible ansible-lint` |
| macOS | `brew install ansible ansible-lint` |

In VS Code, install **Ansible** by Red Hat (`redhat.ansible`). Optional settings:

```json
{
  "redhat.telemetry.enabled": false,
  "ansible.lightspeed.enabled": false
}
```

## First playbook: only your own computer

Copy [the example](../templates/ansible/) into a new private project folder, then:

```bash
ansible-playbook local.yml --syntax-check
ansible-playbook local.yml --check --diff    # what would change
ansible-playbook local.yml                   # do it
ansible-playbook local.yml                   # again: nothing should change
```

It creates one file in your home folder. The last run reporting `changed=0` is the point: a good playbook is safe to run twice.

## Before you point it at other machines

- **Dry run first, every time** (`--check --diff`). Some tasks can't be predicted by a dry run, so read the output.
- **You start every run that changes a host.** Claude writes and reviews playbooks; it doesn't run them against your machines.
- **No secrets in the repo.** Fetch them when the playbook runs, or use [Ansible Vault](https://docs.ansible.com/ansible/latest/vault_guide/index.html), and set `no_log: true` on tasks that use them.
- **Log in with an SSH key that needs you** ([keys](keys.md)), as an ordinary user. Use `become` only on the tasks that need it.
- **One host first**, then the rest. Keep another way in when you change SSH or firewall settings.
- Run `ansible-lint` in CI, and pin the versions of any collections you add.

## Baseline a new machine

**Tried once, on an Ubuntu 26.04 virtual machine** (dry run, real run, a second run that changes nothing, a new key login, password login refused, the undo steps, and a machine without `ufw`). Not tried on real hardware, on Debian, or from a Mac. This changes SSH and the firewall, so try it on a virtual machine first.

[baseline.yml](../templates/ansible/baseline.yml) sets up a freshly installed Ubuntu or Debian machine:

- your SSH public key on your user
- key-only SSH, and no root login
- a firewall that allows SSH from your network and blocks other incoming connections
- automatic security updates, and your timezone

You need SSH access to the machine (install `openssh-server` on it), a user with `sudo`, and a key on your computer ([keys](keys.md)). Copy [baseline.yml](../templates/ansible/baseline.yml) and [new-machine.yml](../templates/ansible/new-machine.yml) into your private project folder and put your own values in `new-machine.yml`. Set `baseline_lan` to your home network (your system's page shows how to find it): only addresses in it may connect over SSH, and the playbook stops before changing anything if your computer isn't in it.

First copy your key over and check that it logs you in. Once the playbook has run, passwords won't.

```bash
ssh-copy-id -i ~/.ssh/id_ed25519.pub <you>@192.168.1.50
ssh <you>@192.168.1.50        # must not ask for the machine's password
```

Keep that session open, and keep a way to reach the machine's own screen. Then, from another terminal:

```bash
ansible-playbook -i new-machine.yml baseline.yml --ask-become-pass --check --diff
ansible-playbook -i new-machine.yml baseline.yml --ask-become-pass
```

`--ask-become-pass` asks for your `sudo` password; it isn't saved. On a machine without `ufw`, the dry run stops with an error at the firewall step, because the dry run doesn't install it. That's expected.

Afterwards, open one more new session before you close the first. Then check the firewall on the machine with `sudo ufw status verbose`.

**To undo**, at the machine's screen or in the session you kept open:

```bash
sudo rm /etc/ssh/sshd_config.d/00-baseline.conf
sudo systemctl reload ssh
sudo ufw disable
```

The firewall doesn't cover ports that Docker publishes; Docker adds its own rules ahead of `ufw`. Existing `ufw` rules are kept, so check for ones that allow more than you want.
