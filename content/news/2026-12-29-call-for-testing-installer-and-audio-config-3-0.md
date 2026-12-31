---
title: "Call for Testing: Redesigned Ubuntu Studio Installer and Audio Configuration 3.0"
date: 2026-12-29
slug: call-for-testing-installer-and-audio-config-3-0
category: Announcement
tags:
  - help-wanted
  - testing
summary: >-
  Test builds of the redesigned Ubuntu Studio Installer and Audio Configuration
  3.0 are now available for Ubuntu 24.04 LTS, 26.04 LTS, and 27.04 Dev. Both
  apps work on Ubuntu GNOME, Kubuntu, and other flavors as well as Ubuntu Studio.
draft: false
---
Test builds of the redesigned **Ubuntu Studio Installer 3.0** and **Ubuntu Studio Audio Configuration 3.0** are now ready in our testing PPA for Ubuntu 24.04 LTS, 26.04 LTS, and 27.04 Dev.

You do not need to run Ubuntu Studio to try them out. Both tools are built for standard Ubuntu GNOME, Kubuntu, and other Ubuntu flavors as well as Ubuntu Studio, so anyone interested can help test before the 27.04 upload.

{{< image src="installer_3_0_plasma_dark.png" alt="Redesigned Ubuntu Studio Installer 3.0 and Audio Configuration 3.0 running on Ubuntu Studio 27.04 KDE Plasma" caption=`Ubuntu Studio Installer 3.0 and Audio Configuration 3.0 on Ubuntu Studio 27.04 KDE Plasma` >}}

## What changed in Ubuntu Studio Installer 3.0

- **Native Qt6 and GTK4 interfaces**: rebuilt on KDE Plasma and GNOME with a left sidebar, real system colors and icon themes, light and dark theme support, and new matching app icons.
- **Unified install, update, and remove flow**: live search, All / Installed / Available filters, suite actions, a pending changes bar, and a Review dialog showing download size, disk space, and exact package lists before applying.
- **Safer package removal**: replaced `apt-get autoremove` with checked removal that protects desktop packages, marks remaining suite apps manual when removing a metapackage, pre-downloads packages before removals in mixed changes, and aborts if the live APT plan changes.
- **Backports and Testing PPA**: detects official Ubuntu Backports updates on LTS releases and adds an isolated Testing PPA page under System for 26.04 LTS testers with `Pin-Priority: 50` and one-click Switch to stable.
- **Silent first-boot audio setup**: `ubuntustudio-audio-firstboot.service` replaces the old login popup and passwordless polkit rule.

## What changed in Ubuntu Studio Audio Configuration 3.0

- **Same native sidebar layout**: Sound, Connections, Performance, and About sections, per-section Reset to recommended, a non-blocking readiness banner for the `audio` group and realtime limits, and unsaved-changes confirmation.
- **Performance page**: real-time priority for the audio interface, access to CPU DMA latency for apps such as Ardour, memory settings for large sample libraries, and the low-latency kernel options. New in the December 31 build, which also runs PipeWire at a higher priority.
- **Live PipeWire readout**: shows live buffer size and sample rate via `pw-metadata`, with interactive selectors when no desktop panel widget is installed.
- **Keep audio devices awake**: new Sound tab option using WirePlumber `session.suspend-timeout-seconds = 0` to prevent clicks and wakeup delays on USB audio interfaces and DACs.
- **Automatic sample rate switching**: new Sound tab option using PipeWire `default.clock.allowed-rates` from 44.1 kHz to 192 kHz so DAWs and audio files run at their native rate.
- **Backend fixes**: working `jack.self-connect-mode` without restarting PipeWire on Apply, safe Dummy Device module unload by ID, FireWire switched to `libpipewire-module-ffado-driver` with `ifexists nofail` and `libpipewire-0.3-modules-extra`, allowlisted kernel flags with GRUB rollback in `writeparams`, and `XDG_CONFIG_HOME` support.

{{< image src="installer_3_0_gnome.png" alt="Ubuntu Studio Installer 3.0 and Audio Configuration 3.0 running natively with GTK4 and Libadwaita on Ubuntu 26.04 LTS GNOME" caption=`Both tools running natively with GTK4 on standard Ubuntu 26.04 LTS GNOME` >}}

## How to install and roll back

Both apps are in the `ubuntustudio-installer` package. These are unofficial builds from our PPA before the official 27.04 upload.

```bash
sudo add-apt-repository ppa:ubuntustudio-dev/ubuntustudio-installer
sudo apt update
sudo apt install ubuntustudio-installer
```

Note for 24.04 LTS users: the Testing PPA page inside Installer targets 26.04 LTS backports, so it will not list 26.04 test builds on 24.04.

To return to the standard Ubuntu archive package and remove the PPA:

```bash
sudo apt install ppa-purge
sudo ppa-purge ppa:ubuntustudio-dev/ubuntustudio-installer
```

For step-by-step help with pictures, see [Install the 3.0 Test Version](/help/install-version-3/), [Ubuntu Studio Installer 3.0](/help/ubuntu-studio-installer-3/), and [Audio Configuration 3.0](/help/audio-configuration-3/).

## Share your feedback

Real hardware testing helps the most - USB, PCIe, or FireWire audio interfaces, MIDI controllers, DAWs with PipeWire-JACK, and desktop look and feel on GNOME and Plasma.

Reply in the [Ubuntu Discourse testing thread](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714) or drop a note in [Matrix #ubuntustudio:ubuntu.com](https://matrix.to/#/#ubuntustudio:ubuntu.com) with your Ubuntu release, desktop environment, hardware, and what worked or broke. Short "it works" reports are helpful too. Please do not use `ubuntu-bug` for PPA packages; reply on Discourse or Matrix instead.
