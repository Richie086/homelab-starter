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
