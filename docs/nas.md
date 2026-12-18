# Choose a NAS (optional)

A NAS (network-attached storage) is a small always-on computer full of disks. It gives your files and virtual machines one home that you can snapshot, back up and copy elsewhere. **Paid hardware, and the disks cost extra** ([costs](costs.md)). You don't need one to start.

> **Not tried yet.** This is a buying checklist; no model here has been tested with this guide.

## What it must do

| Need | Why | Check before buying |
|---|---|---|
| At least 2 drive bays, mirrored | one disk can die | 4 bays leave room to grow |
| Snapshots (ZFS or Btrfs) | undo deletions and ransomware damage | the **exact model** supports them |
| Replication | a second copy on another device | what the other end must be |
| NFS | Linux hosts and Proxmox store VM disks over it | supported, and can be limited to chosen addresses |
| Your choice of disks | some makers restrict brands | the drive compatibility list for that model |
| Security updates | it holds everything | how long the maker supports it |

For VMs, also look for 2.5 Gb networking or faster and SSD support. VM disks on a NAS over 1 Gb feel slow.

## Three common routes

| Route | Suits you if | Watch for |
|---|---|---|
| [Synology](https://www.synology.com/) | you want the least effort | snapshot replication needs Btrfs, which not every model has; check the drive rules |
| [QNAP](https://www.qnap.com/) | you want ZFS in a ready-made box | ZFS needs a model that runs QuTS hero |
| [TrueNAS](https://www.truenas.com/) on your own hardware | you want control and like to tinker | the software has a free edition; you choose, build and maintain the hardware |

## Running VMs from it

Over NFS or SMB, Proxmox can [snapshot VM disks](https://pve.proxmox.com/wiki/Storage) only in the `qcow2` format, and warns that this can be slow. A common compromise: VM system disks on the host's SSD, data and VM backups on the NAS. If the NAS stops, every VM stored on it stops too.

## Three copies

**A mirror is not a backup.** Deleting a file deletes it from both disks.

1. The working copy, with scheduled snapshots.
2. A copy on another device: a second NAS, or a USB drive you unplug.
3. A copy outside your home: replication to a NAS elsewhere, or an encrypted cloud backup (**paid** storage). [restic](backups.md) encrypts before it sends.

A VM copied while running may not start. Use the hypervisor's backup, then copy the backup files. Restore one to prove it works.

## Keep it safe

- Never expose its admin page or file shares to the internet. Use [remote access](foundations.md) instead.
- Turn on two-factor sign-in, use your own admin account and disable the default one.
- Limit each NFS share to the addresses of the machines that need it.
- Turn on disk health checks and [alerts](alerts.md). Add a small UPS (**paid**) if power cuts happen.
