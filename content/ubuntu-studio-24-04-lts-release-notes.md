---
title: "Ubuntu Studio 24.04 LTS Release Notes"
url: "/ubuntu-studio-24-04-lts-release-notes/"
nav_active: "Help"
---

<figure class="aligncenter"><img alt="" decoding="async" fetchpriority="high" height="297" sizes="(max-width: 800px) 100vw, 800px" src="../assets/archive/finalbanner-37cd954bb1.png" srcset="../assets/archive/finalbanner-37cd954bb1.png 800w, ../assets/archive/finalbanner-768x285-e81d86afe5.png 768w" width="800"/></figure>

Ubuntu Studio shares some of the same desktop features as Kubuntu. Please see [Kubuntu release notes](https://wiki.ubuntu.com/NobleNumbat/ReleaseNotes/Kubuntu) for additional information.

## Getting Ubuntu Studio 24.04 LTS

## Download a Disk Image

[Bootable images for standard PCs/laptops](https://cdimage.ubuntu.com/ubuntustudio/releases/24.04/beta/)

Instructions for burning the image to a USB flash drive can be found on the [Burning ISO Howto](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu). NOTE: This ISO image exceeds 4.0GB and might not write correctly to a DVD. **We recommend USB flash drives be used as installation media 8GB or greater.**

## Check SHA256SUM for the downloaded ISO

It is recommended to [check your image file](https://ubuntu.com/tutorials/how-to-verify-ubuntu) so your installation goes smoothly. Compare your SHA256 checksum with the correct ones found [alongside the images](https://cdimage.ubuntu.com/ubuntustudio/releases/23.10/release/SHA256SUMS).

## Upgrading to Ubuntu Studio 24.04 LTS {#upgrading}

<p>You should receive a notification if you are running Ubuntu Studio 22.04 that an upgrade is available. If you do not receive a notification about a month after the release of Ubuntu Studio 24.04.1, make sure you have <kbd><strong>plasma-distro-release-notifier</strong></kbd> installed.</p>

To upgrade automatically, click on the notification icon in your system tray.

To manually upgrade, ensure the package press *Alt+Space* to invoke Krunner, and type the following:

```
do-release-upgrade -m desktop -f DistUpgradeViewKDE
```

Alternatively, you can do this from the Konsole terminal:

```
do-release-upgrade -m desktop
```

This upgrade **may remove some packages** that are part of the default Ubuntu Studio installation, namely from the Graphics, Video, and Photography metapackages, due to the time_t64 transition. To bring those back, simply run the following in a terminal:

```
sudo apt -y remove ubuntustudio-graphics ubuntustudio-video ubuntustudio-photography && sudo apt -y install ubuntustudio-graphics ubuntustudio-video ubuntustudio-photography && sudo apt upgrade
```

## Changes for this release   (compared to 23.10 Mantic Minotaur)

This release includes further improvements to [**Ubuntu Studio Installer**](/ubuntu-studio-installer/) which now also includes the [Ubuntu Studio Audio Configuration](/audio-configuration/) utility to improve configuration of the audio subsystem. Version 1.18

**Ubuntu Studio Installer** no longer has the option to enable the backports PPA. The Backports PPA has been deprecated and LTS releases now rely on the Ubuntu Backports Repository.

## Audio

- **PipeWire** is the default sound server\*. version 1.0.5
- **Carla** upgraded to 2.5.8
- **lsp-plugins** upgraded to 1.2.14
- **Audacity** upgraded to 3.4.2
- **Ardour** upgraded to 8.4.0

## Graphics

- **digiKam** upgraded to 8.2.0
- **Darktable** upgraded to 4.6.1
- **gimp** upgraded to 2.10.36
- **krita** upgraded to 5.2.2

## Video

- **OBS Studio** upgraded to 30.0.2
- **Blender** upgraded to 4.0.2
- **Kdenlive** upgraded to 23.08.5
- **Freeshow** upgraded to 1.1.5

## Default Desktop Environment

- **KDE Plasma Desktop** upgraded to 5.27.11
- **KDE Frameworks** upgraded to 5.115.0
- **Qt** upgraded to 5.15.12
- **KDE Gear** upgraded to 23.08.5

## Current Version of Main Multimedia Packages

- [Blender](https://launchpad.net/ubuntu/+source/blender) v4.0.2
- [Kdenlive](https://launchpad.net/ubuntu/+source/kdenlive) v23.08.5
- [Krita](https://launchpad.net/ubuntu/+source/krita) v5.2.2
- [Gimp](https://launchpad.net/ubuntu/+source/gimp) v2.10.36
- [Ardour](https://launchpad.net/ubuntu/+source/ardour) v8.4.0
- [Scribus](https://launchpad.net/ubuntu/+source/scribus) v1.6.1
- [Darktable](https://launchpad.net/ubuntu/+source/darktable) v4.6.1
- [Inkscape](https://launchpad.net/ubuntu/+source/inkscape) v1.2.2
- [Carla](https://launchpad.net/ubuntu/+source/carla) v2.5.8
- [OBS Studio](https://launchpad.net/ubuntu/+source/obs-studio) v30.0.2
- [MyPaint](https://launchpad.net/ubuntu/+source/mypaint) v2.0.1
- [Audacity](https://launchpad.net/ubuntu/+source/audacity) v3.4.2

## Known Problems

- ~~Upgrades to Ubuntu Studio 24.04 LTS from Ubuntu Studio 22.04 LTS are currently [NOT WORKING](/2025/01/upgrades-from-22-04-lts-to-24-04-lts-are-not-working/).~~ **FIXED**
- [The installer was supposed to be able to keep the screen from locking,](https://launchpad.net/bugs/2062402) but this will still happen after 15 minutes. Please keep the screen active during installation. As a workaround if you know you will be keeping your machine unattended during installation, press Alt-Space to invoke Krunner (this even works from the Install Ubuntu Studio versus the Try Ubuntu Studio live environment) and type “System Settings”. From there, search for “Screen Locking” and deactivate “Lock automatically after…”.
- An issue exists where Plasma Discover has a race condition when trying to load multiple backends and [will not load properly](https://bugs.launchpad.net/bugs/2063353). This may or may not happen and the issue is not 100% reproducible. If Discover does not launch for you, this is why.
- ~~PipeWire has an issue when bridging to some MIDI controllers that require long SysEx messages, [causing those MIDI controllers to not function correctly](https://launchpad.net/bugs/2067338).~~ **FIXED**
- ~~DisplayCal will not launch as it requires an [older version of Python](https://launchpad.net/bugs/2061329)~~. **FIXED**
- ~~The new installer does not configure the system’s audio configuration properly. We have a [first-login fix in progress](https://launchpad.net/bugs/2063899).~~ ~~**PARTIALLY FIXED**, launch **Ubuntu Studio Audio Configuration** to fix<s> </s>You will be prompted to reboot to apply the fix upon login. Further fixes may be coming soon to eliminate this prompt from being necessary.~~ **FIXED**
- ~~Ubuntu Studio Audio Configuration [will not let the user switch audio configurations](https://launchpad.net/bugs/2064170) between PipeWire and the old JACK/PulseAudio configuration.~~ **FIXED**, but not functioning. Still under investigation.
- Ubuntu Studio uses the same KDE Plasma desktop environment as the official Kubuntu release, and thus, may be affected by some of the same issues. This is also true of the core packages of Ubuntu. You can see their release notes [here](https://wiki.ubuntu.com/NobleNumbat/ReleaseNotes/Kubuntu) (Kubuntu) and [here](https://discourse.ubuntu.com/t/noble-numbat-release-notes/39890) (Ubuntu).

\*PipeWire is now suitable for Professional and Prosumer needs. However, some users may wish to disable the PipeWire-JACK configuration and use JACKd2 via QJackCTL. This can be done via Ubuntu Studio Audio Configuration. *Users can also switch to the classic PulseAudio/JACK configuration, but this is deprecated, discouraged, and unsupported.*

## Support

Ubuntu Studio 24.04 LTS (Noble Numbat) will be supported for 3 Years until April 2027.

## Contact Us

Ways to contact the Ubuntu Studio Team are listed [here](https://wiki.ubuntu.com/UbuntuStudio)
