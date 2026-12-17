# Take stock of your network

Only a network you own or run. Find your subnet on your system's page: [Linux](linux.md), [macOS](macos.md) or [Windows](windows.md).

## Scan

| | Command |
|---|---|
| Linux and macOS | `python3 scripts/scan.py 192.168.1.0/24` |
| Linux and macOS, with MAC addresses | `python3 scripts/scan.py 192.168.1.0/24 --sudo` |
| Windows | `py scripts\scan.py 192.168.1.0/24` |
| Windows, with MAC addresses | the same, in an Administrator terminal |

It takes a few minutes. It accepts private addresses only, 1024 at most. Results go to `reports/` as Markdown and JSON.

A scan is a snapshot: devices that are asleep or firewalled can be missing. Some cheap devices dislike being probed and may need a restart.

## Read it

Name every device. Then ask: what's here that I don't recognize, what has a web page with a default password, what still runs telnet or FTP? Check your router too: firmware current, default admin password changed, UPnP off if you don't need it.
