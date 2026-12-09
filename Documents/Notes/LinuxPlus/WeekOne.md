---
tags:
  - linux-plus
  - lab
course: CompTIA Linux+
status: complete
---

# Intro

I'll be taking notes on my studying and labs in preparation for the CompTIA Linux+ Certification

## Setting Up the Labs

I'll be using KVM/labvirt to run my virtual machines. The machines I've currently set up are:

- srv1: ubuntu 26 server
- rocky1: rocky10
- desk1: ubuntu 26 desktop

As this week focuses on installation and orientation the focus is on installing the virtual machines and ensuring they function.

### Installation

All machines have been set up successfully. The ISOs downloaded, the distros installed in VMs, they spin up and run. From the boot screen, I can successfully log in.

### Networking

After logging in successfully I used

```shell
ip -brief address
```
to determine the addresses of each device.

All devices show two things from 'ip -brief address': lo and enp1s0.

 lo shows unknown and 127.0.0.1/8 ::1/128 on all devices. 

srv1 enp1s0: UP 192.168.122.114/24 fe80::5054:ff:fe5c:cd5d/64
rocky1 enp1s0: UP 192.168.122.164/24 fe80::5054:ff:fed9:4507/64
desk1 enp1s0: UP  192.168.122.146/24 fe80::5054:ff:fec3:7451/64

lo is the loopback and are being ignored. The fe80:: bits are link-local ipv6, and also being ignored as of the moment.

They have one NIC each and no host-only adapter attached. For week one this isn't an issue.

#### Pinging

From srv1 I pinged the rocky1 and desk1.

For both: 3 packets transmitted, 3 received 0% packet loss

That checks off the inter-VM ping verification for week one. Meaning, the network is working.

#### DHCP

On the host machine I've run:

sudo virsh net-update default add ip-dhcp-host "<host mac='52:54:00:5c:cd:5d' name='srv1' ip='192.168.122.11'/>" --live --config
sudo virsh net-update default add ip-dhcp-host "<host mac='52:54:00:d9:45:07' name='rocky1' ip='192.168.122.31'/>" --live --config
sudo virsh net-update default add ip-dhcp-host "<host mac='52:54:00:c3:74:51' name='desk1' ip='192.168.122.21'/>" --live --config

This is to add reservations to the live network and save them, and so that they survive a reboot of the host.
> [!tip]
> `--live --config` applies the reservation immediately and saves it, so it survives a host reboot.


Terminal output for all three says: updated network default persistent config and live state. The reservations are saved and active.

After rebooting and using:

```shell
ip -brief addr
```

The addresses show as:

- srv1: 192.168.122.11
- desk1: 192.168.122.21
- rocky1: 192.168.122.31

using:
```shell
 ping -c 3 <addr>
```
I verified the commands took and the interVM network is functional.

#### TailScale

Each device was added to my tailscale mesh successfully. I successfully accessed them via cellphone with tailscale+termius.

### Snapshots and Network Diagram

Each device was snapshotted for week1. Clean installs, interVM network+tailscale mesh functions, ip reservations. A network diagram will be created in cisco packet tracer and included in this directory.

## Study — FHS, file operations, and getting help

Done Dec 9, 2026 on srv1 — catch-up, the lab was done in Week 1 and the study landed with the Week 4 session.

### FHS tour

```shell
pwd
ls -la ~
ls -ld /etc /var /home /usr /boot /srv /tmp /opt
cat /etc/os-release
```

- `pwd` → `/home/srv1` — my home, where `~` points.
- `ls -la ~` — `.bash_history`, `.bashrc`, `.cache`, `.config`, `.lesshst`, `.profile`, `.ssh`, `.wget-hsts`, and `pkg-test` (Week 3's build dir, still there).
- `/etc` — 109 entries, system config. That's where `fstab`, `sshd_config`, and the pyhttp unit live.
- `/var` — variable data, logs in `/var/log` (Week 4 territory).
- `/boot` — kernels and GRUB, the 7.0.0-43/44 files from Week 2.
- `/usr` — programs and libraries, `/usr/bin/hello` went there in Week 3.
- `/srv` — service data, my `/srv/www` from the pyhttp lab.
- `/tmp` — `drwxrwxrwt`, the sticky bit: anyone can write, only the owner can delete.

```
drwxr-xr-x   4 root root 4096 Dec  9 20:34 /boot
drwxr-xr-x 109 root root 4096 Dec  9 20:33 /etc
drwxr-xr-x   3 root root 4096 Nov  8 18:28 /home
drwxr-xr-x   2 root root 4096 Aug 26 04:45 /opt
drwxr-xr-x   3 root root 4096 Nov 26 15:40 /srv
drwxrwxrwt  13 root root  260 Dec  9 21:06 /tmp
drwxr-xr-x  12 root root 4096 Aug 26 04:45 /usr
drwxr-xr-x  13 root root 4096 Nov  8 19:24 /var
```

`/etc/os-release`:

```
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
VERSION_ID="26.04"
VERSION="26.04.1 LTS (Resolute Raccoon)"
VERSION_CODENAME=resolute
ID=ubuntu
ID_LIKE=debian
```

### File operations

```shell
mkdir -p ~/week1-test/subdir
echo "week1 test" > ~/week1-test/file1.txt
cp ~/week1-test/file1.txt ~/week1-test/subdir/file2.txt
ls -R ~/week1-test
mv ~/week1-test/subdir/file2.txt ~/week1-test/renamed.txt
cat ~/week1-test/renamed.txt
```

`ls -R` showed `file1.txt` + `subdir/file2.txt`; after the `mv`, `cat renamed.txt` gave `week1 test`.

### Getting help

```shell
ls --help | head -20
whatis ls
type ls
which ls
man -w ls
```

`ls --help` (first 20 lines):

```
List directory contents.
Ignore files and directories starting with a '.' by default

Usage: ls [OPTION]... [FILE]...

Options:
      --help
          Print help information.
      --format <format>
          Set the display format.
  -C
          Display the files in columns.
  -l, --long
          Display detailed information.
  -x
          List entries in rows instead of in columns.
  -T, --tabsize <COLS>
          Assume tab stops at each COLS instead of 8 [env: TABSIZE=]
  -m
          List entries separated by commas.
```

- `whatis ls` → `ls (1) - List directory contents. Ignore files and directories starting wit...` (cut off in the terminal).
- `type ls` → `ls is aliased to 'ls --color=auto'`.
- `which ls` → `/usr/bin/ls`.
- `man -w ls` → `/usr/share/man/man1/rust-ls.1.gz`.

> [!note]
> `man -w ls` returned `rust-ls.1.gz` — Ubuntu 26.04 ships the Rust coreutils, so `ls` is the Rust version. Same command, same flags as the GNU one.

Related: [[CiscoNetworkingBasics]], [[Arch]], [[WeekTwo]]
