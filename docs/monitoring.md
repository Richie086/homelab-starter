# Watch your network with Netdata

[Netdata](https://www.netdata.cloud/) shows live CPU, memory, disk, network and service health, and can alert you. It measures the machines it's installed on, so start with your always-on box ([foundations](foundations.md)). Linux steps below; for other systems see the [official docs](https://learn.netdata.cloud/).

## Install

Download the script, **read it**, then run it on the machine you want to watch:

```bash
wget -O /tmp/netdata-kickstart.sh https://get.netdata.cloud/kickstart.sh
less /tmp/netdata-kickstart.sh
sh /tmp/netdata-kickstart.sh --release-channel stable --disable-telemetry
```

You don't need a Netdata Cloud account (free up to 5 machines, [paid beyond](costs.md)). Don't pass a claim token unless you want your machines' data shown there.

## Lock it down

**The dashboard on port 19999 has no login** and isn't encrypted by default. It tells anyone who can reach it a lot about your machine. In `/etc/netdata/netdata.conf`:

```ini
[web]
    bind to = 127.0.0.1
```

```bash
sudo systemctl restart netdata
ss -tlnp | grep 19999      # should show 127.0.0.1 only
```

To view it from your desktop, open an SSH tunnel and browse to <http://localhost:19999>:

```bash
ssh -L 19999:127.0.0.1:19999 <user>@<server>
```

For everyday use, put it behind a reverse proxy with HTTPS and a login. Never forward the port from your router.

## More than one machine

One Netdata can be the **parent** that collects from the others ([streaming guide](https://learn.netdata.cloud/docs/netdata-parents/parent-child-configuration-reference)). Its API key is a secret: keep it out of your repo, limit `allow from` to your machines' addresses, and use TLS. The parent then has to listen on the network, so firewall it.

## Devices you can't install on

Routers, switches and printers can often be read over SNMP (use version 3 where offered). A simple up/down checker such as [Uptime Kuma](https://github.com/louislam/uptime-kuma) covers the rest.

## Check that it works

Stop a service you don't care about, or unplug a test device, and see that you notice. An alert you've never seen fire is not one to rely on.
