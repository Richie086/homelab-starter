# The foundations

Pick one, finish it, then pick the next. Before DNS or DHCP, read [when it breaks](troubleshooting.md). Want one place to store and copy data? See [choosing a NAS](nas.md).

## Suggested order

| # | Project | What you get | Needs |
|---|---|---|---|
| 1 | [Password manager](secrets.md) + 2FA | a safe home for every password | nothing |
| 2 | Router hygiene + address plan | known ranges for router, servers and clients | router login |
| 3 | An always-on box | somewhere to run services | mini PC or Raspberry Pi (**paid**); Proxmox if you want VMs |
| 4 | [Backups](backups.md) | copies off the box, with a tested restore | 3 |
| 5 | **DNS server** (Technitium, Pi-hole or AdGuard Home) | names for your devices, ad and malware blocking | 3, 4 first |
| 6 | **DHCP** from that server | one place for addresses and reservations | 5 |
| 7 | HTTPS certificates (Let's Encrypt, DNS challenge) | no more browser warnings | a domain you own (**paid**) |
| 8 | [Monitoring](monitoring.md) (Netdata, Uptime Kuma or Checkmk) | you hear about failures first | 3 |
| 9 | Remote access (WireGuard or Tailscale) | get home without open ports | 3 |
| 10 | [Vault or OpenBao](secrets.md) | secrets for your scripts and services | 4 first |

Once you have more than one machine, [automate with Ansible](ansible.md).

Also worth a look: a second DNS server, a separate Wi-Fi network for IoT devices, a UPS, a start page for your services.

The server side runs on Linux whichever system your desktop uses.

## Before DNS

Give the server a fixed address. Keep the router as your resolver until the new server answers reliably from another device. Once it's your only resolver, a reboot takes "the internet" down for the house; a second DNS server fixes that. A public "secondary" DNS entry is not a fallback: devices use it at random, skipping your names and blocking.

## Before DHCP

This is the step most likely to take your network offline.

- **Two DHCP servers on one network will conflict.** The router's must be off before yours serves.
- **Some ISP gateways won't let you turn it off.** Check first. Workarounds are your own router behind the ISP's, or restricting the gateway's range if it allows that.
- Write down the router's address and how to set a manual IP on your computer. That is your way back in.
- Match the old settings (range, gateway, DNS), and reserve addresses for servers.
- Check the new server answers before devices depend on it. Then renew one device's lease and test.
- **Rollback:** turn yours off, turn the router's back on, reconnect the device.

Pick a time when nobody at home needs the internet.

## Rules for every project

Plan and rollback written first. One change at a time. Keep it in a **private** repo of your own: your addresses and hostnames don't belong in a public one.
