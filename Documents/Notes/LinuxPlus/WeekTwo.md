---
tags:
  - linux-plus
  - lab
course: CompTIA Linux+
status: complete
---

# Week 2 — Storage (lab) and Boot, GRUB 2, kernel (study)

Week 2, Nov 16–22. Done Nov 26, 2026 — overdue catch-up, lab and study both ran Nov 26.

## Lab — Storage / LVM on srv1

srv1 is the Ubuntu Server 26.04 VM (libvirt domain `ubuntu-server`, 192.168.122.11).

### Baseline

Single 40G disk `vda` — vda1 1M, vda2 2G mounted at /boot, vda3 38G holding the system LVM `ubuntu-vg` / `ubuntu-lv` at 19G for `/` (5.7G used, 12G free). That system VG is separate from the lab VG and I didn't touch it.

> [!note]
> The system VG (`ubuntu-vg` / `ubuntu-lv`) is separate from the lab VG (`vgdata`). All LVM work stayed on the new disks vdb/vdc/vdd — the system volumes were never touched.

### Attach the disks

From Kerberos, two 5G disks, attached live and persistent as vdb and vdc:

```shell
sudo qemu-img create -f qcow2 /media/tometri/sdcard/VMs/srv1-disk2.qcow2 5G
sudo qemu-img create -f qcow2 /media/tometri/sdcard/VMs/srv1-disk3.qcow2 5G
sudo virsh attach-disk ubuntu-server /media/tometri/sdcard/VMs/srv1-disk2.qcow2 vdb --driver qemu --subdriver qcow2 --persistent --live
sudo virsh attach-disk ubuntu-server /media/tometri/sdcard/VMs/srv1-disk3.qcow2 vdc --driver qemu --subdriver qcow2 --persistent --live
```

`lsblk` on srv1 confirmed vdb and vdc at 5G with no partitions — exactly what LVM wants.

### Build the LVM

```shell
sudo pvcreate /dev/vdb /dev/vdc
sudo vgcreate vgdata /dev/vdb /dev/vdc
sudo lvcreate -L 5g -n lvdata vgdata
sudo mkfs.ext4 /dev/vgdata/lvdata
sudo mkdir -p /data
```

- `pvcreate` marks the disks as physical volumes LVM can use.
- `vgcreate` pools them into the volume group `vgdata`.
- `lvcreate -L 5g -n lvdata` carves a 5G logical volume out of the pool.
- `mkfs.ext4` puts a filesystem on it.

```mermaid
flowchart TD
    A["Physical disks<br/>vdb, vdc, vdd — 5G each"] --> B["vgdata<br/>volume group"]
    B --> C["lvdata<br/>logical volume — 10G"]
    C --> D["ext4 filesystem<br/>UUID 301cffe9-..."]
    D --> E["/data<br/>mounted via fstab"]
```

Output: both PVs created, VG created, LV created, mke2fs 1.47.2. `blkid` gave the UUID:

```
UUID=301cffe9-fb04-48c0-a922-9db7ead60b16
```

### Mount it persistently

`/etc/fstab` line:

```
UUID=301cffe9-fb04-48c0-a922-9db7ead60b16 /data ext4 defaults 0 2
```

```shell
sudo mount -a
df -h
echo "week2 test" | sudo tee /data/test.txt
cat /data/test.txt
```

`mount -a` returned no error. `df -h` showed `/dev/mapper/vgdata-lvdata` at 4.9G on /data. `cat` returned "week2 test".

### Live extend with a third disk

From Kerberos:

```shell
sudo qemu-img create -f qcow2 /media/tometri/sdcard/VMs/srv1-disk4.qcow2 5G
sudo virsh attach-disk ubuntu-server /media/tometri/sdcard/VMs/srv1-disk4.qcow2 vdd --driver qemu --subdriver qcow2 --persistent --live
```

`lsblk` showed vdd at 5G. Then, one at a time — a multi-line paste only ran the first line, Termius drops multi-line pastes:

> [!warning]
> Termius drops multi-line pastes — only the first line runs. Paste LVM commands one at a time.

```shell
sudo pvcreate /dev/vdd
sudo vgextend vgdata /dev/vdd
sudo lvextend -r -L +5G /dev/vgdata/lvdata
df -h
cat /data/test.txt
```

`lvextend -r` grows the filesystem along with the volume, so there's no separate resize step. Output: "Logical volume vgdata/lvdata successfully resized." `df -h` showed /data at 9.8G — live, no reboot.

### Verify after reboot

```shell
df -h
cat /data/test.txt
lsblk
```

- `/dev/mapper/vgdata-lvdata` 9.8G on /data (1.3M used, 9.3G avail, 1%)
- `cat /data/test.txt` → "week2 test" — the file survived the extend
- `lsblk` — vdb, vdc, vdd all 5G, all feeding `vgdata-lvdata` (10G) at /data
- The fstab mount survived the reboot, so it's persistent, not just a live mount

Snapshot: the `pre-week2-storage` snapshot was requested before the LVM work, but `virsh snapshot-list ubuntu-server` was empty at the check and no snapshot output was ever pasted — so no snapshot is verified for this lab.

## Study — Boot, GRUB 2, and the kernel

### What I inspected

```shell
uname -r
cat /proc/cmdline
ls -lh /boot/
systemctl get-default
systemd-analyze
```

- `uname -r` → `7.0.0-44-generic`
- `/proc/cmdline` → `BOOT_IMAGE=/vmlinuz-7.0.0-44-generic root=/dev/mapper/ubuntu--vg-ubuntu--lv ro console=ttyS0,115200n8 crashkernel=2G-4G:320M,4G-32G:512M,32G-64G:1024M,64G-128G:2048M,128G-:4096M`
- `ls -lh /boot/` → 176M total. Kernels 7.0.0-43 and 7.0.0-44 both present; `vmlinuz` and `initrd.img` symlinks point to 44, `.old` symlinks point to 43 — 43 is the fallback.
- `systemctl get-default` → `graphical.target` — wrong for a server with no GUI, but harmless: graphical pulls in multi-user underneath, which is why pyhttp still worked.
- `systemd-analyze` → 2.426s kernel + 5.785s initrd + 5.997s userspace = 14.209s; `graphical.target reached after 5.993s in userspace`. Initrd is the biggest chunk.

### Kernel modules

```shell
lsmod | head -20
dmesg | head -30
modinfo cfg80211
```

`lsmod` is dominated by netfilter/nftables — xt_connmark, xt_conntrack, xt_MASQUERADE, nft_compat, x_tables, nft_chain_nat, nf_nat, nf_conntrack, nf_tables, nfnetlink — firewall/NAT, which fits a VM on a NAT network.

`dmesg` took four wrong tries first: `dmesg -20`, `dmesg --30`, `dmesg -30`, `dmesg 30` are all invalid usage — it's `dmesg | head -30`. And plain `dmesg | head -30` failed with "read kernel buffer failed: Operation not permitted" — dmesg_restrict means sudo is required. `sudo dmesg | head -30` showed Linux 7.0.0-44-generic, the same kernel command line, BIOS-e820 RAM map, SMBIOS 2.8, DMI "QEMU Standard PC (Q35 + ICH9, 2009), BIOS 1.16.3-debian-1.16.3-2", and "Hypervisor detected: KVM".

> [!tip]
> `dmesg` needs sudo — `dmesg_restrict` blocks plain reads. And `dmesg` takes no count argument; pipe to `head` instead (`sudo dmesg | head -30`).

`modinfo APIC` → "Module APIC not found" — APIC is a built-in CPU feature, not a loadable `.ko` module; `lsmod` only lists loadable modules.

`modinfo cfg80211` — the module I identified:

```
filename:    /lib/modules/7.0.0-44-generic/kernel/net/wireless/cfg80211.ko.zst
description: wireless configuration support
license:     GPL
author:      Johannes Berg
firmware:    regulatory.db, regulatory.db.p7s
depends:     (none)
intree:      Y
```

Used by 0 — no WiFi hardware in the VM, so it's loaded and idle.

### GRUB

```shell
cat /etc/default/grub
ls /boot/grub/
sudo grub-editenv list
```

`/etc/default/grub` as found:

```
GRUB_DEFAULT=0
GRUB_TIMEOUT_STYLE=hidden
GRUB_TIMEOUT=0
GRUB_CMDLINE_LINUX_DEFAULT=""
GRUB_CMDLINE_LINUX=" console=ttyS0,115200n8"
```

Menu hidden, 0 seconds — that's why you have to hold Shift/Esc to see it. `console=ttyS0` in the kernel line is why `virsh console` works on srv1. `ls /boot/grub/` → fonts, gfxblacklist.txt, grub.cfg, grubenv, i386-pc, locale, unicode.pf2. `grub-editenv list` → empty, no saved entry, normal.

### Change the default target

```shell
sudo systemctl set-default multi-user.target
systemctl get-default
```

Then reboot and verify:

```shell
systemctl get-default
systemd-analyze
sudo systemctl status pyhttp.service
curl http://localhost:8000
```

After the reboot: `get-default` = `multi-user.target`. `systemd-analyze` = 1.589s kernel + 5.924s initrd + 5.581s userspace = 13.095s; `multi-user.target reached after 5.578s`. `pyhttp.service` active (running) since Thu 2026-11-26 18:51:32 UTC, PID 1121, and `curl http://localhost:8000` still returned the page — the target change didn't break the Week 3 service.

## Not captured

- My boot-order description in my own words — it isn't in the chat. The verification that counted was the target change + reboot above.
- GRUB menu visibility — the `GRUB_TIMEOUT_STYLE=menu` / `GRUB_TIMEOUT=5` + `update-grub` edit was left as a loose end, not confirmed done. Same for the temporary GRUB entry edit (`systemd.unit=multi-user.target` on the `linux` line).
- No `pre-week2-storage` snapshot was verified — the snapshot list was empty at the check.

Related: [[WeekOne]], [[Arch]]
