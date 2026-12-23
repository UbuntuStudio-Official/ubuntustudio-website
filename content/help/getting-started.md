---
title: "Getting Started"
aliases:
  - /getting-started/
  - /help/content/setups/
  - /help/content/setups/00-bootmedia/
  - /help/content/setups/05-installation/
  - /help/content/setups/10-postinstall/
topic: "Getting started"
weight: 10
summary: "From download to your first project in five steps."
---

New to Ubuntu Studio? Follow these 5 steps to go from download to your first creative project.

{{< guide >}}

{{< guide-step "Download Ubuntu Studio (or add it to Ubuntu)" >}}
For most people, download **Ubuntu Studio {{< release "lts" "label" >}}** (supported for {{< release "lts" "support_length" >}}). If you already use Ubuntu or another official flavor, you can keep your desktop and add Ubuntu Studio packages with [Ubuntu Studio Installer](/help/ubuntu-studio-installer/).

{{< button "Go to Download Page" "download/#lts" >}}
{{< /guide-step >}}

{{< guide-step "Create a bootable USB stick" >}}
You need an 8 GB or larger USB flash drive (the ISO is about 7 GB). Follow the [Ubuntu USB creation guide](https://ubuntu.com/tutorials/install-ubuntu-desktop#3-create-a-bootable-usb-stick) for Windows, macOS, or Linux.
{{< /guide-step >}}

{{< guide-step "Try live first, then install" >}}
Restart your computer and boot from the USB stick. Ubuntu Studio runs as a live desktop so you can test your hardware, audio interface, and apps before installing anything to your hard drive.

When you are ready, click the **Install Ubuntu Studio** icon on the desktop.
{{< /guide-step >}}

{{< guide-step "Check your audio setup" >}}
Desktop sound and most USB audio interfaces work out of the box with PipeWire. If you record music or hear clicks/crackling, open **Ubuntu Studio Audio Configuration** from the application menu to adjust latency.

[Read the Audio Setup & Troubleshooting Guide →](/help/audio-configuration/)
{{< /guide-step >}}

{{< guide-step "Open your first project" >}}
All included tools are grouped by category in the application menu: **Ardour** and **Audacity** for audio, **Kdenlive** and **OBS Studio** for video, **Krita**, **GIMP**, **Inkscape**, and **Blender** for graphics, and **Darktable** for RAW photography.

[Browse all included apps in the Tour →](/features/) · [Need help? Visit Support →](/help/)
{{< /guide-step >}}

{{< /guide >}}

{{< next-bar
  label="Where to go next"
  title="Tune your audio or explore included apps"
  text="Check supported USB interfaces and crackling fixes, or browse every creative app included in Ubuntu Studio."
  primary_label="Audio Setup Guide" primary_url="help/audio-configuration/"
  secondary_label="Browse Apps (Features)" secondary_url="features/" >}}
