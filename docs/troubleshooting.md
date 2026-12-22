# When it breaks

> **Not tried yet.** These recovery steps haven't been rehearsed. Check them against your own router and accounts before you need them.

Read this **before** you change DNS or DHCP, and keep a copy you can open without a network: your clone has it. With DNS down you may not reach GitHub or Claude.

## Before you change anything

- Write down your router's address and sign-in, and its **original** DHCP range and DNS setting, from before any of your own servers.
- Write down a public DNS server's address; you can't look one up during an outage.
- Find where your system sets a fixed address ([Linux](linux.md#linux-notes), [macOS](macos.md#mac-notes), [Windows](windows.md#windows-notes)).
- Export the router's configuration.
- Keep one computer on a cable if you can.

## DNS server is down

Signs: the network is connected, but names don't load. Check which part failed:

```bash
nslookup example.com
nslookup example.com <the public address you wrote down>
```

If only the second works, your DNS server is the problem. If neither works, look at the router or your internet connection first (some networks also block outside DNS).

**Get the house online again:** in the router's DHCP settings, set DNS back to the original value. If the broken server also does DHCP, [move DHCP back](#undo-a-move-to-your-own-dhcp) too. Then, on each device, get a new address ([Linux](linux.md#linux-notes), [macOS](macos.md#mac-notes), [Windows](windows.md#windows-notes)) or reconnect to the network. Devices with a fixed DNS setting must be changed by hand.

**Then fix the server:** is the box powered and reachable (`ping <server address>`)? Is the DNS service running? Is the disk full? What changed last? Point the router back at it only after `nslookup example.com <server address>` answers.

A public server as "second DNS" hides outages, and devices may use it at any time, which skips your blocking.

## Undo a move to your own DHCP

Signs: devices get no address (one starting `169.254` means none), a wrong one, or two clash.

1. Turn **off** DHCP on your new server. If you can't reach it, unplug it, and keep it unplugged until you can.
2. Turn the router's DHCP back **on**, with the original range **and DNS setting**.
3. Get a new address on each device, or restart it.

Only one DHCP server should answer on your network.

**Can't reach the router?** Give one computer a fixed address for the moment, such as `192.168.1.50`, mask `255.255.255.0`, with the router (often `192.168.1.1`) as gateway. Use your own network's numbers, and your system's steps for a fixed address ([Linux](linux.md#linux-notes), [macOS](macos.md#mac-notes), [Windows](windows.md#windows-notes)). Do the steps above, then set the computer back to automatic.

## Lost security key

1. Sign in with your **backup key**. No backup: use the account's recovery codes, or ask your administrator for a work account.
2. Remove the lost key from every account that had it.
3. Delete its SSH public key from GitHub (authentication **and** signing) and from each server's `~/.ssh/authorized_keys`. Commits already verified on GitHub stay verified.
4. If the key also signed you in to a computer, remove it there too.
5. Add a replacement, so you have two again: register it with each account, add its public key to GitHub and your servers, and if you sign with it, point `git config --global user.signingkey` at it.

Locked out of a server over SSH? Use its own screen and keyboard, or your provider's web console (or its rescue mode, if you have no local password), and add the new public key there.

## `git` or `claude` is not found

You installed it, but the terminal says "command not found" (or "not recognized"). Close the terminal **and** VS Code, then open them again: a terminal only learns about new programs when it starts. Still missing? Run `git --version`; if that works and `claude` doesn't, you only need the extension, not the command (see your system's page). On Windows, `python` opening the Microsoft Store means use `py` instead.

## Still stuck?

Undo the last change, one thing at a time. Ask Claude about error messages, but leave out passwords, codes and keys.
