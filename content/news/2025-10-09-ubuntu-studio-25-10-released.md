---
title: "Ubuntu Studio 25.10 Released"
date: 2025-10-09
slug: "ubuntu-studio-25-10-released"
summary: "The Ubuntu Studio team is pleased to announce the release of Ubuntu Studio 25.10 code-named “Questing Quokka”. This marks Ubuntu Studio’s 37th release. This release is a Regular..."
draft: false
---

<figure class="aligncenter"><img alt="" decoding="async" fetchpriority="high" height="297" sizes="(max-width: 800px) 100vw, 800px" src="../../../assets/archive/finalbanner-45b50f2089.png" srcset="../../../assets/archive/finalbanner-45b50f2089.png 800w, ../../../assets/archive/finalbanner-768x285-e40b6959ba.png 768w" width="800"/></figure>

The Ubuntu Studio team is pleased to announce the release of Ubuntu Studio 25.10 code-named “Questing Quokka”. This marks Ubuntu Studio’s 37th release. This release is a Regular release and as such, it is supported for 9 months, until July 2026.

Since it’s just out, you may experience some issues, so you might want to wait a bit before upgrading. Please see the [release notes](https://discourse.ubuntu.com/t/ubuntu-studio-25-10-release-notes/) for a more complete list of changes and known issues. Listed here are some of the major highlights.

<figure class="aligncenter"><img alt="" decoding="async" height="1080" sizes="(max-width: 1920px) 100vw, 1920px" src="../../../assets/archive/desktop_screenshot-4c90ff6570.png" srcset="../../../assets/archive/desktop_screenshot-4c90ff6570.png 1920w, ../../../assets/archive/desktop_screenshot-1024x576-a6b639899f.png 1024w, ../../../assets/archive/desktop_screenshot-768x432-e36f1d01e9.png 768w, ../../../assets/archive/desktop_screenshot-1536x864-43823b8bc7.png 1536w, ../../../assets/archive/desktop_screenshot-1200x675-06b5c10265.png 1200w" width="1920"/></figure>

You can download Ubuntu Studio 25.10 from our [download page](/download/).

## Special Notes

The Ubuntu Studio 25.10 disk image (ISO) exceeds 4 GB and cannot be downloaded to some file systems such as FAT32 and may not be readable when burned to a standard DVD. For this reason, we recommend downloading to a compatible file system. When creating a boot medium, we recommend [creating a bootable USB stick](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu#1-overview) with the ISO image or burning to a Dual-Layer DVD.

Minimum installation media requirements: Dual-Layer DVD or 8GB USB drive.

Images can be obtained from this link: [https://cdimage.ubuntu.com/ubuntustudio/releases/25.1](https://cdimage.ubuntu.com/ubuntustudio/releases/25.10/release/)[0](https://cdimage.ubuntu.com/ubuntustudio/releases/25.10/release/)[/release/](https://cdimage.ubuntu.com/ubuntustudio/releases/25.10/release/)

Full updated information, including **Upgrade Instructions,** are available in the **[Release Notes](https://discourse.ubuntu.com/t/ubuntu-studio-25-10-release-notes/)**[.](https://wiki.ubuntu.com/GroovyGorilla/Beta/UbuntuStudio)

Upgrades from 25.04 should be enabled within a month after release, so we appreciate your patience. Upgrades from 24.04 LTS will be enabled after 25.04 reaches End-Of-Life in January 2026.

## New This Release

<figure class="alignright"><img alt="" decoding="async" height="212" src="../../../assets/archive/site-logo-713818c906.webp" width="148"/></figure>

### The Return of Internet DJ Console (IDJC)!

After a long hiatus, Internet DJ Console (IDJC) has returned. This package for creating and running Internet-based radio stations had been removed from Debian, but has returned, and therefore, returned to Ubuntu Studio!

<figure class="alignright"><img alt="" decoding="async" height="384" loading="lazy" sizes="auto, (max-width: 384px) 100vw, 384px" src="../../../assets/archive/UbyLIWcj_400x400-0afa166aca.jpg" srcset="../../../assets/archive/UbyLIWcj_400x400-0afa166aca.jpg 384w, ../../../assets/archive/UbyLIWcj_400x400-200x200-8f6843fe9c.jpg 200w" width="384"/></figure>

### JackTrip

Ubuntu Studio now includes **[JackTrip](http://pencil2d.org)**! JackTrip serves two purposes: low-latency networked JACK audio within your network, and low-latency Internet audio collaboration. Bands are even known to jam remotely using JackTrip’s services!

It supports any number of channels (as many as the computer/network can handle) of bidirectional, high quality, uncompressed audio signal streaming.  

### More Musical Plugins

We came to the realization that we needed to support musicians a little better, so we added a few instrument and musical plugins to assist with that:

- din
- drumkv1
- freewheeling
- gxtuner
- Hydrogen Drumkit Effects
- kmetronome
- padthv1
- polyphone
- samplv1
- synthv1

### More Photography Tools

- PhotoCollage – allows you to create photo collage phosters
- PicPlanner – Calculates and displays the positions of the Sun, Moon, and Milky Way for any time and location on earth, to help you get those perfect astronomical photos or for taking pictures during the Golden or Blue hours.

### PipeWire 1.4.7

<figure class="alignright"><img alt="" decoding="async" height="419" loading="lazy" sizes="auto, (max-width: 1920px) 100vw, 1920px" src="../../../assets/archive/Pipewire_logo.svg_-821a791c4d.png" srcset="../../../assets/archive/Pipewire_logo.svg_-821a791c4d.png 1920w, ../../../assets/archive/Pipewire_logo.svg_-1024x223-7df6de4a2b.png 1024w, ../../../assets/archive/Pipewire_logo.svg_-768x168-58fc484313.png 768w, ../../../assets/archive/Pipewire_logo.svg_-1536x335-23b82743a0.png 1536w, ../../../assets/archive/Pipewire_logo.svg_-1200x262-decfcfbd0a.png 1200w" width="1920"/></figure>

This release contains **PipeWire 1.4.7**.

PipeWire’s JACK compatibility is configured to use out-of-the-box and is zero-latency internally. System latency is configurable via [Ubuntu Studio Audio Configuration](/audio-configuration/) and can now be configured on a per-user basis instead of globally.

### Ubuntu Studio Audio Configuration

Speaking of Audio Configuration, we have added a number of options for configuring the PipeWire JACK compatibility, as can be seen in the image below. Additionally, buffer size can now be configured from within any JACK application that supports it, such as Patchance, Carla, Ardour, and more!

<figure class="aligncenter"><img alt="" decoding="async" height="319" loading="lazy" sizes="auto, (max-width: 829px) 100vw, 829px" src="../../../assets/archive/image-2efa386459.png" srcset="../../../assets/archive/image-2efa386459.png 829w, ../../../assets/archive/image-768x296-51f51dc13e.png 768w" width="829"/></figure>

### Ardour 8.12

<figure class="alignright"><img alt="" decoding="async" height="256" loading="lazy" src="../../../assets/archive/ardour-592d549db9.png" width="295"/></figure>

This is, as of this writing, the latest release of Ardour, packed with the latest bugfixes.

To help support Ardour’s funding, you may obtain later versions directly from ardour.org. To do so, please [one-time purchase or subscribe to Ardour from their website.](https://ardour.org) If you wish to get later versions of Ardour from us, you will have to wait until the next release of Ubuntu Studio, due in April 2026.

## Frequently Asked Questions

**Q:** Does Ubuntu Studio contain snaps?  
**A:** Yes. Mozilla’s distribution agreement with Canonical changed, and Ubuntu was forced to no longer distribute Firefox in a native .deb package. We have found that, after numerous improvements, Firefox now performs just as well as the native .deb package did.

Thunderbird also became a snap so that the maintainers can get security patches delivered faster.

Additionally, Freeshow is an Electron-based application. Electron-based applications cannot be packaged in the Ubuntu repositories in that they cannot be packaged in a traditional Debian source package. While such apps do have a build system to create a .deb binary package, it circumvents the source package build system in Launchpad, which is required when packaging for Ubuntu. However, Electron apps also have a facility for creating snaps, which can be uploaded and included. Therefore, for Freeshow to be included in Ubuntu Studio, it had to be packaged as a snap.

We have additional snaps that are Ubuntu-specific, such as the Firmware Updater and the Security Center. Contrary to popular myth, Ubuntu does not have any plans to switch all packages to snaps, nor do we.

**Q**: Will you make an ISO with {my favorite desktop environment}?  
**A:** To do so would require creating an entirely new flavor of Ubuntu, which would require going through the Official Ubuntu Flavor application process. Since we’re completely volunteer-run, we don’t have the time or resources to do this. Instead, we recommend you download the [official flavor for the desktop environment of your choice](https://ubuntu.com/download/flavours) and use [Ubuntu Studio Installer](/ubuntu-studio-installer/) to get Ubuntu Studio – which does \*not\* convert that flavor to Ubuntu Studio but adds its benefits.

**Q:** What if I don’t want all these packages installed on my machine?  
**A:** Simply use the **Ubuntu Studio Installer** to remove the features of Ubuntu Studio you don’t want or need! Additionally, we include a Minimal Install option that, when used with Ubuntu Studio Installer, will give you the Ubuntu Studio experience for whatever your desktop studio needs!

## Get Involved!

A wonderful way to contribute is to get involved with the project directly! We’re always looking for new volunteers to help with packaging, documentation, tutorials, user support, and MORE! [Check out all the ways you can contribute!](/contribute/)

**Our project leader, Erich Eickmeyer, is now working on Ubuntu Studio at least part-time, and is hoping that the users of Ubuntu Studio can give enough to generate a monthly part-time income. We’re not there, but if every Ubuntu Studio user donated monthly, we’d be there! Your donations are appreciated! If other distributions can do it, surely we can! See the sidebar for ways to give**!

## Contact the Team

The best way to contact the Ubuntu Studio team is via the [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/).

## Special Thanks

Huge special thanks for this release go to:

- **Eylul Dogruel**: Artwork, Graphics Design
- **Ross Gammon**: Upstream Debian Developer, Testing
- **Sebastien Ramacher**: Upstream Debian Developer
- **Dennis Braun**: Upstream Debian Developer
- **Rik Mills**: Kubuntu Council Member, help with Plasma desktop
- **Scarlett Moore:** Kubuntu Project Lead, help with Plasma desktop
- **Len Ovens:** Testing, insight
- **Mauro Gaspari**: Tutorials, Promotion, and Documentation, Testing, keeping Erich sane
- **Erich Eickmeyer**: Project Leader, Packaging, Development, Direction, Treasurer
- **Steve Langasek:** You are missed.
