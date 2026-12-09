---
tags:
  - linux-plus
  - lab
course: CompTIA Linux+
status: partial
---

# Week 4 — Processes, logs, resources (study) and Users, permissions, cgroups (lab)

Week 4, Nov 30–Dec 6. Study and lab Parts 1–2 done Dec 9, 2026 on srv1 — catch-up, after the Week 1 study in the same session. The phase-check rebuild and Self-check 1 are parked for the next session.

## Study — Processes, logs, and resources

### Part 1: what's running, memory, disk, logs

```shell
ps aux | head -20
free -h
df -h
du -sh /var/log /srv /home/srv1/pkg-test
journalctl -u pyhttp.service --no-pager | tail -20
ls -lh /var/log | head -20
```

- `ps aux`: PID 1 is systemd, the rest are kernel threads, nothing hogging CPU.
- `free -h`: 1.6G RAM, 491M used, 1.1G available. Swap 2.0G, basically unused (4K).
- `df -h`: `/` 19G, 6.5G used, 12G free (37%). `/data` still 9.8G, 1.3M used — Week 2 LVM intact.
- `du`: `/var/log` 50M, `/srv` 12K, `pkg-test` 9.5M. The two `Permission denied` lines on `/var/log/private` and `/var/log/chrony` are normal — those need `sudo du`.
- `journalctl -u pyhttp.service`: stopped Nov 26, Nov 28, Nov 29; started Dec 9 20:04:14. The tail cut off at the Dec 9 20:35:28 stop line, so pyhttp looked dead — it wasn't.
- `ls -lh /var/log`: `auth.log`, `alternatives.log`, `apt`, `dmesg`, `cloud-init.log` — the usual rotation, `auth.log.1/.2.gz/.3.gz` behind it.

### pyhttp is alive

```shell
systemctl status pyhttp.service --no-pager
curl http://localhost:8000
```

Active (running) since Wed 2026-12-09 20:35:29 UTC, Main PID 23185 (python3). `curl` returns `<h1>Week 3 - srv1</h1>`.

> [!note]
> The journal tail cut off right at the stop line, so pyhttp looked dead. It had restarted at 20:35:29 — the Week 3 service still proves itself on boot.

### Part 2: runaway process drill

```shell
yes > /dev/null &
echo $!
```

`[1] 24293` — the hog's PID.

```shell
ps -o pid,ni,%cpu,comm -p 24293
top -b -n 1 | head -15
```

`ps` showed 24293, NI 0, **99.8% CPU**. `top` showed it at 90.9%, 0.5% memory — a CPU bottleneck, not memory. Load average already climbing (0.46).

```shell
renice -n 10 -p 24293
ps -o pid,ni,%cpu,comm -p 24293
kill 24293
ps -p 24293
```

- `renice`: `24293 (process ID) old priority 0, new priority 10` — `ps` confirmed NI 10, but %CPU stayed **99.8%**.
- `kill 24293`: `[1]+ Terminated  yes > /dev/null`, final `ps` empty.

> [!warning]
> `renice` didn't drop it from 99.8% CPU. Nice only changes priority *relative to other processes* — with idle CPU available, a niced hog still takes it. It matters under contention, not in isolation. `kill` is what actually stops it.

### Part 3: journal errors, swap, RAID

```shell
journalctl -p err --no-pager | tail -20
swapon --show
cat /proc/mdstat
lsblk -f
```

Journal errors, all explained, none critical:

- `systemd-tmpfiles`: failed symlink `/run/initramfs/lib64/ld-linux-x86-64.so.2`, not a directory — recurs every boot, benign.
- Kernel `KHO: Failed to reserve lowmem scratch buffer` and `shpchp 0000:07:00.0: pci_hp_register failed with error -16` / `Slot initialization failed` — QEMU hotplug noise, every boot, benign.
- `snapd.service` and `systemd-journald.service` watchdog timeouts, Nov 26 and Nov 28 — transient, both recovered.
- `sshd-session[1488]: error: mm_reap: child terminated by signal 15`, Nov 28 — a session killed on shutdown, expected.
- `chronyd`: `Could not receive NTS-KE message` from 2.ntp.ubuntu.com / ntp-bootstrap.ubuntu.com, Dec 9 20:21 — NTP TLS hiccup, transient.

Swap and RAID:

```
NAME      TYPE SIZE USED PRIO
/swap.img file   2G   4K   -1
Personalities :
unused devices: <none>
```

- Swap is `/swap.img`, a 2G **file**, 4K used, prio -1 — not a partition.
- `mdstat`: no personalities, unused devices `<none>` — **no RAID configured**, which is correct for this lab.
- `lsblk -f`: vda2 ext4 `/boot`, vda3 LVM system VG, vdb/vdc/vdd all LVM members of `vgdata`, lvdata ext4 UUID `301cffe9` on `/data`. The loop devices at 100% are snap squashfs mounts — read-only by design, not a disk-full problem.

**Bottleneck call:** the `yes` hog was CPU-bound (99.8% CPU, 0.5% memory). The system itself isn't — 1.1G RAM available, 12G free on `/`.

Storage, fstab, and LVM growth are already verified from Weeks 2–3 — this finishes processes, logs, and resources.

## Lab — Gates first, then users, permissions, cgroups

Three gates before any destructive step, in order: Kerberos disk, Week 2/3 evidence, named snapshot.

### Gate 1: Kerberos disk

```shell
df -h /
df -h /home
```

- `/` — 37G, 31G used, **4.3G avail, 88%**. Was 91% / 3.4G on Nov 25, so about 0.9G freed since then. Still low.
- `/home` — 190G, 121G used, 60G avail, 68%. Fine.
- SD card — 469G, **178G avail, 61%**. The rebuild has room where the disks live. It was 238G free Nov 25, so ~60G went somewhere since then, but 178G is plenty.

Where `/` sits: `/usr` 18G (the system itself, don't touch), `/var` 17G, `/opt` 2.1G, `/var/log` 1.1G, `/var/cache/apt` 887M (safe to clean), `/var/lib/libvirt/images` 1005M (the default pool), `/tmp` 19M (nothing).

`sudo apt clean` bought back ~0.9G: `/` is now **5.2G avail, 86%**.

```shell
sudo du -sh /var/lib/* 2>/dev/null | sort -rh | head -15
journalctl --disk-usage
```

`/var/lib` is 13G, and two things dominate:

- **`/var/lib/containerd` — 6.7G**, the biggest single chunk
- **`/var/lib/snapd` — 3.8G**
- Libvirt pool is just the 1005M: `gentoo.iso` 988M (Dec 3), `templeos.iso` 17M, plus an `arch.iso` symlink to the SD card

Journal is only 106M, so `/var/log`'s 1.1G is plain logs, not journal.

```shell
sudo du -sh /var/lib/containerd/* 2>/dev/null | sort -rh | head -10
docker images 2>&1 | head -20
sudo du -sh /var/lib/snapd/snaps/* 2>/dev/null | sort -rh | head -10
snap list 2>&1 | head -20
```

- `ghcr.io/open-webui/open-webui:main` — 6.68G disk usage
- `searxng/searxng:latest` — 382M
- snapd's 3.8G is mostly **Ollama 1.8G** plus GNOME/Mesa bases

> [!warning]
> Don't prune containerd. The 6.7G is the live local AI stack on Kerberos — Open WebUI + Ollama — not junk. The other snaps showing `broken` in `snap list` are just their base packages, not something to delete blind.

Gate 1 verdict: **pass, with caution.** `/` is 5.2G avail after `apt clean`, the SD card is 178G avail where the new disk and the rebuild live. The only easy, safe reclaim left is the `gentoo.iso` at 988M in the default pool — installer media, gentoo install hasn't happened yet, and it could live on the SD card instead. Left for now, not blocking anything.

### Gate 2: capture Week 2/3 evidence on srv1

```shell
{
echo "=== df -h ==="; df -h
echo "=== lsblk ==="; lsblk
echo "=== /data/test.txt ==="; cat /data/test.txt
echo "=== fstab ==="; cat /etc/fstab
echo "=== pyhttp.service ==="; cat /etc/systemd/system/pyhttp.service
echo "=== pyhttp status ==="; systemctl status pyhttp.service --no-pager
echo "=== curl ==="; curl http://localhost:8000
echo "=== vgdisplay ==="; sudo vgdisplay vgdata
} > ~/week2-3-evidence.txt 2>&1
cat ~/week2-3-evidence.txt
```

It all checks out:

- `/data` 9.8G, `test.txt` still says `week2 test`
- `lsblk`: vdb/vdc/vdd 5G each → `vgdata-lvdata` 10G on `/data`
- `fstab` clean, UUID `301cffe9` for `/data`, no bogus line
- pyhttp unit file, as catted back:

```ini
[Unit]
Description=Week 3 Python HTTP server

[Service]
ExecStart=/usr/bin/python3 -m http.server 8000 --directory /srv/www
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

- pyhttp active, PID 23185, `curl` 200 with the Week 3 page, last GET logged 21:29
- `vgdata`: 3 PVs, VG size <14.99 GiB, 10 GiB allocated, <4.99 GiB free

That closes the Week 3 note's open item — `Restart=on-failure` is now verified from the file, not just as written.

Then off srv1 before the delete:

```shell
scp srv1@192.168.122.11:~/week2-3-evidence.txt ~/week2-3-evidence.txt
ls -lh ~/week2-3-evidence.txt
```

`week2-3-evidence.txt`, 5.0K, in `/home/tometri/` on Kerberos. Gate 2 done.

### Gate 3: named snapshot, verified in the list

From Kerberos:

```shell
sudo virsh snapshot-create-as ubuntu-server pre-week4-rebuild --description "before Week 4 delete/rebuild, Week 2/3 evidence captured" --atomic
sudo virsh snapshot-list ubuntu-server
```

```
----------------------------------------------------------
 pre-week3           2026-11-26 08:03:39 -0600   running
 pre-week4-rebuild   2026-12-09 15:39:02 -0600   running
```

- `pre-week3` — 2026-11-26 08:03, running. It did exist, we just never had the list output before. That closes the Week 2/Week 3 notes' unverified-snapshot gaps.
- `pre-week4-rebuild` — 2026-12-09 15:39, running. Verified in the list.

All three gates cleared. The rebuild can go ahead when we get there.

## Lab — Part 1: three users, shared dirs, setgid + ACLs

On srv1. Three roles:

- **dev1** — developer, group `developers`, writes to `/srv/shared/dev`
- **ops1** — operator, group `operators`, writes to `/srv/shared/ops`
- **audit1** — auditor, group `auditors`, read-only on both via ACL, writes to neither

```shell
sudo groupadd developers
sudo groupadd operators
sudo groupadd auditors
sudo useradd -m -s /bin/bash -G developers dev1
sudo useradd -m -s /bin/bash -G operators ops1
sudo useradd -m -s /bin/bash -G auditors audit1
sudo mkdir -p /srv/shared/dev /srv/shared/ops
sudo chgrp developers /srv/shared/dev
sudo chgrp operators /srv/shared/ops
sudo chmod 2770 /srv/shared/dev /srv/shared/ops
```

The `2` in `2770` is setgid — files created inside inherit the directory's group, not the creator's primary group.

Then the ACLs, giving auditors read-only:

```shell
sudo setfacl -m g:auditors:r-x /srv/shared/dev
sudo setfacl -m g:auditors:r-x /srv/shared/ops
sudo setfacl -d -m g:developers:rwx /srv/shared/dev
sudo setfacl -d -m g:operators:rwx /srv/shared/ops
id dev1
id ops1
id audit1
getfacl /srv/shared/dev
```

First run failed: `sudo: 'setfacl': command not found` — the `acl` package wasn't installed (the `getfacl` error suggested `sudo apt install acl`). Fixed, and the second run worked.

IDs:

```
uid=1001(dev1) gid=1004(dev1) groups=1004(dev1),1001(developers)
uid=1002(ops1) gid=1005(ops1) groups=1005(ops1),1002(operators)
uid=1003(audit1) gid=1006(audit1) groups=1006(audit1),1003(auditors)
```

Each user also got their own primary group (dev1, ops1, audit1) — that's normal `useradd` behavior.

`getfacl /srv/shared/dev`:

```
# file: srv/shared/dev
# owner: root
# group: developers
# flags: -s-
user::rwx
group::rwx
group:auditors:r-x
mask::rwx
other::---
default:user::rwx
default:group::rwx
default:group:developers:rwx
default:mask::rwx
default:other::---
```

Owner root, group `developers`, flags `-s-` — setgid is on. But one gap: auditors have `r-x` on the directory itself, but no **default** ACL for new files inside. A file dev1 creates will be group `developers`, other `---`, so audit1 could list the dir but not read the file. Fixed:

```shell
sudo setfacl -d -m g:auditors:r-x /srv/shared/dev
sudo setfacl -d -m g:auditors:r-x /srv/shared/ops
getfacl /srv/shared/ops
ls -ld /srv/shared/dev /srv/shared/ops
```

`getfacl /srv/shared/ops`: owner root, group `operators`, flags `-s-`, `group:auditors:r-x`, default ACLs for both `operators:rwx` and `auditors:r-x`. `ls -ld`:

```
drwxrws---+ 2 root developers 4096 Dec  9 21:42 /srv/shared/dev
drwxrws---+ 2 root operators  4096 Dec  9 21:42 /srv/shared/ops
```

### Permissions table

| user | group | /srv/shared/dev | /srv/shared/ops |
| --- | --- | --- | --- |
| dev1 | developers | rwx | denied |
| ops1 | operators | denied | rwx |
| audit1 | auditors | r-x (ACL) | r-x (ACL) |

### Boundary tests

```shell
sudo -u dev1 bash -c 'echo "dev note" > /srv/shared/dev/dev1.txt'
sudo -u dev1 bash -c 'echo "x" > /srv/shared/ops/dev1.txt'
sudo -u ops1 bash -c 'echo "ops note" > /srv/shared/ops/ops1.txt'
sudo -u ops1 bash -c 'echo "x" > /srv/shared/dev/ops1.txt'
sudo -u audit1 bash -c 'echo "x" > /srv/shared/dev/audit1.txt'
sudo -u audit1 cat /srv/shared/dev/dev1.txt
```

Every one landed as designed:

- dev1 writes `/srv/shared/dev` ✓, writes `/srv/shared/ops` → **Permission denied** ✓
- ops1 writes `/srv/shared/ops` ✓, writes `/srv/shared/dev` → **Permission denied** ✓
- audit1 writes `/srv/shared/dev` → **Permission denied** ✓, but `cat` reads `dev note` ✓

## Lab — Part 2: cgroups tame the runaway

Same `yes` hog as the study drill, but this time capped with a cgroup instead of just renicing it. `CPUQuota=25%` means a quarter of one CPU.

First try, `systemd-run --scope`:

```shell
systemd-run --scope -p CPUQuota=25% -- yes > /dev/null
ps -eo pid,%cpu,comm | grep yes
top -b -n 1 | head -12
```

That didn't prove the cap: `systemd-run --scope` runs in the **foreground** by default. It authenticated, started `run-p26028-i28828.scope`, then waited — and the `^C` killed the scope along with `yes`. `top` showed 95% idle and no `yes`, and `kill $(pgrep yes)` failed with a usage error: `pgrep` found nothing to kill.

Do it the other way round: start the hog first, then move it into a cgroup.

```shell
yes > /dev/null &
echo $!
```

`[1] 26134` — the new hog's PID.

```shell
sudo mkdir -p /sys/fs/cgroup/hogtest
echo "25000 100000" | sudo tee /sys/fs/cgroup/hogtest/cpu.max
echo <PID> | sudo tee /sys/fs/cgroup/hogtest/cgroup.procs
ps -o pid,%cpu,comm -p <PID>
top -b -n 1 | head -12
```

`25000 100000` is 25% of one CPU in cgroup v2. But the next two lines used the literal `<PID>` placeholder instead of the real PID, so bash errored and `yes` never moved into the cgroup — `top` still showed it at 81.8%.

With the real PID:

```shell
echo 26134 | sudo tee /sys/fs/cgroup/hogtest/cgroup.procs
cat /sys/fs/cgroup/hogtest/cpu.max
cat /sys/fs/cgroup/hogtest/cgroup.procs
sleep 2
ps -o pid,%cpu,comm -p 26134
top -b -n 1 | head -12
```

```
26134
25000 100000
26134
    PID %CPU COMMAND
  26134 87.1 yes
```

`top` showed `yes` at **27.3% CPU** — right on the 25% quota, against 99.8% uncapped. The `ps` line reading 87.1% isn't contradicting it: `ps %CPU` is the lifetime average since the process started (TIME+ 0:23.80, most of it uncapped), while `top` is instantaneous.

> [!tip]
> `ps %CPU` is a lifetime average; `top` %CPU is instantaneous. A process capped partway through its life reads high in `ps` and right in `top`.

Cleanup:

```shell
kill 26134
ps -p 26134
sudo rmdir /sys/fs/cgroup/hogtest
```

The `kill` landed (`[1]+ Terminated  yes > /dev/null`), then verified clean: `ps -p 26134` header only, `pgrep yes` empty, `ls /sys/fs/cgroup/hogtest` → `No such file or directory`.

```mermaid
flowchart TD
    A["yes hog, uncapped<br/>99.8% CPU (PID 24293, study)"] --> B["renice -n 10<br/>still 99.8% — priority, not a cap"]
    B --> C["cgroup hogtest<br/>cpu.max 25000 100000 (25%)"]
    C --> D["top: 27.3% CPU<br/>ps: 87.1% lifetime avg"]
    D --> E["kill 26134<br/>cgroup removed, verified clean"]
```

Renice changes priority, cgroups actually cap the resource.

## Parked for next session

- **Phase check:** delete srv1, rebuild from notes only, timed, re-prove Week 2–3 (LVM `/data`, pyhttp on boot, fstab).
- **Self-check 1** (90 min, closed book).
- Then Week 5: users/groups study, DNS lab on srv1 + gcp1.

## Not captured

- The phase-check rebuild hasn't run yet — parked, not done.
- Self-check 1 hasn't run yet — parked, not done.
- GRUB menu fix from Week 2 — timeout still 0, menu hidden. Still open, carried from Week 2.
- Old gaps now closed: `pre-week3` snapshot verified in the Dec 9 snapshot list; `pre-week4-rebuild` snapshot verified; pyhttp `Restart=on-failure` verified from the catted unit file in the Gate 2 capture.

Related: [[WeekOne]], [[WeekTwo]], [[WeekThree]]
