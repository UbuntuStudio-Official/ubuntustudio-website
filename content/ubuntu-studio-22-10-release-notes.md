---
title: "Ubuntu Studio 22.10 Release Notes"
url: "/ubuntu-studio-22-10-release-notes/"
nav_active: "Help"
---

<figure class="aligncenter"></figure>

Ubuntu Studio shares some of the desktop features with Kubuntu. Please see [Kubuntu release notes](https://wiki.ubuntu.com/KineticKudu/ReleaseNotes/Kubuntu) for additional information.

## Getting Ubuntu Studio 22.10 {#Getting_Ubuntu_Studio_21.04_Beta}

## Download a Disk Image {#Download_a_Disk_Image}

- [Bootable images for standard PCs/laptops](http://cdimage.ubuntu.com/ubuntustudio/releases/22.10/release)

Instructions for burning the image to a USB flash drive can be found on the [Burning ISO Howto](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu). NOTE: This ISO image exceeds 4.0GB and might not write correctly to a DVD. **We recommend USB flash drives be used as installation media.**

## Check SHA256SUM for the downloaded ISO {#Check_SHA256SUM_for_the_downloaded_ISO}

It is recommended to [check your image file](https://ubuntu.com/tutorials/how-to-verify-ubuntu) so your installation goes smoothly. Compare your SHA256 checksum with the correct ones found [alongside the images](https://cdimage.ubuntu.com/ubuntustudio/releases/22.10/release/SHA256SUMS).

## Upgrading to Ubuntu Studio 22.10 {#Upgrading}

To upgrade, ensure the package **ubuntu-release-upgrader-qt** is installed, press *Alt+Space* to invoke Krunner, and type the following:

```
do-release-upgrade -m desktop -f DistUpgradeViewKDE
```

Alternatively, you can do this from the Konsole terminal:

```
do-release-upgrade -m desktop
```

## Changes for this release (compared to 22.04 LTS Jammy Jellyfish) {#Changes_for_this_release_.28compared_to_20.04_LTS_Focal_Fossa.29}

## Audio {#Audio}

- **[Studio Controls](https://github.com/ovenwerks/studio-controls)** is updated to version 2.3.7.
  - Multiple bug fixes
  - For more information about Studio Controls, see:
    - <https://github.com/ovenwerks/studio-controls>
    - The README
    - The manpages for studio-controls, autojack and studio-system
- RaySession has been upgraded to version 0.12.2
- Carla upgraded to 2.5.1
- jack-mixer upgraded to 17
- lsp-plugins upgraded to 1.2.3
- Audacity upgraded to 3.2.0 and no longer a snap as was in the beta release.

## Graphics {#Graphics}

- Krita upgraded to version 5.1.1
- Darktable upgraded to 4.0.0
- Digikam upgraded to 8.0.0 Beta

## Video {#Video}

- OBS Studio upgraded to 28.0.1
- Blender upgraded to 3.2.2
- KDEnlive upgraded to 22.08.1
- Freeshow (new) 0.5.6
- OpenLP (new) 2.9.5
- Q Light Controller Plus (new) 4.12.5

## Current Version of Main Multimedia Packages {#Current_Version_Of_Main_Multimedia_Packages}

- [Blender](https://launchpad.net/ubuntu/+source/blender) v3.2.2
- [KDEnlive](https://launchpad.net/ubuntu/+source/kdenlive) v22.08.1
- [Krita](https://launchpad.net/ubuntu/+source/krita) v5.1.1
- [Gimp](https://launchpad.net/ubuntu/+source/gimp) v2.10.32
- [Ardour](https://launchpad.net/ubuntu/+source/ardour) v6.9
- [Scribus](https://launchpad.net/ubuntu/+source/scribus) v1.5.8
- [Darktable](https://launchpad.net/ubuntu/+source/darktable) v4.0.0
- [Inkscape](https://launchpad.net/ubuntu/+source/inkscape) v1.1.2
- [Carla](https://launchpad.net/ubuntu/+source/carla) v2.5.1
- [Studio Controls](https://launchpad.net/ubuntu/+source/studio-controls) v2.3.7
- [OBS Studio](https://launchpad.net/ubuntu/+source/obs-studio) v28.0.1
- [MyPaint](https://launchpad.net/ubuntu/+source/mypaint) v2.0.1
- [Audacity](https://launchpad.net/ubuntu/+source/audacity) v3.2.0

## Known Problems {#Known_Problems}

- FIXED. ~~Presently, it takes about a minute after initial boot of the live image and a minute after first login for snaps to load into the environment. This is due to [a bug involving snap pre-seeding on the images](https://launchpad.net/bugs/1991011). This should be fixed before final release.~~
- DigiKam is currently a <s>pre-</s>beta development snapshot as prior versions were incompatible with ffmpeg 5 included in the repository. As such, it may include unknown bugs. ~~We hope to update it to a beta release or final release via a Stable Release Update, but this may take some time.~~ This is now updated to DigiKam 8.0 Beta
- Ubuntu Studio uses the same KDE Plasma desktop environment as the official Kubuntu release, and thus, may be affected by some of the same issues. This is also true of the core packages of the mainline Ubuntu release. You can see their release notes [here](https://wiki.ubuntu.com/KineticKudu/ReleaseNotes/Kubuntu) (Kubuntu) and [here](https://discourse.ubuntu.com/t/kinetic-kudu-release-notes/27976) (Ubuntu).
- Due to a [known bug in the Calamares installer](https://launchpad.net/bugs/1984136), the option to “Automatically login upon boot” is not functional. A workaround is to boot into your user, load system settings \> Startup and Shutdown \> Login Screen (SDDM) \> Behavior and select which user you would like to automatically login.

## Support {#Support}

Ubuntu Studio 22.10 (Kinetic Kudu) is supported for 9 Months until July 2023.

## Contact Us {#Contact_Us}

Ways to contact the Ubuntu Studio Team are listed [here](https://wiki.ubuntu.com/UbuntuStudio)
