---
title: "Ubuntu Studio 24.10 Beta Released"
date: 2024-09-21
slug: "ubuntu-studio-24-10-beta-released"
summary: "The Ubuntu Studio team is pleased to announce the beta release of Ubuntu Studio 24.10, codenamed “Oracular Oriole”. While this beta is reasonably free of any showstopper installer..."
draft: false
---

{{< note >}}
This is an old post. We no longer collect donations.
{{< /note >}}

{{< image src="betabanner-5b0bed5f0a.png" alt="" width=600 align="center" >}}

The Ubuntu Studio team is pleased to announce the beta release of Ubuntu Studio 24.10, codenamed “Oracular Oriole”.

While this beta is reasonably free of any showstopper installer bugs, you will find some bugs within. This image is, however, mostly representative of what you will find when Ubuntu Studio 24.10 is released on October 10, 2024.

## Special Notes

The Ubuntu Studio 24.10 image (ISO) exceeds 4 GB and cannot be downloaded to some file systems such as FAT32 and may not be readable when burned to a DVD. For this reason, we recommend downloading to a compatible file system. When creating a boot medium, we recommend [creating a bootable USB stick](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu#1-overview) with the ISO image or burning to a Dual-Layer DVD.

Images can be obtained from this link: <https://cdimage.ubuntu.com/ubuntustudio/releases/24.10/beta/>

Full updated information, including **Upgrade Instructions,** are available in the **[Release Notes](/ubuntu-studio-24-10-release-notes/)**[.](https://wiki.ubuntu.com/GroovyGorilla/Beta/UbuntuStudio)

## New Features This Release

- **Plasma 6.1** is now the default desktop environment, an upgrade from Plasma 5.27. This may have some unknown bugs that we’re ironing out as we go along, along with theming.
- **Ubuntu’s Generic Kernel** is now capable of the same low latency processing as Ubuntu’s lowlatency kernel when certain boot parameters are used. Additionally, the lowlatency kernel is eventually going to be deprecated. With this in mind, we have switched to the generic kernel with the low latency boot parameters enabled by default. These boot parameters can be tweaked in **Ubuntu Studio Audio Configuation**.
- **Minimal Install Option** for new installations. This allows users to install Ubuntu Studio and customize what they need later with **[Ubuntu Studio Installer](/help/ubuntu-studio-installer/)**.
- **Orchis** is now our default theme, which replaces Materia, our default theme since 19.04. Materia has stopped development, so we decided to
- **PipeWire** continues to improve with every release and now includes FFADO support. Version 1.2.3
- **Ubuntu Studio Installer**‘s included **[Ubuntu Studio Audio Configuration](/help/audio-configuration/)** utility for fine-tuning the PipeWire setup now includes the ability to create or remove a dummy audio input device. Version 1.30
- The legacy **PulseAudio/JACK** has been deprecated and discontinued, is no longer supported, and is no longer an option to use. Going forward, PipeWire or JACK are the only options. PipeWire’s JACK integration can be disabled from Ubuntu Studio Audio Configuration to use JACK by itself with QJackCtl, or via other means.

## Major Package Upgrades

- **Ardour** version 8.6.0
- **Qtractor** version 1.1
- **OBS Studio** version 30.2.3
- **Audacity** version 3.6.1
- **digiKam** version 8.4.0
- **Kdenlive** version 24.08.1
- **Krita** version 5.2.3

There are many other improvements, too numerous to list here. We encourage you to look around the freely-downloadable ISO image.

## Known Issues

- Due to the transition to Plasma 6 and Qt6, there may be some theming inconsistencies, especially for those upgrading. To work around these issues, reapply the default theme using System Settings and select “Orchis-dark” from Kvantum Manager.
- Some graphics cards might find the transparency in the Orchis theme difficult to work with. For that reason, you can switch to “Orchis-dark-solid” in the Kvantum Manager. Feedback is welcome, and if the transparency becomes too burdensome, we can switch to the solid theme by default.
- The new minimal install mode will not load the desktop properly with the extra icons (gimp, krita, patchance, etc.) in the top bar, so those had to be removed by default. If you find them useful, you can add them by right-clicking in the menu and clicking “Pin to Task Manager”. We apologize for the inconvenience.

Official Ubuntu Studio release notes can be found at [https://ubuntustudio.org/ubuntu-studio-24-10-release-notes/](/ubuntu-studio-24-10-release-notes/)

Further known issues, mostly pertaining to the desktop environment, can be found at <https://wiki.ubuntu.com/OracularOriole/ReleaseNotes/Kubuntu>

Additionally, the main Ubuntu release notes contain more generic issues: <https://discourse.ubuntu.com/t/oracular-oriole-release-notes/44878>

## How You Can Help

Please test using the test cases on <https://iso.qa.ubuntu.com>. All you need is a [Launchpad](https://launchpad.net) account to get started.

Additionally, we need financial contributions. Our project lead, Erich Eickmeyer, is working long hours on this project and trying to generate a part-time income. [Go here](/get-involved/) to see how you can contribute financially (options are also in the sidebar).

## Frequently Asked Questions

**Q:** Does Ubuntu Studio contain snaps?  
**A:** Yes. Mozilla’s distribution agreement with Canonical changed, and Ubuntu was forced to no longer distribute Firefox in a native .deb package. We have found that, after numerous improvements, Firefox now performs just as well as the native .deb package did.

Thunderbird is also a snap this cycle in order for the maintainers to get security patches delivered faster.

Additionally, Freeshow is an Electron-based application. Electron-based applications cannot be packaged in the Ubuntu repositories in that they cannot be packaged in a traditional Debian source package. While such apps do have a build system to create a .deb binary package, it circumvents the source package build system in Launchpad, which is required when packaging for Ubuntu. However, Electron apps also have a facility for creating snaps, which can be uploaded and included. Therefore, for Freeshow to be included in Ubuntu Studio, it had to be packaged as a snap.  
  
Also, to keep theming consistent, all included themes are snapped in addition to the included .deb versions so that snaps stay consistent with out themes.

We are working with Canonical to make sure that the quality of snaps goes up with each release, so we please ask that you give snaps a chance instead of writing them off completely.

**Q:** If I install this Beta release, will I have to reinstall when the final release comes out?  
**A:** No. If you keep it updated, your installation will automatically become the final release. However, if Audacity returns to the Ubuntu repositories before final release, then you might end-up with a double-installation of Audacity. Removal instructions of one or the other will be made available in a future post.

**Q**: Will you make an ISO with {my favorite desktop environment}?  
**A:** To do so would require creating an entirely new flavor of Ubuntu, which would require going through the Official Ubuntu Flavor application process. Since we’re completely volunteer-run, we don’t have the time or resources to do this. Instead, we recommend you download the [official flavor for the desktop environment of your choice](https://ubuntu.com/download/flavours) and use [Ubuntu Studio Installer](/help/ubuntu-studio-installer/) to get Ubuntu Studio – which does \*not\* convert that flavor to Ubuntu Studio but adds its benefits.

**Q:** What if I don’t want all these packages installed on my machine?  
**A:** We now include a minimal install option. Install using the minimal install option, then use **Ubuntu Studio Installer** to install what you need for your very own content creation studio.
