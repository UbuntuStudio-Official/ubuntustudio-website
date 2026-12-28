---
# Copied from the Ubuntu Wiki by scripts/sync_wiki.py. Edit the wiki page, not this file.
title: "ISO Testing Guide"
linkTitle: "ISO Testing Guide"
url: "/get-involved/development/testing/"
weight: 50
summary: "How to test daily images and report results."
wiki: "Ubuntu_Studio/dev/testing"
wiki_edited: "2026-12-28"
---

This page explains how to test Ubuntu Studio development ISOs (daily builds, monthly snapshots, Beta, and Release Candidate), and how to test new packages before everyone gets them.

## Before You Start

1.  Create a [Launchpad](https://launchpad.net/) / Ubuntu One account if you do not have one yet.
2.  Join the [~ubuntu-testing](https://launchpad.net/~ubuntu-testing) team on Launchpad (required to log test results).
3.  Download the latest ISO:
    - Daily builds: [cdimage.ubuntu.com/ubuntustudio/tenacious/daily-live/current/](https://cdimage.ubuntu.com/ubuntustudio/tenacious/daily-live/current/)
    - Monthly snapshots / Beta / RC: [cdimage.ubuntu.com/ubuntustudio/releases/27.04/release/](https://cdimage.ubuntu.com/ubuntustudio/releases/27.04/release/)

## What to Test

You can test on real hardware or in a VM (QEMU/KVM with UEFI or VirtualBox, minimum 4 GB RAM - 6 GB recommended - and 30 GB disk).

- **Live session:** Boot the ISO (UEFI preferred), verify the desktop loads cleanly, network works, and basic apps open.
- **Installation:** Run the installer (clean install; for Beta/RC also test upgrade from 26.10 if possible) and reboot into the installed system.
- **Desktop & snaps:** Check that KDE Plasma loads cleanly, open a terminal and run `snap list` (all pre-installed snaps should show up without errors) and `systemctl --failed` (it should report 0 failed units).
- **Ubuntu Studio tools:** Open `ubuntustudio-installer` (verify workflow metapackages list cleanly) and `ubuntustudio-audio-config` (check changing buffer/sample rate and PipeWire/JACK status).
- **CPU & audio performance (real hardware):** Open `cpupower-gui` and try switching between Balanced and Performance. Watch the current CPU frequency in `cpupower-gui` (or KDE System Monitor) while opening an app - it should rise under load instead of staying stuck at the minimum speed. Also check that audio keeps working cleanly after putting the PC to sleep and waking it up.
- **Creative workflows:** Test sound playback/recording through PipeWire (including JACK routing in `qpwgraph`, Ardour, or Carla) and launch core apps from your workflow (Audacity, GIMP, Krita, Blender, Kdenlive, Scribus).
- **Creative hardware (bare metal):** If testing on real hardware, check USB/FireWire audio interfaces, MIDI controllers, and drawing tablets (pressure sensitivity in Krita/GIMP).

## Logging Results

1.  Open [Ubuntu Test Observer](https://tests.ubuntu.com/) and find the matching Ubuntu Studio image.
2.  Log **Pass** or **Fail** for the test case you ran.
3.  Add 2-3 lines in the comment so the release team knows what was actually verified:
    - Hardware or VM setup (for example: QEMU/KVM UEFI, VirtualBox, laptop model / audio interface).
    - Install type (clean install or upgrade).
    - Which creative apps or audio checks you ran.

## Reporting Bugs

- If something crashes or fails to install, file a bug with `ubuntu-bug <package-name>` or on [Launchpad](https://bugs.launchpad.net/ubuntu/) and link the bug number in your Test Observer report.
- If you are not sure which package owns the bug, ask in [\#ubuntustudio:ubuntu.com](https://matrix.to/#/#ubuntustudio:ubuntu.com) on Matrix or on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188).
- Note: First-time testers are welcome to drop a quick summary of their run in `#ubuntustudio:ubuntu.com` or on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188).

  

## Testing New Packages

We test new versions of creative apps in our own PPAs before they go to Ubuntu Backports or into a new release. Audio interfaces, MIDI controllers, cameras, and drawing tablets often behave differently than in a virtual machine, so tests on real hardware help us a lot.

**Important:** These PPAs are for testing. Do not use them on a computer you need for work, and make a copy of your projects first. A new version can convert a project so that the old one cannot open it. If you only want a newer app, use [Ubuntu Backports](https://ubuntustudio.org/help/backports/) instead.

### Our Testing PPAs

- **`ppa:ubuntustudio-ppa/backports-staging`** - newer creative apps for **Ubuntu Studio 26.04 LTS** (`resolute`), before we send them to Ubuntu Backports. [See what is there now.](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging)
- **`ppa:ubuntustudio-dev/ubuntustudio-installer`** - test builds of Ubuntu Studio Installer and Ubuntu Studio Audio Configuration. Both are in one package, `ubuntustudio-installer`. [See which releases it supports.](https://launchpad.net/~ubuntustudio-dev/+archive/ubuntu/ubuntustudio-installer)

### Before You Add a PPA

A PPA has the same priority as the normal Ubuntu packages. After you add it, **the next system update installs every newer package from it**, not only the one you want to test. For example, you add it for darktable, and it also updates OBS Studio. Choose one of these ways:

- **Test one version:** add the PPA, install the package, and remove the PPA right away. This is the simple way.
- **Follow test builds of one app:** keep the PPA, but tell apt to use it for this app only.
- **Test everything:** add the PPA and update as usual. Do this only on a test system.

The examples use `darktable`.

### Test One Version

Write down the version you have now:

    apt-cache policy darktable

Add the PPA and install the package:

    sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
    sudo apt update
    sudo apt install darktable

Check that **Installed** now shows a version that ends with `ppa1` or a similar number:

    apt-cache policy darktable

Remove the PPA, so that it does not update anything else:

    sudo add-apt-repository --remove ppa:ubuntustudio-ppa/backports-staging

The test version stays installed. When the same version comes to Ubuntu Backports, you get it with your normal updates.

### Follow Test Builds of One App

Do this **before** you add the PPA. Create the file:

    sudo nano /etc/apt/preferences.d/ubuntustudio-staging

Put this text in it. The first part stops all packages from the PPA, the second part allows darktable:

    Package: *
    Pin: release o=LP-PPA-ubuntustudio-ppa-backports-staging
    Pin-Priority: 50

    Package: darktable darktable-*
    Pin: release o=LP-PPA-ubuntustudio-ppa-backports-staging
    Pin-Priority: 500

Save with Ctrl+O and Enter, close with Ctrl+X. Then add the PPA and install the package as shown above, but do not remove the PPA. Check the result with `apt-cache policy darktable`: the PPA version should have `500` next to it. Run `apt list --upgradable` too: it should not show other packages from the PPA.

When you finish testing, first go back to the normal version as shown below, or remove the PPA if you want to keep the test version. Then delete the file:

    sudo rm /etc/apt/preferences.d/ubuntustudio-staging

Do not delete the file while the PPA is still on. The next system update would install everything from the PPA.

### Test the Installer and Audio Configuration

    sudo add-apt-repository ppa:ubuntustudio-dev/ubuntustudio-installer
    sudo apt update
    sudo apt install ubuntustudio-installer

Please try these things and tell us what happened:

- Installer: add one app, add a full suite, remove an app you do not need.
- Audio Configuration: change the buffer size, open all three tabs, press Apply and then cancel the password window.

### What to Test in an App

- Open a **copy** of a real project, save it, close the app, and open it again.
- Use the hardware you have: audio interface, MIDI, camera, tablet, external drive.
- Check your plugins, and import and export of the formats you use.
- If something is slower or missing, compare it with the version you had before.

### Go Back to the Normal Version

Removing the PPA does **not** bring the old version back. Use `ppa-purge` for that. The PPA must still be added. If you already removed it, add it again first.

    sudo apt install ppa-purge
    sudo ppa-purge ppa:ubuntustudio-ppa/backports-staging

`ppa-purge` works on **every** installed package that is also in the PPA, not only on the one you tested. Read the list before you press Y. Packages that you installed from Ubuntu Backports stay as they are.

Then check the version with `apt-cache policy darktable`. If you see a version with `bpo26.04` or an error about dependencies, the app is also in Ubuntu Backports. In this case [go back by version number](https://ubuntustudio.org/help/backports/#go-back-to-the-normal-version).

### Tell Us What You Found

Write in [\#ubuntustudio:ubuntu.com](https://matrix.to/#/#ubuntustudio:ubuntu.com) on Matrix or on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188). "It works" is also useful. Do not use `ubuntu-bug` for PPA packages, it accepts only official ones.

You can copy this:

    Ubuntu Studio version:
    Package and version (from apt-cache policy):
    Hardware:
    What I tested:
    Works / does not work:
    Error text from the terminal, if any:
