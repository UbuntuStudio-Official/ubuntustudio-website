---
# Copied from the Ubuntu Wiki by scripts/sync_wiki.py. Edit the wiki page, not this file.
title: "Roadmap"
linkTitle: "Roadmap"
url: "/get-involved/development/roadmap/"
weight: 30
summary: "Dates and tasks for the next release."
wiki: "Ubuntu_Studio/dev/roadmap"
wiki_edited: "2027-01-01"
---

## Ubuntu Studio 27.04 (Tenacious T-Rex) Roadmap

Working roadmap for the Ubuntu Studio 27.04 (tenacious) release cycle, focused on stability, package maintenance, 26.04 LTS backports, and team transition.

## Completed (December 2026)

**\[x\] Tech:** Restored green 27.04 daily ISOs (`core26` / `gnome-core26` / `mesa-2604`, [MP #517904](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/517904)) and verified 20261215 / 20261219 ISOs on [Test Observer](https://tests.ubuntu.com)

**\[x\] Tech:** Cleaned `tenacious` seeds ([MP #518617](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518617)), dropped broken `snap:freeshow` ([MP #518650](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518650)), and rebuilt `ubuntustudio-meta` 27.04.3 ([LP #2193391](https://bugs.launchpad.net/bugs/2193391))

**\[x\] Tech:** Fixed `cpupower-gui` Balanced CPU frequency lock in 27.04 ([LP #2178313](https://bugs.launchpad.net/bugs/2178313)) and synced `1.0.2-2` from Debian ([Debian #1158327](https://bugs.debian.org/1158327), [LP #2194084](https://bugs.launchpad.net/bugs/2194084), zero Ubuntu delta)

**\[x\] Tech:** Synced `shotcut` 26.11.15+ds-2 from Debian ([Debian #1159006](https://bugs.debian.org/1159006), [LP #2194288](https://bugs.launchpad.net/bugs/2194288), zero Ubuntu delta)

**\[x\] Tech:** Landed `ubuntustudio-default-settings` `27.04.1` and `27.04.2` ([LP #2193454](https://bugs.launchpad.net/bugs/2193454), [LP #2193456](https://bugs.launchpad.net/bugs/2193456), [LP #2193458](https://bugs.launchpad.net/bugs/2193458))

**\[x\] Joint:** Relaunched [ubuntustudio.org](https://www.ubuntustudio.org/) on Hugo and published updated [Audio Configuration](https://www.ubuntustudio.org/help/audio-configuration/), [Installer](https://www.ubuntustudio.org/help/ubuntu-studio-installer/), [Backports](https://www.ubuntustudio.org/help/backports/), and [Testing PPA](https://www.ubuntustudio.org/help/test-new-versions/) guides

**\[x\] Tech:** Published [Windows Audio Plugins](https://www.ubuntustudio.org/help/windows-audio-plugins/) guide with step-by-step screenshots for VST Environment (`vstenv`), `vstbridge`, Ardour, and Carla ([PR #81](https://github.com/UbuntuStudio-Official/ubuntustudio-website/pull/81), [PR #82](https://github.com/UbuntuStudio-Official/ubuntustudio-website/pull/82))

**\[x\] Tech:** Published step-by-step Help guides on [ubuntustudio.org](https://www.ubuntustudio.org/help/): [REAPER](https://www.ubuntustudio.org/help/reaper/), [First Recording](https://www.ubuntustudio.org/help/first-recording/), [Drawing Tablet](https://www.ubuntustudio.org/help/drawing-tablet/), [Monitor Colors](https://www.ubuntustudio.org/help/monitor-colors/), and 3.0 testing guides for [Install 3.0](https://www.ubuntustudio.org/help/test-our-apps/), [Installer 3.0](https://www.ubuntustudio.org/help/add-remove-apps/), and [Audio Configuration 3.0](https://www.ubuntustudio.org/help/audio-settings/)

**\[x\] Tech:** Set up staging/preview workflow for `ubuntustudio.org` website edits ([staging preview](https://ubuntustudio-official.github.io/ubuntustudio-website/) and Pages CMS)

## Active: Before Feature & Debian Import Freeze (2027-02-25)

### Ubuntu Studio Packages & SRUs

**\[ \] Tech:** `ubuntustudio-default-settings` 24.04 -\> 26.04 LTS missing window titlebars (Materia to Orchis KDE/GTK migration) - [LP #2194842](https://bugs.launchpad.net/bugs/2194842) SRU debdiff `26.04.36` awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `lowlatency-kernel` 24.04 -\> 26.04 LTS upgrade pulls in `linux-nvidia-bos` on non-NVIDIA systems - [LP #2194846](https://bugs.launchpad.net/bugs/2194846) (`~canonical-kernel-team` subscribed)

**\[ \] Tech:** `ubuntustudio-default-settings` (GRUB lowlatency, PipeWire-JACK upgrade, `ntsync` auto-load) - [LP #2194293](https://bugs.launchpad.net/bugs/2194293) debdiffs for `27.04.3`, `26.10.10`, and `26.04.35` awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `carla` `CarlaPatchbay*.so` `heap-use-after-free` during Audacity VST scan - [LP #2194848](https://bugs.launchpad.net/bugs/2194848), upstream [PR #2097](https://github.com/falkTX/Carla/pull/2097), debdiffs for `2.5.10-0ubuntu7`, `2.5.10-0ubuntu4.3`, and `2.5.10-0ubuntu4.2` awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `carla` bridge package file conflicts - [LP #2166339](https://bugs.launchpad.net/bugs/2166339) debdiffs for `2.5.10-0ubuntu6`, `2.5.10-0ubuntu4.2`, and `2.5.10-0ubuntu4.1` awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `displaycal` (`displaycal-py3` 3.9.17-1) Python 3.14 startup and `demjson_compat.encode()` crashes on 26.04 LTS - [LP #2194719](https://bugs.launchpad.net/bugs/2194719) SRU debdiff `3.9.17-1ubuntu0.1` awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `ubuntustudio-audio-config` login crash on Ubuntu Desktop 26.04 / 26.10 GNOME - [LP #2194747](https://bugs.launchpad.net/bugs/2194747), fixed in 27.04 by 3.0.0 with SRUs for 26.04 and 26.10 to follow

**\[ \] Tech:** `ubuntustudio-installer` 3.0.0 for `tenacious` - redesigned Qt 6 / GTK 4 Installer and Audio Configuration; `3.0.0~ppa4` live in [testing PPA](https://launchpad.net/~ubuntustudio-dev/+archive/ubuntu/ubuntustudio-installer) for 24.04, 26.04, and 27.04 ([Discourse #93714](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714), [news post](https://www.ubuntustudio.org/2026/12/call-for-testing-installer-and-audio-config-3-0/))

**\[ \] Tech:** `cpupower-gui` 26.10 / 26.04 LTS SRUs - [LP #2178313](https://bugs.launchpad.net/bugs/2178313) awaiting SRU review

**\[ \] Tech:** `fluidsynth.service` userns fix - [LP #2175621](https://bugs.launchpad.net/bugs/2175621) / [Debian #1159342](https://bugs.debian.org/1159342) / [Salsa MR !5](https://salsa.debian.org/multimedia-team/fluidsynth/-/merge_requests/5) (upstream [PR #1973](https://github.com/FluidSynth/fluidsynth/pull/1973) merged; 27.04 / 26.10 / 26.04 debdiffs awaiting `~ubuntu-sponsors`)

### 26.04 LTS Backports (resolute-backports)

Staging builds with `amd64v3` in [`backports-staging`](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging):

**\[ \] Tech:** `shotcut` 26.11.15 - [LP #2194605](https://bugs.launchpad.net/bugs/2194605) backport request awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `audacity` 4.0.2 - [LP #2194606](https://bugs.launchpad.net/bugs/2194606) backport request with debdiff awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `obs-studio` 33.0.3 - [LP #2194607](https://bugs.launchpad.net/bugs/2194607) backport request with debdiff awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `krita` 6.0.5 - [LP #2194715](https://bugs.launchpad.net/bugs/2194715) backport request with debdiff awaiting `~ubuntu-sponsors`

**\[ \] Tech:** `darktable` 5.8.0 - built in `backports-staging`, waiting for 5.8.0 to land in `tenacious`

**\[ \] Tech:** `lsp-plugins` 1.2.38 - [LP #2194821](https://bugs.launchpad.net/bugs/2194821) backport request with debdiff awaiting `~ubuntu-sponsors`

### Debian Packaging & 27.04 Auto-Sync

**\[ \] Tech:** `cpupower-gui` 1.0.2-3 VM `cpufreq` crash fix - [RFS #1159651](https://bugs.debian.org/1159651), [PR #155](https://github.com/vagnum08/cpupower-gui/pull/155)

**\[ \] Tech:** `rtirq` 20240905 - [Salsa MR !3](https://salsa.debian.org/multimedia-team/rtirq/-/merge_requests/3), [RFS #1159686](https://bugs.debian.org/1159686), [LP #1914110](https://bugs.launchpad.net/bugs/1914110)

**\[ \] Tech:** `rtcqs` new package for `ubuntustudio-audio-core` - [Debian #1158383](https://bugs.debian.org/1158383), [upstream](https://codeberg.org/rtcqs/rtcqs)

**\[ \] Tech:** `blender` Extensions add-on error - [Debian #1151174](https://bugs.debian.org/1151174), [Salsa MR !33](https://salsa.debian.org/multimedia-team/blender/-/merge_requests/33)

**\[ \] Tech:** `darktable` 5.8.0 - [Salsa MR !10](https://salsa.debian.org/debian-phototools-team/darktable/-/merge_requests/10)

**\[ \] Tech:** `inkscape` 1.4.4 - [Salsa MR !11](https://salsa.debian.org/multimedia-team/inkscape/-/merge_requests/11)

**\[ \] Tech:** `scribus` 1.6.7 - [Salsa MR !5](https://salsa.debian.org/debian/scribus/-/merge_requests/5)

**\[ \] Tech:** `obs-pipewire-audio-capture` 1.2.2 - [Salsa MR !1](https://salsa.debian.org/debian/obs-pipewire-audio-capture/-/merge_requests/1)

**\[ \] Tech:** `fmit` 1.4.7 - [Salsa MR !2](https://salsa.debian.org/debian/fmit/-/merge_requests/2)

**\[ \] Tech:** `pdfarranger` 1.14.0 - [Salsa MR !3](https://salsa.debian.org/python-team/packages/pdfarranger/-/merge_requests/3)

**\[ \] Tech:** `picplanner` 0.5.4 - [Salsa MR !2](https://salsa.debian.org/debian/picplanner/-/merge_requests/2)

**\[ \] Tech:** `photocollage` 1.5.0 - [Salsa MR !2](https://salsa.debian.org/debian/photocollage/-/merge_requests/2)

**\[ \] Tech:** `idjc` 0.9.12 - [Salsa MR !2](https://salsa.debian.org/multimedia-team/idjc/-/merge_requests/2)

### Seeds & ISO

**\[ \] Creative:** Flag abandoned or broken apps in the current seed and decide on remaining third-party snap `gtk-theme-orchis`

**\[ \] Tech:** Drop leftover `core24` snaps from `tenacious` seed once `firefox` settles on `core26`

**\[ \] Tech:** Monitor `update_excuses` for FTBFS / autopkgtest blockers and test Snapshot 3 (2027-01-28) on [Test Observer](https://tests.ubuntu.com)

## Upcoming Milestones

### 2027-02-18 - Ubuntu Studio 26.04.2 LTS Point Release

**\[ \] Joint:** Test 26.04.2 RC ISO on [Test Observer](https://tests.ubuntu.com) (one week before 27.04 Feature Freeze), verify landed 26.04 SRUs, and update `ubuntustudio.org/download/` links ([26.04 schedule](https://documentation.ubuntu.com/release-notes/26.04/schedule/))

### 2027-02-25 to 2027-03-18 - UI Freeze

**\[ \] Creative:** Update wallpaper with the 27.04 mascot and review installer slides

**\[ \] Tech:** Package updated artwork into `ubuntustudio-look` and fix outdated installer slides in `ubuntustudio-live-settings`

**\[ \] Tech:** Refresh `ubuntustudio-meta` after Debian Import Freeze

### 2027-03-29 to 2027-04-01 - Beta Freeze / Beta Release

**\[ \] Creative:** Onboard testers with access to team channels

**\[ \] Joint:** Test Beta ISO (UEFI install, 26.10 -\> 27.04 upgrade, creative workflows) on [Test Observer](https://tests.ubuntu.com) and fix release blockers

### 2027-04-08 (Kernel Freeze) -\> 2027-04-15 (RC) -\> 2027-04-22 (Release)

**\[ \] Tech:** Critical bug fixes only, pull final package versions from ISO manifest, and test RC ISO on [Test Observer](https://tests.ubuntu.com)

**\[ \] Creative:** Finalize 27.04 Release Notes and sign off on RC in `#flavors:ubuntu.com`

### April 2027 - Ubuntu Studio 24.04 LTS End of Life

**\[ \] Joint:** Publish 24.04 LTS to 26.04 LTS upgrade guide on `ubuntustudio.org/help/` and end-of-life news notice ahead of EOL

## Website & Documentation (ubuntustudio.org)

**\[ \] Creative:** Review website content (workflows section / blog series)

**\[ \] Joint:** Add release version tags/badges to `ubuntustudio.org/help/` pages

**\[ \] Tech:** Switch `www.ubuntustudio.org` DNS to `ubuntustudio-official.github.io` once Canonical IS completes the ticket

## References

- [Official Ubuntu 27.04 (Tenacious T-Rex) Release Schedule](https://documentation.ubuntu.com/release-notes/27.04/schedule/)
- [Ubuntu Discourse: Ubuntu Studio 27.04 (tenacious) roadmap discussion](https://discourse.ubuntu.com/t/ubuntu-studio-27-04-tenacious-roadmap-discussion/93266)
- [Ubuntu Studio Access & Resources](/get-involved/development/access/)
- [Ubuntu Studio 27.04 Highlights](/get-involved/development/highlights/)
- [Ubuntu Studio ISO Testing Guide](/get-involved/development/testing/)
- [Ubuntu Test Observer (ISO verification)](https://tests.ubuntu.com)
