---
# Copied from the Ubuntu Wiki by scripts/sync_wiki.py. Edit the wiki page, not this file.
title: "Testing Guide"
linkTitle: "Testing Guide"
url: "/get-involved/development/testing/"
weight: 50
summary: "How to test daily images and new packages."
wiki: "Ubuntu_Studio/dev/testing"
wiki_edited: "2026-12-29"
---

This page explains how to test Ubuntu Studio development ISOs (daily builds, monthly snapshots, Beta, and Release Candidate).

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

## Testing New App Versions

If you want to test newer versions of creative apps on Ubuntu Studio 26.04 LTS before they reach Ubuntu Backports, see [Test New Versions from Our PPA](https://www.ubuntustudio.org/help/test-new-versions/) on our website.
