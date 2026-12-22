---
title: "Ubuntu Studio 25.04 Released"
date: 2025-04-17
slug: "ubuntu-studio-25-04-released"
summary: "The Ubuntu Studio team is pleased to announce the release of Ubuntu Studio 25.04 code-named “Plucky Puffin”. This marks Ubuntu Studio’s 36th release. This release is a Regular..."
draft: false
---

<figure class="aligncenter"><img alt="Ubuntu Studio 25.04 logo featuring a stylized puffin with waves in a blue and gray background." decoding="async" fetchpriority="high" height="297" sizes="(max-width: 800px) 100vw, 800px" src="../../../assets/archive/finalbanner-1ccd720b4b.png" srcset="../../../assets/archive/finalbanner-1ccd720b4b.png 800w, ../../../assets/archive/finalbanner-768x285-6066ff8809.png 768w" width="800"/></figure>

The Ubuntu Studio team is pleased to announce the release of Ubuntu Studio 25.04 code-named “Plucky Puffin”. This marks Ubuntu Studio’s 36th release. This release is a Regular release and as such, it is supported for 9 months, until January 2026.

Since it’s just out, you may experience some issues, so you might want to wait a bit before upgrading. Please see the [release notes](https://discourse.ubuntu.com/t/ubuntu-studio-25-04-release-notes/53099) for a more complete list of changes and known issues. Listed here are some of the major highlights.

*This release is dedicated to the memory of [Steve Langasek](https://discourse.ubuntu.com/t/remembering-and-thanking-steve-langasek/52665). Without Steve, Ubuntu Studio would not be where it is today. He provided invaluable guidance, insight, and instruction to our leader, Erich Eickmeyer, who not only learned how to package applications but learned how to do it properly. We owe him an eternal debt of gratitude.*

<figure class="aligncenter"><img alt="Screenshot of a digital audio workstation interface showing audio mixers, a frequency analyzer, and a time graph for sound analysis." decoding="async" height="540" sizes="(max-width: 960px) 100vw, 960px" src="../../../assets/archive/UbuntuStudio25.04small-e8e1324bb5.png" srcset="../../../assets/archive/UbuntuStudio25.04small-e8e1324bb5.png 960w, ../../../assets/archive/UbuntuStudio25.04small-768x432-a8e0830e41.png 768w" width="960"/></figure>

You can download Ubuntu Studio 25.04 from our [download page](/download/).

## Special Notes

The Ubuntu Studio 25.04 disk image (ISO) exceeds 4 GB and cannot be downloaded to some file systems such as FAT32 and may not be readable when burned to a standard DVD. For this reason, we recommend downloading to a compatible file system. When creating a boot medium, we recommend [creating a bootable USB stick](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu#1-overview) with the ISO image or burning to a Dual-Layer DVD.

Minimum installation media requirements: Dual-Layer DVD or 8GB USB drive.

Images can be obtained from this link: <https://cdimage.ubuntu.com/ubuntustudio/releases/25.04/release/>

Full updated information, including **Upgrade Instructions,** are available in the **[Release Notes](https://discourse.ubuntu.com/t/ubuntu-studio-25-04-release-notes/53099)**[.](https://wiki.ubuntu.com/GroovyGorilla/Beta/UbuntuStudio)

Upgrades from 24.10 should be enabled within a month after release, so we appreciate your patience. Upgrades from 25.04 LTS will be enabled after 24.10 reaches End-Of-Life in July 2025.

## New This Release

### GIMP 3.0!

The long-awaited GIMP 3.0 is included by default. GIMP is now capable of non-destructive editing with filters, better Photoshop PSD export, and so very much more! Check out the [GIMP 3.0 release announcement](https://www.gimp.org/news/2025/03/16/gimp-3-0-released/) for more information.

### Pencil2D

Ubuntu Studio now includes **[Pencil2D](http://pencil2d.org)**! This is a 2D animation and drawing application that is sure to be helpful to animators. You can use basic clipart to make animations!

The basic features of Pencil2D are:

- layers support (separated layer for bitmap, vector and soud part)
- bitmap drawing
- vector drawing
- sound support

### LibreOffice No Longer in Minimal Install

The LibreOffice suite is now part of the full desktop install. This will save space for those wishing for a minimalistic setup for their needs.

### Invada Studio Plugins

<figure class="alignright"><img alt="Logo of Invada Records featuring stylized text and a red arrow design." decoding="async" height="61" src="../../../assets/archive/invada-logo1-302b2f5139.png" width="183"/></figure>

Beginning this release we are including the Invada Studio Plugins first created by Invada Records Australia. This includes distortion, delay, dynamics, filter, phaser, reverb, and utility audio plugins.

### PipeWire 1.2.7

<figure class="alignright"><img alt="Logo of PipeWire featuring a stylized 'pw' in light blue on a blue background, alongside the word 'pipewire' in bold dark text." decoding="async" height="419" loading="lazy" sizes="auto, (max-width: 1920px) 100vw, 1920px" src="../../../assets/archive/Pipewire_logo.svg_-821a791c4d.png" srcset="../../../assets/archive/Pipewire_logo.svg_-821a791c4d.png 1920w, ../../../assets/archive/Pipewire_logo.svg_-1024x223-7df6de4a2b.png 1024w, ../../../assets/archive/Pipewire_logo.svg_-768x168-58fc484313.png 768w, ../../../assets/archive/Pipewire_logo.svg_-1536x335-23b82743a0.png 1536w, ../../../assets/archive/Pipewire_logo.svg_-1200x262-decfcfbd0a.png 1200w" width="1920"/></figure>

This release contains **PipeWire 1.2.7**. One major feature this has over 1.2.4 is that `v4l2loopback` support is available via the `pipewire-v4l2` package which is not installed by default.

PipeWire’s JACK compatibility is configured to use out-of-the-box and is zero-latency internally. System latency is configurable via [Ubuntu Studio Audio Configuration](/audio-configuration/).

However, if you would rather use straight JACK 2 instead, that’s also possible. Ubuntu Studio Audio Configuration can disable and enable PipeWire’s JACK compatibility on-the-fly. From there, you can simply use JACK via QJackCtl.

### Ardour 8.12

<figure class="alignright"><img alt="Logo of Ardour featuring a red triangular shape above the word 'ARDOUR' in dark letters." decoding="async" height="256" loading="lazy" src="../../../assets/archive/ardour-592d549db9.png" width="295"/></figure>

This is, as of this writing, the latest release of Ardour, packed with the latest bugfixes.

To help support Ardour’s funding, you may obtain later versions directly from ardour.org. To do so, please [one-time purchase or subscribe to Ardour from their website.](https://ardour.org) If you wish to get later versions of Ardour from us, you will have to wait until the next regular release of Ubuntu Studio, due in October 2025.

## Deprecation of Mailing Lists

Our mailing lists are getting inundated with spam and there is no proper way to fix the filtering. It uses an outdated version of MailMan, so this release announcement will be the last release announcement we send out via email. To get support, we encourage using [Ubuntu Discourse](https://discourse.ubuntu.com) for support, and for community clicking the notification bell in the [Ubuntu Studio category](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188) there.

## Frequently Asked Questions

**Q:** Does Ubuntu Studio contain snaps?  
**A:** Yes. Mozilla’s distribution agreement with Canonical changed, and Ubuntu was forced to no longer distribute Firefox in a native .deb package. We have found that, after numerous improvements, Firefox now performs just as well as the native .deb package did.

Thunderbird also became a snap so that the maintainers can get security patches delivered faster.

Additionally, Freeshow is an Electron-based application. Electron-based applications cannot be packaged in the Ubuntu repositories in that they cannot be packaged in a traditional Debian source package. While such apps do have a build system to create a .deb binary package, it circumvents the source package build system in Launchpad, which is required when packaging for Ubuntu. However, Electron apps also have a facility for creating snaps, which can be uploaded and included. Therefore, for Freeshow to be included in Ubuntu Studio, it had to be packaged as a snap.

We have additional snaps that are Ubuntu-specific, such as the Firmware Updater and the Security Center. Contrary to popular myth, Ubuntu does not have any plans to switch all packages to snaps, nor do we.

**Q**: Will you make an ISO with {my favorite desktop environment}?  
**A:** To do so would require creating an entirely new flavor of Ubuntu, which would require going through the Official Ubuntu Flavor application process. Since we’re completely volunteer-run, we don’t have the time or resources to do this. Instead, we recommend you download the [official flavor for the desktop environment of your choice](https://ubuntu.com/download/flavours) and use [Ubuntu Studio Installer](/ubuntu-studio-installer/) to get Ubuntu Studio – which does \*not\* convert that flavor to Ubuntu Studio but adds its benefits.

**Q:** What if I don’t want all these packages installed on my machine?  
**A:** Simply use the **Ubuntu Studio Installer** to remove the features of Ubuntu Studio you don’t want or need!

## Get Involved!

A wonderful way to contribute is to get involved with the project directly! We’re always looking for new volunteers to help with packaging, documentation, tutorials, user support, and MORE! [Check out all the ways you can contribute!](/contribute/)

**Our project leader, Erich Eickmeyer, is now working on Ubuntu Studio at least part-time, and is hoping that the users of Ubuntu Studio can give enough to generate a monthly part-time income. We’re not there, but if every Ubuntu Studio user donated monthly, we’d be there! Your donations are appreciated! If other distributions can do it, surely we can! See the sidebar for ways to give**!

## Special Thanks

Huge special thanks for this release go to:

- **Eylul Dogruel**: Artwork, Graphics Design
- **Ross Gammon**: Upstream Debian Developer, Testing, Email Support
- **Sebastien Ramacher**: Upstream Debian Developer
- **Dennis Braun**: Upstream Debian Developer
- **Rik Mills**: Kubuntu Council Member, help with Plasma desktop
- **Scarlett Moore:** Kubuntu Project Lead, help with Plasma desktop
- **Len Ovens:** Testing, insight
- **Mauro Gaspari**: Tutorials, Promotion, and Documentation, Testing, keeping Erich sane
- **Simon Quigley:** Qt6 Megastuff
- **Erich Eickmeyer**: Project Leader, Packaging, Development, Direction, Treasurer
- **Steve Langasek:** You are missed.
