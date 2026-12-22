---
title: "Ubuntu Studio 26.04 LTS Release Notes"
url: "/ubuntu-studio-26-04-lts-release-notes/"
nav_active: "Help"
summary: "Release notes, highlights, package versions, upgrade instructions, and known issues for Ubuntu Studio 26.04 LTS (Resolute Raccoon)."
---

Ubuntu Studio shares some of the same desktop features as Kubuntu. Please see the [Kubuntu 26.04 release notes](https://kubuntu.org/news/kubuntu-26-04-release-notes/) for additional information.

---

## Getting Ubuntu Studio 26.04 LTS

### Download a Disk Image

- [Download Ubuntu Studio 26.04.1 LTS](../download/#lts) or browse [official cdimage mirrors](https://cdimage.ubuntu.com/ubuntustudio/releases/resolute/release/)

Instructions for writing the image to a USB flash drive can be found in the [Ubuntu USB creation guide](https://ubuntu.com/tutorials/create-a-usb-stick-on-ubuntu). Note: this ISO image exceeds 4.0 GB and will not write to a DVD. Use a USB flash drive of 8 GB or larger.

### Check SHA256SUM for the Downloaded ISO

It is recommended to [verify your image file](https://ubuntu.com/tutorials/how-to-verify-ubuntu) so your installation goes smoothly. Compare your SHA256 checksum with the `SHA256SUMS` file found [alongside the images](https://cdimage.ubuntu.com/ubuntustudio/releases/resolute/release/).

---

## Upgrading to Ubuntu Studio 26.04 LTS

Upgrades to 26.04 from 25.10 are enabled after release and you should receive a notification if you are running Ubuntu Studio 25.10. If you do not receive a notification, make sure you have `plasma-distro-release-notifier` installed.

To upgrade automatically, click on the notification icon in your system tray.

To manually upgrade, press `Alt+Space` to invoke KRunner and run:

```bash
do-release-upgrade -f DistUpgradeViewKDE
```

Alternatively, run this from Konsole:

```bash
do-release-upgrade
```

Upgrades to Ubuntu Studio 26.04 LTS from Ubuntu Studio 24.04 LTS are enabled with the release of Ubuntu Studio 26.04.1.

---

## Changes for This Release

*(compared to 25.10 Questing Quokka)*

### Highlights

* **Ubuntu Studio Installer and Audio Configuration completely rewritten** in Python with dual GTK4 and Qt6 UI backends. The application automatically detects your desktop environment and launches the appropriate interface. Both tools now support internationalization with translations for 21 languages including Arabic, Chinese (Simplified), Czech, Estonian, French, German, Hindi, Italian, Japanese, Korean, Latvian, Lithuanian, Dutch, Polish, Portuguese, Brazilian Portuguese, Russian, Slovak, Spanish, Turkish, and Ukrainian.
* **Ubuntu Studio Audio Configuration** now includes FFADO support for FireWire audio devices and PipeWire buffer/sample-rate configuration via dropdown menus instead of text entry.
* **New Borealis sound theme** replaces the previous Ocean sound theme. This is the sound theme Ubuntu Studio used back in the early (7.10 Gutsy Gibbon) days, and now it is back.
* **New wallpapers** for the Resolute Raccoon cycle with a refreshed visual identity across all themes.
* **Live session improvements**: The screensaver and lock screen are now inhibited during the entire live session, fixing a long-standing annoyance where the screen would lock and prompt for a non-existent password.
* **SDDM theme refinements** with improved login box colors and updated activity spinner.
* **Splash screen** busy widget replaced with a spinning Ubuntu Studio logo.
* **GTK 2 package removal** continues: `phasex`, `alsa-tools-gui`, `mudita24`, `invada-studio-plugins-lv2`, `ir.lv2`, and `xsynth-dssi` have been removed as GTK 2 is no longer supported in upstream Debian.
* **Haruna removed** in favor of VLC as the default media player.
* **jack-keyboard removed** in favor of `vmpk` (Virtual MIDI Piano Keyboard).

### New Packages

* **Loopino** - A lightweight audio sampler plugin (LV2/CLAP/VST2) for loading, trimming, and looping audio files with drag-and-drop support and on-the-fly recording.
* **DistroAV** (formerly OBS-NDI) - Network audio/video for OBS Studio using NDI technology (available in the repositories, not installed by default).
* **snd-hdspe** - DKMS kernel driver for RME HDSPe MADI, AES, RayDAT, AIO, and AIO Pro PCIe sound cards (available in the repositories, installed via `sudo apt install alsa-hdspe-dkms`).
* **Plasma PipeWire Settings** - A Plasma applet for managing PipeWire configuration directly from the system tray.
* **Plasma Window Title Applet** - Displays the active window title in a KDE Plasma panel for users who prefer a traditional desktop layout (used in the macOS-like theme).

### Audio

* PipeWire continues as the default audio server with improved integration
* RaySession upgraded to 0.17.4 (from 0.14.x), with numerous bugfixes
* Patchance upgraded to 1.3.2, including the new 1.3.0 feature release and subsequent bugfixes
* Geonkick upgraded to 3.7.0
* BChoppr upgraded to 1.12.8
* Loopino 0.5.0 added as a new audio plugin
* harpwise upgraded to 6.34.4

### Graphics

* Blender upgraded to 5.0.1

### Video

* OBS Studio upgraded to 32.1.0
* FreeShow upgraded to 1.5.9 (snap)
* QPrompt upgraded to 2.0.1 with full Qt6/KF6 port
* DistroAV 6.1.1 added for NDI support in OBS Studio (in repositories)

### Desktop Environment & Theming

* Orchis KDE theme updated with patches to fix decoration shade mismatch and disable transparency/blur in solid Kvantum themes
* Updated wallpapers and visual identity for Resolute Raccoon
* Desktop theme metadata converted from `.desktop` to `.json` format for Plasma 6 compatibility
* Menus now include translations

---

## Current Version of Main Multimedia Packages

* [Blender](https://launchpad.net/ubuntu/+source/blender) 5.0.1
* [Kdenlive](https://launchpad.net/ubuntu/+source/kdenlive) 25.12.3
* [Krita](https://launchpad.net/ubuntu/+source/krita) 6.0.1
* [GIMP](https://launchpad.net/ubuntu/+source/gimp) 3.2.0
* [Ardour](https://launchpad.net/ubuntu/+source/ardour) 9.0.0
* [Scribus](https://launchpad.net/ubuntu/+source/scribus) 1.6.5
* [Darktable](https://launchpad.net/ubuntu/+source/darktable) 5.4.1
* [Inkscape](https://launchpad.net/ubuntu/+source/inkscape) 1.4.3
* [Carla](https://launchpad.net/ubuntu/+source/carla) 2.5.10
* [OBS Studio](https://launchpad.net/ubuntu/+source/obs-studio) 32.1.0
* [MyPaint](https://launchpad.net/ubuntu/+source/mypaint) 2.0.1
* [Audacity](https://launchpad.net/ubuntu/+source/audacity) 3.7.7

---

## A Note About TLP (Tuned for Linux Power)

Many people prefer using `tlp` for power management on Linux-based laptops, usually after following guides online. However, installing `tlp` will result in a conflict against `power-profiles-daemon`, which is installed in Ubuntu Studio.

`power-profiles-daemon` is required by the KDE Plasma desktop environment and is the preferred choice for power management on Ubuntu Studio. Uninstalling it will result in uninstallation of `ubuntustudio-desktop-core`, which may result in the auto-removal of the entire desktop environment.

For power management in Ubuntu Studio, please do not attempt to install `tlp` as we cannot support it. Instead, use the built-in Power Profiles in the Power Management menu in the system tray.

For fine-tuning of CPU power usage, `cpupower-gui` is also installed by default.

---

## Known Problems

* An issue has been identified in which people upgrading with Ubuntu Pro enabled are [being told a false positive that the packages from Ubuntu Pro (UbuntuESMApps) are foreign packages](https://bugs.launchpad.net/ubuntu/+source/ubuntu-release-upgrader/+bug/2168979). This is outside of the Ubuntu Studio team's scope to fix, so we are waiting for fixes from other teams.
* Ubuntu Studio uses the same KDE Plasma desktop environment as the official Kubuntu release, and thus may be affected by some of the same issues. This is also true of the core packages of Ubuntu. You can see their release notes for [Kubuntu](https://kubuntu.org/news/kubuntu-26-04-release-notes/) and [All of Ubuntu](https://documentation.ubuntu.com/release-notes/26.04/).
* You will be prompted, upon first login of any new user, to reboot to apply proper audio configurations for audio production. This is intentional and is a workaround for the installer's inability to [configure the first user as part of the "audio" group or add new users automatically](https://launchpad.net/bugs/2063899).

---

## Support

Ubuntu Studio 26.04 LTS (Resolute Raccoon) is supported for 3 years, until April 2029.

<div class="us-next-bar">
<div>
<span class="us-next-bar-label">Ubuntu Studio 26.04.1 LTS</span>
<h3>Ready to install or upgrade?</h3>
<p>Download the 26.04.1 LTS ISO or check our Help &amp; Support guides.</p>
</div>
<div class="us-next-bar-actions">
<a class="us-btn-primary" href="../download/#lts">Download 26.04.1 LTS</a>
<a class="us-btn-secondary" href="../support/">Help &amp; Support</a>
</div>
</div>
