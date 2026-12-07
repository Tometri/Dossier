---
tags:
  - linux-plus
  - how-to
course: CompTIA Linux+
---

# Introduction

Along side my studying and primary labs, I'll be setting up a VM with vanilla Arch in order to gain a better understanding of linux itself. I'll be following the installation guide at archlinux.org.

## Partitioning

To identify the disks I use

```shell
lsblk
```

I'll be using a 25gb disk assigned to the VM, which is listed as 'vda'.

I use:

```shell
fdisk -l
```

which shows the disk is recognized by the system: Disk /dev/vda: 25 GiB.

It also shows: Disk /dev/loop0 1.02 GiB. *The installation page insists a result ending in /loop may be ignored as well as rom, airootfs, rpmb. boot0, and boot1 endings.

The partitions required for a chosen device are:

- One partition for the root directory
- For booting in UEFI mode: and EFI system partition

It is suggested to use fdisk to modify the partition tables:

```shell
fdisk /dev/the_disk_to_be_partitioned
```

### Example Layout (UEFI with GPT)

Mount Point | Partition | Type | Suggested Size
/boot | /dev/efi_system_partition | EFI system partition | ~1GiB
[SWAP] | /dev/swap_partition | Linux Swap | At least 4 GiB
/ | /dev/root_partition | Linux x86-64 root (/) | Remainder of the device (At least 23-32 GiB)

### BIOS with MBR
Same as above, without boot.

- [SWAP]
- /

Using

```shell

test -d /sys/firmware/efi && echo UEFI || echo "Legacy BIOS"
```

returns "Legacy BIOS" on my VM.

After using

```shell
lsblk
```

It shows my partition of /dev/vda/vda1, I'm skipping swap and will add a swapfile later if needed. The partition was made using fdisk defaults.

## Format

With vda1 partitioned, I'll format it as ext4 then mount it

```shell
mkfs.ext4 /dev/vda1
mount /dev/vda1 /mnt
```

## Installation

Packages must be downloaded from mirror servers, which are defined in /etc/pacman.d/mirrorlist.

To install a basic, practical package set (base system, a kernel, common firmware, networking tools, a text editor, documentation, and ext4 utilities):

```shell
pacstrap -K /mnt base linux linux-firmware networkmanager nano man-db man-pages e2fsprogs
```
However, using

```shell
 lscpu | grep "Vendor ID"
```
shows "Vendor ID: GenuineIntel", so I'll add intel-ucode.

So the full install will be:

```shell
pacstrap -K /mnt base linux linux-firmware intel-ucode networkmanager nano man-db man-pages e2fsprogs
```
Note: Initial selection only requires what is needed for the sytem to boot; all other software can be installed or replaced post-installation. Fir a VM or container, microcode and firmware can be omitted entirely. In a container, the kernel can be left out as well.

## Configuring the system

### Fstab

To get the needed file systems mounted on startup, an fstab file with persistent block device naming needs to be generated using genfstab(8). Then check the resulting file and edit in case of errors.

### Chroot

To directly interact with the new system's environment, tools, and configurations as if booted into it, change root into the new system

```shell
genfstab -U /mnt >> /mnt/etc/fstab
cat /mnt/etc/fstab
arch-chroot -S  /mnt
```

### Time

For setting the time zone:

``` shell
ln -sf /usr/share/zoneinfo/Region/City /etc/localtime
hwclock --systohc
```
For my time zone /America/Chicago (/Region/City).

then run hwclock(8) to generate /etc/adjtime (listed above).

To prevent clock drift and ensure accurate time, time sync using NTP (Network Time Protocol) needs to be set up.

### Localization

Edit /etc/locale.gen, uncommenting the locale you want (such as en_US.UTF-8 UTF-8)

``` shell
nano /etc/locale.gen
```

then save and run:

``` shell
locale-gen
echo "LANG=en_US.UTF-8" > /etc/locale.conf
```
which generates the locales and sets the LANG variable

### Hostname

create the hostname file /etc/hostname, write the name, then save and exit the file.

### Root Password

Set root password with

```shell
passwd
```

It will need to be entered twice.

### Network Manager

enable network manager with

```shell
systemctl enable  NetworkManager
```

### Bootloader

I'll be installing the GRUB bootloader, installed to the whole disk (not just vda1)

```shell
pacman -S grub
grub-install --target=i386-pc /dev/vda
grub-mkconfig -o /boot/grub/grub.cfg
```

then exit chroot and unmount before reboot with

```shell
exit
umount -R /mnt
reboot
```

### SSH

After rebooting, I sign in with user:root/password:(the passwd set above). SSH isn't up yet so:

```shell
pacman -S openssh
systemctl enable --now sshd
```
also

```shell
systemctl status NetworkManager
```
to verify network status.

#### Ping Test

From the host

```shell
ping -c 3 192.168.122.41
```

returns 3 packets sent, 3 received, 0 loss.

### Tailscale

I installed tailscale for the VM with
```shell
curl -fsSL https://tailscale.com/install.sh | sh
```

### Creating a user account

```shell
useradd -m -G wheel -s /bin/bash <username>
passwd <user>
pacman -S sudo
EDITOR=nano visudo
```
This allows you to create a new user, set the password, enable super user privilege on the new user editing the file and removing the # from %wheel ALL=(ALL:ALL) ALL. 

With the new user created, the network functioning, ssh + tailscale enabled the VM is able to be reached remotely.

# 1.2

## Proving Sudo and Locking Root

Using

```shell
sudo -l
```
while signed into the user created earlier should show that sudo access is enabled.

With full sudo access confirmed, root is safe to lock using

```shell
sudo passwd --lock root
```

then verify it with

```shell
sudo passwd --status root
```
it should show something similar to "root L...".

## SSH Hardening
Related: [[Sec+Notes]]
> [!warning]
> "Kerberos" here is the lab host (the Surface Pro running Debian), not the Kerberos authentication protocol used by Active Directory.


The key setup from Nov 26 was backwards: I had generated the key pair on arch1
itself (`id_ed25519_arch1`), and there was no `~/.ssh/authorized_keys` on the
server at all, so no key login could work. The fix was to generate a fresh key
on Kerberos instead, add its public key to arch1, and delete the server-side
private key.

On Kerberos:

```shell
ssh-keygen -t ed25519 -C "tometri@kerberos" -f ~/.ssh/arch1_ed25519
cat ~/.ssh/arch1_ed25519.pub
```

On arch1, via the virsh console:

```shell
cat >> ~/.ssh/authorized_keys
# paste the public key line, then Ctrl+D
chmod 600 ~/.ssh/authorized_keys
chmod 700 ~/.ssh
```

Then from Kerberos, in a second session:

```shell
ssh -i ~/.ssh/arch1_ed25519 tometri@192.168.122.41
```

Success is a login with no password prompt. Once that worked I deleted the
backwards server-side key:

```shell
rm ~/.ssh/id_ed25519_arch1 ~/.ssh/id_ed25519_arch1.pub
```

So the only arch1 key lives on Kerberos. HP-Pav and the A16 reach arch1 through
a Kerberos hop, and `scp` to arch1 needs the key named explicitly or it fails
with `Permission denied (publickey)`:

```shell
scp -i ~/.ssh/arch1_ed25519 ~/starship.toml tometri@192.168.122.41:~/.config/starship.toml
```

For hardening I used a drop-in instead of editing the main config, since the
main file's `Include` is at the top and drop-ins are read first.
`/etc/ssh/sshd_config.d/10-hardening.conf`:

```
PermitRootLogin no
AllowUsers tometri
PubkeyAuthentication yes
MaxAuthTries 3
PasswordAuthentication no
KbdInteractiveAuthentication no
```

I verified it with `sudo sshd -T`, which showed all of it applied. Password SSH
is off by design, and root is locked.

## Firewall (nftables)

I used nftables over UFW, following the Arch Wiki path. Two things matter here.
> [!warning]
> Never run `flush ruleset` on a Tailscale host — it wipes Tailscale's live tables. Use `destroy table inet filter` instead.

First, Tailscale owns the live `ip`/`ip6` filter, nat and mangle tables, so I
never use `flush ruleset` — it would wipe Tailscale. The hand-written
`/etc/nftables.conf` is the source of truth, with `destroy table inet filter`
as its second line. Second, UDP 41641 has to be allowed in the inet input chain
or Tailscale's direct WireGuard connections break.

The final live ruleset is `table inet filter`: input policy drop with
`ct state { established, related } accept`, `iif "lo" accept`,
`iifname "tailscale0" tcp dport 22 accept`,
`iifname "tailscale0" meta l4proto { icmp, ipv6-icmp } accept`,
`ip saddr 192.168.122.0/24 tcp dport 22 accept`, and `udp dport 41641 accept`;
forward policy drop; output policy accept. Tailscale's tables stay intact.

Getting there took a while: every `nft -f` on a file failed with
"No such file or directory; did you mean table 'filter' in family ip?" and the
cause was the `ct state` rule needing the `nft_ct` kernel module, which wasn't
loaded. `sudo modprobe nft_ct` fixed it, and
`/etc/modules-load.d/nft_ct.conf` (containing `nft_ct`) makes it load at boot.
`sudo systemctl enable --now nftables` persists the rules; the service shows
`Active: inactive (dead)`, which is normal for this oneshot service — it loads
the rules and exits.

## Exposure audit

```shell
ss -tlnp
sudo journalctl -u sshd --since today | grep -i fail
```

Only sshd and Tailscale were listening, and there were no auth failures.
`sudo pacman -Syu` upgraded only `shadow-4.20.4.arch1-1`, clean, no reboot
needed. I took a snapshot, `post-security-1.2`, verified in
`virsh snapshot-list arch`. That closed 1.2 on Nov 29, 2026.

## XFCE + LightDM

With security done I moved to the desktop. Pre-install check: 25G disk with
21G free, 3.8Gi RAM with 3.4Gi free, no swap — plenty for XFCE (~500MB idle),
browsing is the tightest use.

```shell
sudo pacman -S xfce4 xfce4-goodies lightdm lightdm-gtk-greeter network-manager-applet pavucontrol
sudo systemctl enable lightdm.service
```

283 packages, all hooks clean. Then a reboot and the LightDM greeter.

For the graphical console from HP-Pav, Windows virt-viewer does not support
`qemu+ssh` at all — the Windows libvirt build has no ssh transport, so that
route can never work. What works is a direct SPICE tunnel. From Kerberos:

```shell
virsh domdisplay arch
```

which gives `spice://127.0.0.1:5900`. Then on HP-Pav, in one terminal (left
running):

```shell
ssh -L 5900:127.0.0.1:5900 tometri@kerberos -N
```

and in a second:

```shell
& 'C:\Program Files\VirtViewer v11.0-256\bin\remote-viewer.exe' spice://127.0.0.1:5900
```

VirtViewer 11.0-256 installs to the versioned folder
`C:\Program Files\VirtViewer v11.0-256`, which is why the unversioned path
guesses failed. The GUI verified working Nov 29, 2026, and I took a snapshot
after the first clean GUI login.

## zsh + Starship

Bash stays the scripting shell for Linux+. zsh is the interactive daily shell.

```shell
sudo pacman -S zsh zsh-autosuggestions zsh-syntax-highlighting starship
chsh -s /bin/zsh
```

The first fresh terminal ran the zsh-newuser-install wizard; I pressed `0` to
create a bare `~/.zshrc` and stop it running again. I copied my synthwave
`starship.toml` from HP-Pav to Kerberos to arch1
(`~/.config/starship.toml`, 4111 bytes), and added to `~/.zshrc`:

```shell
eval "$(starship init zsh)"
source /usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh
source /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
```

The synthwave prompt loads on a fresh login, same as srv1/rocky1.

One gotcha: after `chsh`, XFCE Terminal still opened bash, because the desktop
session had started before the `chsh` and kept `SHELL=/bin/bash` in its
environment. The virsh console showed zsh all along, since a login reads
`/etc/passwd` fresh. A full logout/login at LightDM fixed it.

## XFCE Terminal

I copied Departure Mono Nerd Font from HP-Pav
(`DepartureMonoNerdFont-Regular.otf` and
`DepartureMonoNerdFontMono-Regular.otf`) to `~/.local/share/fonts/` and ran
`fc-cache -f`. The config is `~/.config/xfce4/terminal/terminalrc`:

```
FontName=DepartureMono Nerd Font Mono 11
ColorForeground=#F5F5F5
ColorBackground=#0D0221
ColorPalette=#0D0221;#FF2A6D;#05FFA1;#FFFB96;#B967FF;#FF2FB0;#01CDFE;#F5F5F5;#4E4466;#FF71CE;#05FFA1;#FFFB96;#B967FF;#FF2FB0;#01CDFE;#FFFFFF
```

The colors come straight from my starship.toml synthwave palette
(bg `#0D0221`, fg `#F5F5F5`, magenta `#FF2FB0`, pink `#FF71CE`,
cyan `#01CDFE`, purple `#B967FF`, yellow `#FFFB96`, green `#05FFA1`,
red `#FF2A6D`); the bright-black slot is a muted purple I picked to fit.
A running terminal doesn't re-read the file — it takes a fresh window.

## Customization — desktop, login, GRUB, Plymouth

With the terminal done I customized the whole machine in one pass, in this
order: desktop, login, boot. The direction is synthwave blended with modern
80s IBM — IBM Plex typography, phosphor amber and green, beige and black
hardware tones, IBM blue, blocky and pixel motifs, CGA cyan and magenta. It
ended up leaning more green ASCII and phosphor than beige: the wallpapers
keep the neon sun and the grid, no PC on screen, instead a Trueno AE86 with
palm trees and a beach foreground, drawn in ASCII. There are five wallpapers
in the build folder; the three ASCII ones are the ones in use:

- `ascii-ae86-wallpaper.png` (v3, palms and beach, no mountains) → login screen
- `ascii-ae86-mountains-wallpaper.png` (v4) → GRUB/boot background
- `ascii-ae86-hasui-wallpaper.png` (v5, Fuji, pines, pagoda, mist, snow,
  Hasui Kawase blend) → desktop wallpaper

The pure synthwave version (`synthwave-wallpaper.png`) and the beige IBM PC
XT version (`synthwave-ibm-wallpaper.png`) are alternates. The three ASCII
ones live in `~/Pictures/` on arch1.

The themes:

```shell
sudo pacman -S papirus-icon-theme materia-gtk-theme ttf-ibm-plex
```

IBM Plex Mono is the UI and mono face; Departure Mono Nerd Font stays in
the terminal, since Starship needs its glyphs.

Desktop — Materia-dark and Papirus-Dark, Hasui wallpaper:

```shell
xfconf-query -c xsettings -p /Net/ThemeName -s "Materia-dark"
xfconf-query -c xsettings -p /Net/IconThemeName -s "Papirus-Dark"
xfconf-query -c xfwm4 -p /general/theme -s "Materia-dark"
xfconf-query -c xfce4-desktop -p /backdrop/screen0/monitorVirtual-1/workspace0/last-image -s "/home/tometri/Pictures/ascii-ae86-hasui-wallpaper.png"
```

The backdrop property is `monitorVirtual-1` on this VM — check with
`xfconf-query -c xfce4-desktop -l | grep backdrop` if it ever looks wrong.

Login — same theme and icons, v3 wallpaper as the greeter background:

```shell
sudo cp ~/Pictures/ascii-ae86-wallpaper.png /usr/share/backgrounds/
```

`/etc/lightdm/lightdm-gtk-greeter.conf`:

```
[greeter]
theme-name = Materia-dark
icon-theme-name = Papirus-Dark
background = /usr/share/backgrounds/ascii-ae86-wallpaper.png
```

A logout test (`xfce4-session-logout --logout`) confirmed it.

GRUB — v4 mountains wallpaper as the boot background:

```shell
sudo cp ~/Pictures/ascii-ae86-mountains-wallpaper.png /usr/share/backgrounds/
echo 'GRUB_BACKGROUND=/usr/share/backgrounds/ascii-ae86-mountains-wallpaper.png' | sudo tee -a /etc/default/grub
sudo grub-mkconfig -o /boot/grub/grub.cfg
```

The output showed `Found background:` and the reboot test passed. The
os-prober warning is normal — there are no other OSes on this disk.

Plymouth — the boot animation. Install and kernel line first:

```shell
sudo pacman -S plymouth
sudo sed -i '/^GRUB_CMDLINE_LINUX_DEFAULT=/ s/"$/ splash"/' /etc/default/grub
```

One gotcha: this initramfs uses the `systemd` hook, not `udev`, so the
usual `s/udev/udev plymouth/` edit to the HOOKS line matches nothing and
the rebuild runs without the plymouth hook. The fix is to add it after
`systemd`:

```shell
sudo sed -i '/^HOOKS=/ s/systemd/systemd plymouth/' /etc/mkinitcpio.conf
grep ^HOOKS /etc/mkinitcpio.conf
sudo mkinitcpio -P
```

The build output has to list `[plymouth]` — check for it, don't assume the
sed worked.

The stock themes didn't fit, so I looked for a better one. The best source
is adi1090x's plymouth-themes collection on GitHub (80+ themes); the
Elive Retrowave synthwave theme only ships inside the Elive Retrowave ISO,
not as a standalone download. I picked `green_blocks` (pack_2) — green
blocks on a dark background, very phosphor-terminal. [[GitCommands|Git]] wasn't installed
on arch1, so that came first:

```shell
sudo pacman -S git
git clone https://github.com/adi1090x/plymouth-themes.git
cd plymouth-themes
sudo cp -r pack_2/green_blocks /usr/share/plymouth/themes/
sudo plymouth-set-default-theme -R green_blocks
```

The `-R` rebuilds the initramfs with the theme baked in, and no
grub-mkconfig is needed — `splash` is already in the kernel line. The
reboot test passed with no errors; the animation goes by fast because the
VM boots fast.

One gap from the night: I never confirmed a snapshot before the GRUB and
Plymouth changes, so check `virsh snapshot-list arch` before the next
boot-layer change. That closed the customization pass on Nov 29, 2026.

Related: [[WeekOne]]

## Related notes

```query
tag:#linux-plus
```
