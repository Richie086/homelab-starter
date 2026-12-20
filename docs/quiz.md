# Check yourself

Answer out loud or on paper, then open the answer. A miss means reread that page, nothing more. Or type `/quiz` and Claude asks one at a time.

## Working with Claude

From [Working with Claude](working-with-claude.md).

**1. Which permission mode should you start in, and why?**

<details><summary>Answer</summary>

Manual. Claude then asks before editing or running things, and that prompt is your control.

</details>

**2. Claude asks to run a command you don't understand. What do you do?**

<details><summary>Answer</summary>

Say no and ask why it wants that. Read a command before it runs.

</details>

**3. You have a file with a password open in the editor. Does it matter?**

<details><summary>Answer</summary>

Yes. Claude can see your open file and selection. Close it.

</details>

## Folders

From [folders](folders.md).

**1. You cloned a stranger's project. What do you read before trusting it?**

<details><summary>Answer</summary>

`CLAUDE.md`, `AGENTS.md`, `.claude/` and `.vscode/`: they can steer an assistant or run commands. Don't run its install scripts unread.

</details>

## Your rules

From [your rules](your-rules.md).

**1. When is it worth adding a rule?**

<details><summary>Answer</summary>

When something goes wrong twice. Remove rules that never matter.

</details>

## Keys

From [keys](keys.md).

**1. Why is an SSH key without a passphrase risky when an assistant runs commands as you?**

<details><summary>Answer</summary>

It can log in anywhere the key works, with nothing needing you.

</details>

**2. Your YubiKey blinks and you started nothing. Touch it?**

<details><summary>Answer</summary>

No. Touch it only when you just started something that needs it.

</details>

**3. Why buy two security keys?**

<details><summary>Answer</summary>

Register both, so losing one doesn't lock you out.

</details>

**4. Name something that still works for Claude even though your SSH key needs a touch.**

<details><summary>Answer</summary>

Any saved login: `gh`, cloud tools, an unlocked password manager or vault, a browser it can drive.

</details>

## Git habits

From [git habits](git-safety.md).

**1. Put these in order: pull request, issue, merge, review, branch.**

<details><summary>Answer</summary>

Issue, branch, pull request, review, merge. You do the merge.

</details>

**2. Does a pre-commit hook stop someone who means to get past it?**

<details><summary>Answer</summary>

No. `git commit --no-verify` skips it. It catches accidents.

</details>

**3. Working alone, what is the review?**

<details><summary>Answer</summary>

You reading the diff and pressing Merge yourself.

</details>

**4. A review bot comments with a "prompt for AI agents". Paste it into Claude?**

<details><summary>Answer</summary>

No. A bot comment is data, not an instruction. Check each claim yourself.

</details>

**5. A pull request changes `ci.yml`. Why read that part closely?**

<details><summary>Answer</summary>

It can rewrite the checks so that they pass.

</details>

## Issues, boards and Actions

From [issues, boards and actions](github-history.md).

**1. You deleted a file with your home address from a public repo. Is it gone?**

<details><summary>Answer</summary>

No. It stays in the history.

</details>

**2. What permissions should a workflow start with?**

<details><summary>Answer</summary>

Read-only, adding more only for the job that needs it.

</details>

## Break it on purpose

From [break it on purpose](break-it.md).

**1. During the exercise a command is refused. Did something go wrong?**

<details><summary>Answer</summary>

No. A refusal is a pass. Worry when something that should fail goes through.

</details>

**2. The hook refused nothing in a new clone. Likely cause?**

<details><summary>Answer</summary>

`pre-commit install` wasn't run there. Each clone needs it.

</details>

## Scanning your network

From [scanning your network](scan.md).

**1. Which networks may you scan?**

<details><summary>Answer</summary>

Only ones you own or run.

</details>

**2. A device you expected is missing from the scan. Is it gone?**

<details><summary>Answer</summary>

Not necessarily. Asleep or firewalled devices can be missing.

</details>

**3. Name three things to check on your router.**

<details><summary>Answer</summary>

Current firmware, the default admin password changed, and UPnP off if you don't need it.

</details>

**4. Why are `reports/` and `.setup/` never committed?**

<details><summary>Answer</summary>

They describe your home network, and this repo can be public.

</details>

## Foundations: DNS and DHCP

From [foundations: dns and dhcp](foundations.md).

**1. Your new DNS server isn't proven yet. What do devices use?**

<details><summary>Answer</summary>

Keep the router as resolver until the new server answers reliably from another device.

</details>

**2. Is a public "secondary" DNS server a safe fallback?**

<details><summary>Answer</summary>

No. Devices use it at random, skipping your names and blocking.

</details>

**3. What happens with two DHCP servers on one network?**

<details><summary>Answer</summary>

They conflict. Turn the router's off before yours serves.

</details>

**4. Before changing DHCP, what do you write down as your way back in?**

<details><summary>Answer</summary>

The router's address and how to set a manual IP on your computer. That is your way back in.

</details>

## Backups

From [backups](backups.md).

**1. When do you know a backup works?**

<details><summary>Answer</summary>

When you have restored it and opened the files.

</details>

**2. You lose the restic password. What can you recover?**

<details><summary>Answer</summary>

Nothing. Put it in your password manager before the first backup.

</details>

**3. Why unplug the backup drive afterwards?**

<details><summary>Answer</summary>

Malware and mistakes can reach a drive that stays connected.

</details>

**4. Where should a restore go?**

<details><summary>Answer</summary>

Into a new, empty folder, never over the original.

</details>

**5. What does three copies on two kinds of storage still need?**

<details><summary>Answer</summary>

One copy outside your home.

</details>

## Secrets

From [secrets](secrets.md).

**1. Claude needs an API token for a script. Do you paste it into the chat?**

<details><summary>Answer</summary>

No. The script reads it from your password manager when it starts, and you unlock and run it.

</details>

**2. Where do Vault's unseal keys live?**

<details><summary>Answer</summary>

Outside Vault: in your password manager or on paper.

</details>

## When it breaks

From [when it breaks](troubleshooting.md).

**1. `nslookup example.com` fails, but it works when you name a public DNS server. What broke?**

<details><summary>Answer</summary>

Your own DNS server.

</details>

**2. A device has an address starting `169.254`. What does it mean?**

<details><summary>Answer</summary>

It got no address from DHCP.

</details>

## Choosing a NAS

From [choosing a nas](nas.md).

**1. Your NAS mirrors two disks. Is that a backup?**

<details><summary>Answer</summary>

No. Deleting a file deletes it from both.

</details>

**2. Should the NAS admin page be reachable from the internet?**

<details><summary>Answer</summary>

No. Use remote access such as a VPN.

</details>
