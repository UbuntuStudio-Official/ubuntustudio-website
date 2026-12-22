---
title: "Ubuntu Studio 23.10 Release Notes"
url: "/ubuntu-studio-23-10-release-notes/"
nav_active: "Help"
---

<figure class="aligncenter"><img alt="" decoding="async" fetchpriority="high" height="223" src="../assets/archive/finalbanner-74c896587c.png" width="600"/></figure>

Ubuntu Studio shares some of the same desktop features as Kubuntu. Please see [Kubuntu release notes](https://wiki.ubuntu.com/ManticMinotaur/ReleaseNotes/Kubuntu) for additional information.

## Getting Ubuntu Studio 23.10

## Download a Disk Image

- [Bootable images for standard PCs/laptops](https://cdimage.ubuntu.com/ubuntustudio/releases/23.10/release/)

Instructions for burning the image to a USB flash drive can be found on the [Burning ISO Howto](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu). NOTE: This ISO image exceeds 4.0GB and might not write correctly to a DVD. **We recommend USB flash drives be used as installation media.**

## Check SHA256SUM for the downloaded ISO

It is recommended to [check your image file](https://ubuntu.com/tutorials/how-to-verify-ubuntu) so your installation goes smoothly. Compare your SHA256 checksum with the correct ones found [alongside the images](https://cdimage.ubuntu.com/ubuntustudio/releases/23.10/release/SHA256SUMS).

## Upgrading to Ubuntu Studio 23.10 {#upgrading}

<p>When Ubuntu Studio 23.10 is finally released, you should receive a notification if you are running Ubuntu Studio 23.04 (or 22.04 LTS and receiving regular release notifications) that an upgrade is available. If you do not receive a notification about two weeks after release, make sure you have <kbd><strong>plasma-distro-release-notifier</strong></kbd> installed.</p>

To upgrade automatically, click on the notification icon in your system tray.

To manually upgrade, ensure the package press *Alt+Space* to invoke Krunner, and type the following:

```
do-release-upgrade -m desktop -f DistUpgradeViewKDE
```

Alternatively, you can do this from the Konsole terminal:

```
do-release-upgrade -m desktop
```

## Changes for this release   (compared to 23.04 Lunar Lobster)

This release includes further improvements to [**Ubuntu Studio Installer**](/ubuntu-studio-installer/) which now also includes the [Ubuntu Studio Audio Configuration](/audio-configuration/) utility to improve configuration of the audio subsystem. Version 1.9

**Ubuntu Studio Installer** no longer has the option to enable the backports PPA. Backports PPA has been deprecated for regular releases, LTS releases will rely on the Ubuntu Backports Repository beginning with 24.04 LTS.

## Audio

- **PipeWire** is the default sound server and is better for professional audio compared to 23.04\*. version 0.3.79
- **Carla** upgraded to 2.5.7
- **lsp-plugins** upgraded to 1.2.11
- **Audacity** upgraded to 3.3.3
- **Ardour** upgraded to 7.5.0
- **Patchance** upgraded 1.1.0

## Graphics

- **digiKam** upgraded to 8.1.0
- **Darktable** upgraded to 4.4.2

## Video

- **OBS Studio** upgraded to 29.1.3
- **Blender** upgraded to 3.6.2
- **KDEnlive** upgraded to 23.08.1
- **Freeshow** upgraded to 0.9.7
- **Q Light Controller Plus** upgraded to 4.12.7

## Default Desktop Environment

- **KDE Plasma Desktop** upgraded to 5.27.8
- **KDE Frameworks** upgraded to 5.110.0
- **Qt** upgraded to 5.15.10
- **KDE Gear** upgraded to 23.08.1

## Current Version of Main Multimedia Packages

- [Blender](https://launchpad.net/ubuntu/+source/blender) v3.6.2
- [KDEnlive](https://launchpad.net/ubuntu/+source/kdenlive) v23.08.1
- [Krita](https://launchpad.net/ubuntu/+source/krita) v5.1.5
- [Gimp](https://launchpad.net/ubuntu/+source/gimp) v2.10.34
- [Ardour](https://launchpad.net/ubuntu/+source/ardour) v7.5.0
- [Scribus](https://launchpad.net/ubuntu/+source/scribus) v1.5.8
- [Darktable](https://launchpad.net/ubuntu/+source/darktable) v4.4.2
- [Inkscape](https://launchpad.net/ubuntu/+source/inkscape) v1.2.2
- [Carla](https://launchpad.net/ubuntu/+source/carla) v2.5.7
- [OBS Studio](https://launchpad.net/ubuntu/+source/obs-studio) v29.1.3
- [MyPaint](https://launchpad.net/ubuntu/+source/mypaint) v2.0.1
- [Audacity](https://launchpad.net/ubuntu/+source/audacity) v3.3.3

## Known Problems

- Ubuntu Studio’s classic PulseAudio-JACK configuration cannot be used on Ubuntu Desktop (GNOME) as the Ubuntu Desktop team has decided not to allow PulseAudio to be installed. (LP: \#[2033440](https://launchpad.net/bugs/2033440))
- Ubuntu Studio uses the same KDE Plasma desktop environment as the official Kubuntu release, and thus, may be affected by some of the same issues. This is also true of the core packages of Ubuntu. You can see their release notes [here](https://wiki.ubuntu.com/ManticMinotaur/ReleaseNotes/Kubuntu) (Kubuntu) and [here](https://discourse.ubuntu.com/t/mantic-minotaur-release-notes/35534) (Ubuntu).
- \*While PipeWire is better now than our previous release, some users may prefer a pure JACK setup than using PipeWire for professional audio needs. For that reason, an on-the-fly way of switching to JACK and disabling PipeWire’s JACK implementation is available via [Ubuntu Studio Audio Configuration](/audio-configuration/). Additionally, the classic setup with the JACK-PulseAudio bridge configuration via Studio Controls is still available in the repositories and can also be set-up via Ubuntu Studio Audio Configuration.

## Support

Ubuntu Studio 23.10 (Mantic Minotaur) will be supported for 9 Months until July 2024.

## Contact Us

Ways to contact the Ubuntu Studio Team are listed [here](https://wiki.ubuntu.com/UbuntuStudio)
