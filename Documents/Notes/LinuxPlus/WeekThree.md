---
tags:
  - linux-plus
  - lab
course: CompTIA Linux+
status: complete
---

# Week 3 — Boot and services (lab) and Packages (study)

Week 3, Nov 23–29. Lab done Nov 26; study done Nov 28–29. Both on srv1, with the package work split across srv1 (APT/dpkg) and rocky1 (DNF/rpm).

## Lab — Boot and services on srv1

### The service

```shell
sudo mkdir -p /srv/www
echo "<h1>Week 3 - srv1</h1>" | sudo tee /srv/www/index.html
sudo nano /etc/systemd/system/pyhttp.service
```

`/etc/systemd/system/pyhttp.service`, as written:

```ini
[Unit]
Description=Week 3 Python HTTP server

[Service]
ExecStart=/usr/bin/python3 -m http.server 8000 --directory /srv/www
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

```shell
sudo systemctl daemon-reload
sudo systemctl enable --now pyhttp.service
sudo systemctl status pyhttp.service
curl http://localhost:8000
```

`enable --now` created the symlink in `multi-user.target.wants`, so it starts on boot. Status: active (running) since Thu 2026-11-26 15:42:58 UTC, PID 2890. `curl http://localhost:8000` → `<h1>Week 3 - srv1</h1>`.

### Prove it starts on boot

Reboot, SSH back in, same two checks. After the reboot: active (running) since 15:45:26 UTC, new PID 1113, `curl` still returned the page.

Snapshot: I said I had a `pre-week3` snapshot before the boot-break part, but no `snapshot-list` output was pasted — not verified here.

### Break the boot

fstab backed up to `/etc/fstab.week3.bak` first. fstab was clean — root on the LVM, /boot on vda2, swap file, and the /data line from Week 2:

```
UUID=301cffe9-fb04-48c0-a922-9db7ead60b16 /data ext4 defaults 0 2
```

Then the break, on srv1:

```shell
sudo mkdir -p /mnt/bogus
echo '/dev/nonexistent /mnt/bogus ext4 defaults 0 2' | sudo tee -a /etc/fstab
```

Open the serial console from Kerberos in a separate session first — `console=ttyS0` in the kernel line (Week 2) is why this works:

> [!note]
> Open the serial console *before* rebooting. `console=ttyS0` in the kernel line is why `virsh console` works on srv1.

```shell
sudo virsh console ubuntu-server
```

`Connected to domain 'ubuntu-server'`, escape `^]`. Blank at first — pressing Enter once woke the serial getty and popped up the login prompt.

Then `sudo reboot` on srv1. The console showed:

```
[ TIME ] Timed out waiting for device dev-nonexistent.device - /dev/nonexistent.
[DEPEND] Dependency failed for mnt-bogus.mount - /mnt/bogus.
[DEPEND] Dependency failed for local-fs.target - Local File Systems.
[  OK  ] Started emergency.service - Emergency Shell.
[  OK  ] Reached target emergency.target - Emergency Mode.
```

A bad fstab mount drops you to emergency.target instead of multi-user.target — the same chain from the Week 2 study, now seen live.

> [!warning]
> A bad fstab entry doesn't fail the boot outright — it drops you to emergency.target instead of multi-user.target, after the mount timeout.

### Recovery

From the root emergency shell:

```shell
mount -o remount,rw /
systemctl daemon-reload
nano /etc/fstab
```

Delete only the bogus line, leave the /data line alone. `journalctl -xb | grep "nonexistent"` confirmed the break was real — expecting the device at 16:01:49, then timeouts at 16:03:19, 16:04:49, and 16:12:57, each failing `systemd-fsck@dev-nonexistent.service`.

After the edit, `cat /etc/fstab` showed the bogus line gone, root /boot/swap and the /data line all intact. Then:

```shell
systemctl reboot
```

### Verify the clean boot

```shell
sudo systemctl status pyhttp.service
curl http://localhost:8000
df -h /data
cat /data/test.txt
```

- `pyhttp.service` active (running) since Thu 2026-11-26 16:42:20 UTC, PID 1138, started by systemd on boot
- `curl` → `<h1>Week 3 - srv1</h1>`
- `/data` 9.8G (1.3M used, 9.3G avail, 1%)
- `cat /data/test.txt` → "week2 test"

```mermaid
flowchart TD
    A["Clean boot<br/>pyhttp running"] --> B["Add bogus fstab line<br/>/dev/nonexistent → /mnt/bogus"]
    B --> C["Reboot"]
    C --> D["Timeout waiting for<br/>dev-nonexistent.device"]
    D --> E["Dependency failed<br/>local-fs.target"]
    E --> F["emergency.target<br/>emergency shell"]
    F --> G["mount -o remount,rw /<br/>delete bogus line from fstab"]
    G --> H["Reboot"]
    H --> I["Clean boot<br/>pyhttp running (PID 1138)"]
```

Full arc: service built and enabled, start-on-boot proven, boot deliberately broken, emergency-mode recovery via the serial console, clean boot with everything intact.

Side note: the Starship `[status]` format warning (`[WARN] - (starship::modules::status): Error parsing format string in 'status.format'`) shows on every srv1 login — my synthwave config, not the lab. Non-blocking, fix deferred.

## Study — Packages and software

Two hosts: srv1 (192.168.122.11, APT/dpkg) and rocky1 (192.168.122.31, DNF/rpm).

### Start rocky1

From Kerberos:

```shell
sudo virsh list --all
sudo virsh start rocky
sudo virsh domifaddr rocky
```

`virsh list` showed `rocky` running (Id 26) and `ubuntu-server` running (Id 27); arch, gentoo, kali1, ubuntu-desktop shut off. `domifaddr rocky` → 192.168.122.31/24, MAC 52:54:00:d9:45:07, vnet25. Login user on rocky1 is `tmcduff`, not `rocky1`.

Side step, one line: Starship added to rocky1 the same way as srv1 (install script, then the `.toml` copied via Kerberos) — the synthwave prompt was showing in the rocky1 sessions after.

### APT / dpkg on srv1

High-level = `apt` (resolves dependencies, talks to repos). Low-level = `dpkg` (installs/removes a single .deb, no dependency resolution).

```shell
sudo apt update
apt-cache search tree
apt show tree
```

`apt update` was clean — repos Tailscale stable, `security.ubuntu.com` resolute-security, `us.archive.ubuntu.com` resolute / resolute-updates / resolute-backports. Fetched 2,174 kB, all packages up to date. `resolute` is the codename for Ubuntu 26.04.

`apt-cache search tree` returned hundreds of lines — it searches package names *and* descriptions, substring-style, so anything with "tree" in the name or description shows up.

```shell
apt show tree
sudo apt install -y tree
dpkg -l tree
dpkg -S /usr/bin/tree
```

- `apt show tree` → **2.3.1-1**, Section `universe/utils`, from `resolute/universe`, 125 kB installed / 53.5 kB download, depends only on `libc6 (>= 2.38)`.
- Install: downloaded 53.5 kB, unpacked, set up, man-db trigger, "No services need to be restarted".
- `dpkg -l tree` → `ii tree 2.3.1-1 amd64` — `ii` = installed.
- `dpkg -S /usr/bin/tree` → `tree: /usr/bin/tree`.

Then the full remove:

```shell
sudo apt remove --purge -y tree
dpkg -l tree
which tree
```

After: `dpkg -l tree` → "no packages found matching tree", `which tree` → empty. A real install/remove cycle — unlike rocky1 below.

### DNF / rpm on rocky1

```shell
sudo dnf repolist
dnf info tree
sudo dnf install -y tree
rpm -q tree
rpm -qi tree
sudo dnf remove -y tree
rpm -q tree
```

- `dnf repolist` → appstream, baseos, extras, tailscale-stable.
- `dnf info tree` → 2.1.0-8.el10, from baseos, 108k, GPL-2.0-or-later AND LGPL-2.1-or-later, "File system tree viewer" — Repository `@System`, so it was already installed.
- First DNF run pulled the Tailscale repo metadata and asked to import its GPG key `0x957F5868` (Tailscale Inc. package repository signing key) — answered `y`, normal for a new repo.
- `dnf install -y tree` → "Package tree-2.1.0-8.el10.x86_64 is already installed. Nothing to do." — installed at build time, Nov 8, 12:08 PM CST, per `rpm -qi`. A no-op, not a fresh install.
- `rpm -q tree` → `tree-2.1.0-8.el10.x86_64`.
- `rpm -qi tree` → Build Date Wed 08 Jan 2025, Packager Rocky Linux Build System (Peridot), signed RSA/SHA256 Key ID 5b106c736fedfc85, Source RPM `tree-pkg-2.1.0-8.el10.src.rpm`, Size 110278.
- `dnf remove -y tree` → removed 1 package, freed 108k.
- `rpm -q tree` after → "package tree is not installed".

Same tool, newer version on Ubuntu (2.3.1-1 vs 2.1.0-8.el10).

### Repositories — the two layouts side by side

srv1, `/etc/apt/sources.list.d/ubuntu.sources` — deb822 format, one stanza per source:

```
Types: deb
URIs: http://us.archive.ubuntu.com/ubuntu/
Suites: resolute resolute-updates resolute-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: http://security.ubuntu.com/ubuntu/
Suites: resolute-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

`ls /etc/apt/sources.list.d/` also showed `tailscale.list` (the third-party repo, its own file) and `ubuntu.sources.curtin.orig` (the installer's backup — don't edit that one).

rocky1, `/etc/yum.repos.d/` — `rocky-addons.repo`, `rocky-devel.repo`, `rocky-extras.repo`, `rocky-security.repo`, `rocky.repo`, `tailscale.repo`. There is no `rockybaseos.repo` or `rocky-baseos.repo` — both `cat` attempts said "No such file or directory". In Rocky 10, baseos/appstream live inside `rocky.repo`:

```
[baseos]
name=Rocky Linux $releasever - BaseOS
mirrorlist=https://mirrors.rockylinux.org/mirrorlist?arch=$basearch&repo=BaseOS-$releasever$rltype
#baseurl=http://dl.rockylinux.org/$contentdir/$releasever/BaseOS/$basearch/os/
gpgcheck=1
enabled=1
countme=1
metadata_expire=6h
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-Rocky-10
```

`[appstream]` is identical in shape, AppStream instead of BaseOS. Reading it: mirrorlist (not baseurl) picks a close mirror; `$releasever` = 10, `$basearch` = x86_64; `gpgcheck=1` verifies signatures against the local Rocky 10 key — the DNF equivalent of Ubuntu's `Signed-By`; `enabled=1` is why tree came from baseos; `metadata_expire=6h` re-checks repo metadata after 6 hours. The debuginfo, source, and crb stanzas are all `enabled=0` — debug symbols, source RPMs, and the build-dependency repo are off by default.

So: Ubuntu = deb822 stanzas, `Signed-By` keyring, suites + components. Rocky = INI stanzas, `gpgcheck` + `gpgkey`, mirrorlist + baseurl, `enabled`.

### Archives

On srv1, in `~/pkg-test`:

```shell
mkdir -p ~/pkg-test && cd ~/pkg-test
echo "hello week3" > file.txt
tar czf test.tar.gz file.txt
ls -lh test.tar.gz
tar tzf test.tar.gz
mkdir out && tar xzf test.tar.gz -C out
cat out/file.txt
```

First try was `ecgo` — a typo for `echo`, and Ubuntu suggested `echo` from coreutils. Second try worked. `tar czf` = create, gzip, file. `ls -lh test.tar.gz` → 135 bytes. `tar tzf` listed `file.txt` without extracting. Extracted to `out/`, `cat out/file.txt` → "hello week3" — content survived the round-trip.

### Build from source — GNU hello 2.12

`gcc` and `make` weren't installed — Ubuntu Server is minimal, no compiler by default. It suggested `sudo apt install gcc` / `make 4.4.1-3`. Installed the meta-package:

```shell
sudo apt install -y build-essential
gcc --version
make --version
```

- `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`
- `GNU Make 4.4.1`, built for x86_64-pc-linux-gnu

Then the build, still in `~/pkg-test`:

```shell
wget https://ftp.gnu.org/gnu/hello/hello-2.12.tar.gz
tar xzf hello-2.12.tar.gz
cd hello-2.12
./configure
make
./hello
```

- `wget` → hello-2.12.tar.gz, 1,017,723 bytes (994K), 2.58 MB/s, saved in 0.4s.
- `./configure` → checked gcc, headers, threads, iconv, locale; build system `x86_64-pc-linux-gnu`; created `Makefile`, `config.h`, `po/Makefile`.
- `make` → compiled the `lib/*.o` files, built `lib/libhello.a` with `ar` / `ranlib`, final link `gcc -g -O2 -o hello src/hello.o ./lib/libhello.a`.
- `./src/hello` failed with "No such file or directory" — the built binary is `./hello` in the top level of hello-2.12, not in `src/`.

> [!tip]
> The built binary is `./hello` in the top level of the source tree, not `./src/hello` — `make` links it at the top level.

Install, run, uninstall:

```shell
sudo make install
which hello
hello
sudo make uninstall
which hello
```

- `sudo make install` → binary to `/usr/local/bin/hello` (prefix `/usr/local` from `./configure`), locale files under `/usr/local/share/locale/*/LC_MESSAGES/hello.mo`, info at `/usr/local/share/info/hello.info`, man page at `/usr/local/share/man/man1/hello.1`.
- `which hello` → `/usr/local/bin/hello`
- `hello` → `Hello, world!`
- `sudo make uninstall` → removed the binary, locale files, info, and man page.
- `which hello` after → empty. Source build cleanly removed — same standard as the `tree` package removals.

`~/pkg-test` stays on srv1 for cleanup/evidence.

## Not captured

- The `pre-week3` snapshot was claimed ("I have a snapshot") but no `snapshot-list` output was pasted, so it's not verified here.
- The pyhttp.service unit file was never catted back — the running config is proven by the status output (ExecStart, enabled, symlink in multi-user.target.wants), but `Restart=on-failure` is as written, not re-verified from the file.

Related: [[WeekOne]], [[WeekTwo]]
