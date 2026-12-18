# When it breaks

Read this **before** you change DNS or DHCP, and keep a copy you can open without a network: your clone has it. With DNS down you may not reach GitHub or Claude.

## Before you change anything

- Write down your router's address, its current DHCP range and DNS setting, and how to sign in to it.
- Export the router's configuration.
- Keep one computer on a cable if you can.

## DNS server is down

Signs: the network is connected, but names don't load. Check which part failed:

```bash
nslookup example.com
nslookup example.com <a public DNS server's address>
```

If only the second works, your DNS server is the problem. If neither works, look at the router or your internet connection first.

**Get the house online again:** if the same server also does DHCP, [move DHCP back](#undo-a-move-to-your-own-dhcp). Otherwise, in the router's DHCP settings, set DNS back to what you wrote down. Then, on each device, get a new address ([Linux](linux.md#linux-notes), [macOS](macos.md#mac-notes), [Windows](windows.md#windows-notes)) or reconnect to the network. Devices with a fixed DNS setting must be changed by hand.

**Then fix the server:** is the box powered and reachable (`ping <server address>`)? Is the DNS service running? Is the disk full? What changed last? Point the router back at it only after `nslookup example.com <server address>` answers.

A public server as "second DNS" hides outages, and devices may use it at any time, which skips your blocking.

## Undo a move to your own DHCP

Signs: devices get no address (one starting `169.254` means none), a wrong one, or two clash.

1. Turn **off** DHCP on your new server.
2. Turn the router's DHCP back **on**, with the range you wrote down.
3. Get a new address on each device, or restart it.

Only one DHCP server should answer on your network.

**Can't reach the router?** Give one computer a fixed address for the moment, such as `192.168.1.50`, mask `255.255.255.0`, with the router (often `192.168.1.1`) as gateway. Use your own network's numbers, do the steps above, then set the computer back to automatic.

## Lost security key

1. Sign in with your **backup key**. No backup: use the account's recovery codes, or ask your administrator for a work account.
2. Remove the lost key from every account that had it.
3. Delete its SSH public key from GitHub (authentication **and** signing) and from each server's `~/.ssh/authorized_keys`. Commits it signed earlier may stop showing as verified once you delete the signing key.
4. Add a replacement, so you have two again.

Locked out of a server over SSH? Use its own screen and keyboard, or your provider's web console, and add the new public key there.

## Still stuck?

Undo the last change, one thing at a time. Ask Claude about error messages, but leave out passwords, codes and keys.
