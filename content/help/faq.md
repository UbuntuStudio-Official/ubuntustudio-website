---
title: "Frequently Asked Questions"
topic: "FAQ"
weight: 10
summary: "Short answers about versions, installing, audio, and hardware."
aliases: ["/help/content/support/UbuntuStudio--FAQ/", "/help/content/support/ubuntustudio-faq/"]
---

## General

### What is Ubuntu Studio?

Ubuntu Studio is an official Ubuntu flavor for people who make music, video, graphics, photos, and books. It uses the KDE Plasma desktop, and audio is set up for recording from the start.

### How is it different from Ubuntu?

Under the hood it is the same Ubuntu, with the same packages and updates. The difference is what you get after installing: another desktop, creative apps already in the menu, and audio settings for low latency.

### Is it free?

Yes, also for paid work. You can use it on as many computers as you like.

### LTS or the newest version?

Take **{{< release "lts" "label" >}}** if you want to install once and work. It gets updates until {{< release "lts" "supported_until" >}}. Take **{{< release "interim" "label" >}}** if you need newer apps or have very new hardware. It gets updates until {{< release "interim" "supported_until" >}}, then you need to upgrade. You can also stay on the LTS and [get newer versions of some apps](/help/backports/).

### When is the next version coming out?

New versions come out in April and October, together with Ubuntu. Every two years the April one is an LTS. The [News](/news/) page has the announcements.

## Installing

### How do I install it?

Follow the [Getting Started](/help/getting-started/) guide. You can try everything from a USB stick first, without changing your computer.

### I already have Ubuntu. Do I need to reinstall?

No. [Ubuntu Studio Installer](/help/ubuntu-studio-installer/) adds our apps and audio settings to Ubuntu or any official flavor. Your desktop stays as it is.

### Can I run it in a virtual machine?

Not for real work. Audio in a virtual machine crackles or drops out, and video rendering is much slower.

### Why does it ask me to reboot after the first login?

This is normal. The reboot turns on the audio settings for your user. Every new user on the computer sees this once.

## Audio

### Do I still need to set up JACK?

No. Ubuntu Studio uses PipeWire. It handles normal desktop sound and JACK apps at the same time.

### I hear clicks or crackling. What can I do?

Increase the buffer size. [Ubuntu Studio Audio Configuration](/help/audio-configuration/) shows how, and what else to try.

## Hardware

### Will my audio interface work?

If it is USB class-compliant, it works without drivers. Most modern USB interfaces are. The [audio guide](/help/audio-configuration/) has examples. For other devices, boot from the USB stick and try before you install.

### Can I install TLP to save battery?

Please do not. TLP conflicts with a package that the desktop needs, and installing it can remove the whole desktop. Use the power profiles in the system tray.

## Apps

### Which apps are included?

See [Features](/features/). During installation you can choose only the suites you need.

### Can I run Windows audio plugins (VST/CLAP)?

Many of them, yes, with Wine and a plugin bridge such as [vstbridge](https://github.com/rations/vstbridge) (for the latest Wine Staging) or [yabridge](https://github.com/robbert-vdh/yabridge) (for Wine 9.21 or older). Neither bridge is pre-installed because they are not in the Ubuntu archive, and official Ubuntu flavors can only ship packages from the archive. Commercial installers like Native Access can require extra Wine tweaks - see the [community discussion on Ubuntu Discourse](https://discourse.ubuntu.com/t/running-windows-audio-plugins-yabridge-vstbridge-on-ubuntu-studio/93543) for real-world notes and workarounds.

## Did not find your answer?

Ask on [Ubuntu Discourse](https://discourse.ubuntu.com/t/welcome-to-support-and-help/49951) or in the [Matrix chat](https://matrix.to/#/#ubuntustudio:ubuntu.com).
