---
title: "Ubuntu Studio 22.04.2 LTS Release Notes"
url: "/ubuntu-studio-22-04-lts-release-notes/"
nav_active: "Help"
---

<figure class="aligncenter"></figure>

Ubuntu Studio shares some of the desktop features with Kubuntu. Please see [Kubuntu release notes](https://wiki.ubuntu.com/JammyJellyfish/ReleaseNotes/Kubuntu) for additional information.

## Getting Ubuntu Studio 22.04.2 LTS {#Getting_Ubuntu_Studio_21.04_Beta}

## Download a Disk Image {#Download_a_Disk_Image}

- [Bootable images for standard PCs/laptops](https://cdimage.ubuntu.com/ubuntustudio/releases/22.04.2/release/)

Instructions for burning the image to a USB flash drive can be found on the [Burning ISO Howto](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu). NOTE: This ISO image exceeds 4.0GB and might not write correctly to a DVD. **We recommend USB flash drives be used as installation media.**

## Check SHA256SUM for the downloaded ISO {#Check_SHA256SUM_for_the_downloaded_ISO}

It is recommended to [check your image file](https://ubuntu.com/tutorials/how-to-verify-ubuntu) so your installation goes smoothly. Compare your SHA256 checksum with the correct ones found [alongside the images](https://cdimage.ubuntu.com/ubuntustudio/releases/22.04.1/release/SHA256SUMS).

## Upgrading to Ubuntu Studio 22.04.2 LTS {#Upgrading}

*Note: Ubuntu Studio 22.04 only supported upgrades from 21.10, which has since reached end-of-life and upgrades from 21.10 may have already been shut-off by the time you read this. The following upgrade information is available for 20.04 LTS users for informational purposes only and may or may not work.*

**Due to the change in desktop environment, direct upgrades to Ubuntu Studio 22.04 LTS from versions *prior* to 21.10 are unsupported.**

To upgrade, ensure the package **ubuntu-release-upgrader-qt** is installed, press *Alt+Space* to invoke Krunner, and type the following:

```
do-release-upgrade -m desktop -f DistUpgradeViewKDE
```

Alternatively, you can do this from the Konsole terminal:

```
do-release-upgrade -m desktop
```

## Changes for this release (compared to 21.10 Impish Indri) {#Changes_for_this_release_.28compared_to_20.04_LTS_Focal_Fossa.29}

## Audio {#Audio}

- **[Studio Controls](https://github.com/ovenwerks/studio-controls)** is updated to version 2.3.1.
  - Multiple bug fixes
  - For more information about Studio Controls, see:
    - <https://github.com/ovenwerks/studio-controls>
    - The README
    - The manpages for studio-controls, autojack and studio-system
- RaySession has been upgraded to version 0.12.2
- Carla upgraded to 2.4.2
- jack-mixer upgraded to 17
- lsp-plugins upgraded to 1.1.31

## Graphics {#Graphics}

- Krita upgraded to version 5.0.2
- Darktable upgraded to 3.8.1
- Inkscape upgraded to 1.1.2
- Digikam upgraded to 7.5.0

## Video {#Video}

- OBS Studio upgraded to 27.2.3
- KDEnlive upgraded to 21.12.3

## Current Version of Main Multimedia Packages {#Current_Version_Of_Main_Multimedia_Packages}

- [Blender](https://launchpad.net/ubuntu/+source/blender) v3.0.1
- [KDEnlive](https://launchpad.net/ubuntu/+source/kdenlive) v21.12.3
- [Krita](https://launchpad.net/ubuntu/+source/krita) v5.0.2
- [Gimp](https://launchpad.net/ubuntu/+source/gimp) v2.10.24
- [Ardour](https://launchpad.net/ubuntu/+source/ardour) v6.9
- [Scribus](https://launchpad.net/ubuntu/+source/scribus) v1.5.7
- [Darktable](https://launchpad.net/ubuntu/+source/darktable) v3.6.0
- [Inkscape](https://launchpad.net/ubuntu/+source/inkscape) v1.1.2
- [Carla](https://launchpad.net/ubuntu/+source/carla) v2.4.2
- [Studio Controls](https://launchpad.net/ubuntu/+source/studio-controls) v2.3.1
- [OBS Studio](https://launchpad.net/ubuntu/+source/obs-studio) v27.2.3
- [MyPaint](https://launchpad.net/ubuntu/+source/mypaint) v2.0.1

## Known Problems {#Known_Problems}

- FIXED ~~The software sources button in Plasma Discover [does not currently function properly](https://launchpad.net/bugs/1965439). A workaround is to open Konsole and type `sudo software-properties-qt` to go to the same place. A similar workaround is in effect for the Driver Manager in Software Settings. There is no ETA on a fix.~~
- Carla has a Python 3.10 incompatiblity where it [cannot find plugins in directories located in the user’s home directory](https://launchpad.net/bugs/1969798). This was fixed upstream by the developer of Carla but was too late for inclusion in Ubuntu 22.04 LTS. We are working on getting this in a Stable Release Update.
- FIXED IN 22.04.1 ~~Installs with the Btrfs filesystem with Calamares as used by Ubuntu Studio 22.04 LTS will likely result in an unbootable system due to [this bug](https://launchpad.net/bugs/1966774). This will not affect upgraded systems, impacting only new installs using Btrfs filesystems.~~
- Ubuntu Studio uses the same KDE Plasma desktop environment as the official Kubuntu release, and thus, may be affected by some of the same issues. This is also true of the core packages of the mainline Ubuntu release. You can see their release notes [here](https://wiki.ubuntu.com/JammyJellyfish/ReleaseNotes/Kubuntu) (Kubuntu) and [here](https://discourse.ubuntu.com/t/jammy-jellyfish-release-notes/24668) (Ubuntu).
- FIXED IN 22.04.1 ~~Due to the inclusion of the v4l2loopback module, Ubuntu Studio 22.04 cannot be installed on systems with UEFI Secure Boot enabled as it causes installations to fail. While it has been removed from the Ubuntu Studio seed and metapackages, the build system is still bringing it in from the old metapackages prior to the fix. [This bug is being tracked here.](https://launchpad.net/bugs/1921862)~~
- Due to a [known bug in the Calamares installer](https://launchpad.net/bugs/1984136), the option to “Automatically login upon boot” is not functional. A workaround is to boot into your user, load system settings \> Startup and Shutdown \> Login Screen (SDDM) \> Behavior and select which user you would like to automatically login. We hope to get this fixed in time for 22.04.2.

## Support {#Support}

Ubuntu Studio 22.04 LTS (Jammy Jellyfish) will be supported for 3 years until April 2025. **Direct upgrades to Ubuntu Studio 22.04 from supported versions prior to 21.10 are not supported.**

## Contact Us {#Contact_Us}

Ways to contact the Ubuntu Studio Team are listed [here](https://wiki.ubuntu.com/UbuntuStudio)
