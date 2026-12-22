---
title: "Ubuntu Studio 25.10 Beta Released"
date: 2025-09-18
slug: "ubuntu-studio-25-10-beta-released"
summary: "The Ubuntu Studio team is pleased to announce the beta release of Ubuntu Studio 25.10, codenamed “Questing Quokka”. While this beta is reasonably free of any showstopper installer..."
draft: false
---

<figure class="aligncenter"><img alt="Ubuntu Studio 25.10 Beta announcement with the tagline 'Questing Quakka' and a stylized illustration of a quokka." decoding="async" fetchpriority="high" height="297" sizes="(max-width: 800px) 100vw, 800px" src="../../../assets/archive/betabanner-97a7f5ce48.png" srcset="../../../assets/archive/betabanner-97a7f5ce48.png 800w, ../../../assets/archive/betabanner-768x285-f172a8fb32.png 768w" width="800"/></figure>

The Ubuntu Studio team is pleased to announce the beta release of Ubuntu Studio 25.10, codenamed “Questing Quokka”.

While this beta is reasonably free of any showstopper installer bugs, you will find some bugs within. This image is, however, mostly representative of what you will find when Ubuntu Studio 25.10 is released on October 9, 2025.

We encourage everyone to try this image and report bugs to improve our final release. Pay specific attention to apps that might need to be forced to run inside Xwayland so we can patch their launchers.

## Special Notes

The Ubuntu Studio 25.10 beta image (ISO) exceeds 4 GB and cannot be downloaded to some file systems such as FAT32 and may not be readable when burned to a DVD. For this reason, we recommend downloading to a compatible file system. When creating a boot medium, we recommend [creating a bootable USB stick](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu#1-overview) with the ISO image or burning to a Dual-Layer DVD.

Images can be obtained from this link: <https://cdimage.ubuntu.com/ubuntustudio/releases/25.10/beta/>

Full updated information, including **Upgrade Instructions,** are available in the **[Release Notes](https://discourse.ubuntu.com/t/ubuntu-studio-25-10-release-notes/)**[.](https://wiki.ubuntu.com/GroovyGorilla/Beta/UbuntuStudio)

## New Features This Release

This release is more evolutionary rather than revolutionary. While we work hard to bring new features, this one was not one where we had anything major to report. Here are a few highlights:

- **Plasma 6.4** is now the default desktop environment, an upgrade from Plasma 6.1.
- **PipeWire** continues to improve with every release.. Version 1.4.7
- We now include an optional “macOS-like” layout for our users migrating from macOS, which features a dock at the bottom and a global menu. Do note that the global menu doesn’t work with all applications.
- More fine-tuning of options available in **Ubuntu Studio Audio Configuraiton**
- Many options in **Ubuntu Studio Audio Configuration** are now at the user level as opposed to the system level.
- **JackTrip** has been added for those needing a GUI way to network audio between computers or collaborate remotely. version 2.7.1

## Major Package Upgrades

- **Qtractor** version 1.5.8
- **Audacity** version 3.7.5
- **digiKam** version 8.7.0
- **Kdenlive** version 25.08.1
- **Krita** version 5.2.11
- **GIMP** version 3.0.4

There are many other improvements, too numerous to list here. We encourage you to look around the freely-downloadable ISO image.

## Known Issues

- You will be prompted, upon first login of any new user, to reboot to apply proper audio configurations for audio production. This is intentional and is a workaround for the installer’s inability to [configure the first user as part of the “audio” group or for new users to be added to the audio group automatically.](https://launchpad.net/bugs/2063899)  
- Official Ubuntu Studio release notes can be found at <https://discourse.ubuntu.com/t/ubuntu-studio-25-10-release-notes/>

Further known issues, mostly pertaining to the desktop environment, can be found at <https://wiki.ubuntu.com/QuestingQuokka/ReleaseNotes/Kubuntu>

Additionally, the main Ubuntu release notes contain more generic issues: <https://discourse.ubuntu.com/t/questing-quokka-release-notes/>

## How You Can Help

Please test using the test cases on <https://iso.qa.ubuntu.com>. All you need is a [Launchpad](https://launchpad.net) account to get started.

**Additionally, we need financial contributions. Our project lead, Erich Eickmeyer, is working long hours on this project and trying to generate a part-time income. [Go here](/contribute/) to see how you can contribute financially (options are also here in the sidebar).**

## Frequently Asked Questions

**Q:** Does Ubuntu Studio contain snaps?  
**A:** Yes. Mozilla’s distribution agreement with Canonical changed, and Ubuntu was forced to no longer distribute Firefox in a native .deb package. We have found that, after numerous improvements, Firefox now performs just as well as the native .deb package did.

Thunderbird is also a snap in order for the maintainers to get security patches delivered faster. This is done by the Thunderbird team in cooperation with Canonical.

Additionally, Freeshow is an Electron-based application. Electron-based applications cannot be packaged in the Ubuntu repositories in that they cannot be packaged in a traditional Debian source package. While such apps do have a build system to create a .deb binary package, it circumvents the source package build system in Launchpad, which is required when packaging for Ubuntu. However, Electron apps also have a facility for creating snaps, which can be uploaded and included. Therefore, for Freeshow to be included in Ubuntu Studio, it had to be packaged as a snap.  
  
Also, to keep theming consistent, all included themes are snapped in addition to the included .deb versions so that snaps stay consistent with out themes.

We are working with Canonical to make sure that the quality of snaps goes up with each release, so we please ask that you give snaps a chance instead of writing them off completely.

**Q:** If I install this Beta release, will I have to reinstall when the final release comes out?  
**A:** No. If you keep it updated, your installation will automatically become the final release.

**Q**: Will you make an ISO with {my favorite desktop environment}?  
**A:** To do so would require creating an entirely new flavor of Ubuntu, which would require going through the Official Ubuntu Flavor application process. Since we’re completely volunteer-run, we don’t have the time or resources to do this. Instead, we recommend you download the [official flavor for the desktop environment of your choice](https://ubuntu.com/download/flavours) and use [Ubuntu Studio Installer](/ubuntu-studio-installer/) to get Ubuntu Studio – which does \*not\* convert that flavor to Ubuntu Studio but adds its benefits.

**Q:** What if I don’t want all these packages installed on my machine?  
**A:** We now include a minimal install option. Install using the minimal install option, then use **Ubuntu Studio Installer** to install what you need for your very own content creation studio.
