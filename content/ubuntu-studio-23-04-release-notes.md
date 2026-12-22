---
title: "Ubuntu Studio 23.04 Release Notes"
url: "/ubuntu-studio-23-04-release-notes/"
nav_active: "Help"
---

<figure class="aligncenter"><img alt="" decoding="async" fetchpriority="high" height="264" src="../assets/archive/finalbanner-12aa274a97.png" width="710"/></figure>

Ubuntu Studio shares some of the desktop features with Kubuntu. Please see [Kubuntu release notes](https://wiki.ubuntu.com/LunarLobster/ReleaseNotes/Kubuntu) for additional information.

## Getting Ubuntu Studio 23.04

## Download a Disk Image

- [Bootable images for standard PCs/laptops](http://cdimage.ubuntu.com/ubuntustudio/releases/23.04/release)

Instructions for burning the image to a USB flash drive can be found on the [Burning ISO Howto](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu). NOTE: This ISO image exceeds 4.0GB and might not write correctly to a DVD. **We recommend USB flash drives be used as installation media.**

## Check SHA256SUM for the downloaded ISO

It is recommended to [check your image file](https://ubuntu.com/tutorials/how-to-verify-ubuntu) so your installation goes smoothly. Compare your SHA256 checksum with the correct ones found [alongside the images](https://cdimage.ubuntu.com/ubuntustudio/releases/23.04/release/SHA256SUMS).

## Upgrading to Ubuntu Studio 23.04 {#Upgrading}

<p>When Ubuntu Studio 23.04 is finally released, you should receive a notification if you are running Ubuntu Studio 22.10 (or 22.04 LTS and receiving regular release notifications) that an upgrade is available. If you do not receive a notification after about a week of release, make sure you have <kbd><strong>plasma-distro-release-notifier</strong></kbd> installed.</p>

To manually upgrade, ensure the package press *Alt+Space* to invoke Krunner, and type the following:

```
do-release-upgrade -m desktop -f DistUpgradeViewKDE
```

Alternatively, you can do this from the Konsole terminal:

```
do-release-upgrade -m desktop
```

## Changes for this release (compared to 22.10 Kinetic Kudu)

## Audio

- **PipeWire** is now the default sound server, but is not recommended for professional audio. See [Switching Audio Setup](/switching-audio-setup/) for more information. version 0.3.65
- **[Studio Controls](https://github.com/ovenwerks/studio-controls)** is no longer included by default, but can be installed with `ubuntustudio-pulseaudio-settings`. See Switching Audio Setup for more information.
- **RaySession** has been upgraded to version 0.13.0
- **Carla** upgraded to 2.5.4
- **lsp-plugins** upgraded to 1.2.5
- **Audacity** upgraded to 3.2.4
- **Ardour** upgrade to 7.3.0
- **Patchance** (new) 1.0.0

## Graphics

- **Krita** upgraded to version 5.1.5
- **Darktable** upgraded to 4.2.1
- **digiKam** upgraded to 8.0.0 Beta

## Video

- **OBS Studio** upgraded to 29.0.2
- **Blender** upgraded to 3.4.1
- **KDEnlive** upgraded to 22.12.3
- **Freeshow** upgraded to 0.8.0
- **OpenLP** upgraded to 3.0.2
- **Q Light Controller Plus** upgraded to 4.12.6

## Current Version of Main Multimedia Packages

- [Blender](https://launchpad.net/ubuntu/+source/blender) v3.4.1
- [KDEnlive](https://launchpad.net/ubuntu/+source/kdenlive) v22.12.3
- [Krita](https://launchpad.net/ubuntu/+source/krita) v5.4.1
- [Gimp](https://launchpad.net/ubuntu/+source/gimp) v2.10.34
- [Ardour](https://launchpad.net/ubuntu/+source/ardour) v7.3.0
- [Scribus](https://launchpad.net/ubuntu/+source/scribus) v1.5.8
- [Darktable](https://launchpad.net/ubuntu/+source/darktable) v4.2.1
- [Inkscape](https://launchpad.net/ubuntu/+source/inkscape) v1.2.2
- [Carla](https://launchpad.net/ubuntu/+source/carla) v2.5.4
- [OBS Studio](https://launchpad.net/ubuntu/+source/obs-studio) v29.0.2
- [MyPaint](https://launchpad.net/ubuntu/+source/mypaint) v2.0.1
- [Audacity](https://launchpad.net/ubuntu/+source/audacity) v3.2.4

## Known Problems

- Ubuntu Studio uses the same KDE Plasma desktop environment as the official Kubuntu release, and thus, may be affected by some of the same issues. This is also true of the core packages of the mainline Ubuntu release. You can see their release notes [here](https://wiki.ubuntu.com/LunarLobster/ReleaseNotes/Kubuntu) (Kubuntu) and [here](https://discourse.ubuntu.com/t/lunar-lobster-release-notes/31910) (Ubuntu).
- Due to a [known bug in the Calamares installer](https://launchpad.net/bugs/1984136), the option to “Automatically login upon boot” is not functional. A workaround is to boot into your user, load system settings \> Startup and Shutdown \> Login Screen (SDDM) \> Behavior and select which user you would like to automatically login.
- The Calamares installer has a part where it has black text on the dark background. The cause is unknown. ([LP: \#2013250](https://launchpad.net/bugs/2013250))

## Support

Ubuntu Studio 23.04 (Lunar Lobster) is supported for 9 Months until January 2024.

## Contact Us

Ways to contact the Ubuntu Studio Team are listed [here](https://wiki.ubuntu.com/UbuntuStudio)
