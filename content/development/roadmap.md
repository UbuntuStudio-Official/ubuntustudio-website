---
# Copied from the Ubuntu Wiki by scripts/sync_wiki.py. Edit the wiki page, not this file.
title: "Roadmap"
linkTitle: "Roadmap"
url: "/get-involved/development/roadmap/"
weight: 30
summary: "Dates and tasks for the next release."
wiki: "Ubuntu_Studio/dev/roadmap"
wiki_edited: "2026-12-29"
---

## Ubuntu Studio 27.04 (Tenacious T-Rex) Roadmap

Working roadmap for the Ubuntu Studio 27.04 (tenacious) release cycle, focused on stability, package maintenance, 26.04 LTS backports, and team transition.

## Completed (December 2026)

- [x] **Tech:** Restored green 27.04 daily ISOs (`core26` / `gnome-core26` / `mesa-2604`, [MP #517904](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/517904)) and verified 20261215 / 20261219 ISOs on [Test Observer](https://tests.ubuntu.com)
- [x] **Tech:** Cleaned `tenacious` seeds ([MP #518617](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518617)), dropped broken `snap:freeshow` ([MP #518650](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518650)), and rebuilt `ubuntustudio-meta` 27.04.3 ([LP #2193391](https://bugs.launchpad.net/bugs/2193391))
- [x] **Tech:** Fixed `cpupower-gui` Balanced CPU frequency lock in 27.04 ([LP #2178313](https://bugs.launchpad.net/bugs/2178313)) and synced `1.0.2-2` from Debian ([Debian #1158327](https://bugs.debian.org/1158327), [LP #2194084](https://bugs.launchpad.net/bugs/2194084), zero Ubuntu delta)
- [x] **Tech:** Synced `shotcut` 26.11.15+ds-2 from Debian ([Debian #1159006](https://bugs.debian.org/1159006), [LP #2194288](https://bugs.launchpad.net/bugs/2194288), zero Ubuntu delta)
- [x] **Tech:** Landed `ubuntustudio-default-settings` `27.04.1` and `27.04.2` ([LP #2193454](https://bugs.launchpad.net/bugs/2193454), [LP #2193456](https://bugs.launchpad.net/bugs/2193456), [LP #2193458](https://bugs.launchpad.net/bugs/2193458))
- [x] **Joint:** Relaunched [ubuntustudio.org](https://www.ubuntustudio.org/) on Hugo and published updated [Audio Configuration](https://www.ubuntustudio.org/help/audio-configuration/), [Installer](https://www.ubuntustudio.org/help/ubuntu-studio-installer/), [Backports](https://www.ubuntustudio.org/help/backports/), and [Testing PPA](https://www.ubuntustudio.org/help/test-new-versions/) guides

## Active: Before Feature & Debian Import Freeze (2027-02-25)

### Ubuntu Studio Packages & 26.04 LTS Backports

- [ ] **Tech:** Land `ubuntustudio-installer` 3.0.0 in `tenacious` - redesigned Qt 6 / GTK 4 Installer and Audio Configuration; `3.0.0~ppa2` live in [testing PPA](https://launchpad.net/~ubuntustudio-dev/+archive/ubuntu/ubuntustudio-installer) for 24.04, 26.04, and 27.04 ([Discourse #93714](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714), [news post](https://www.ubuntustudio.org/2026/12/call-for-testing-installer-and-audio-config-3-0/))
- [ ] **Tech:** Land `ubuntustudio-default-settings` fixes (GRUB lowlatency, PipeWire-JACK upgrade, `ntsync` auto-load) - [LP #2194293](https://bugs.launchpad.net/bugs/2194293) debdiffs for `27.04.3`, `26.10.10`, and `26.04.35` awaiting `~ubuntu-sponsors`
- [ ] **Tech:** Maintain 26.04 LTS backports via [`backports-staging`](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging) -\> `resolute-backports` - `darktable 5.8.0`, `obs-studio 33.0.3`, `lsp-plugins 1.2.38`, and `audacity 4.0.2` uploaded; next: `krita 6.0.5`, `gimp 3.2.8`, `shotcut 26.11.15` ([Discourse #93724](https://discourse.ubuntu.com/t/26-04-lts-backports-megathread/93724))
- [ ] **Tech:** Finish `cpupower-gui` fixes - 26.10 / 26.04 LTS SRUs awaiting review ([LP #2178313](https://bugs.launchpad.net/bugs/2178313)) and `1.0.2-3` VM `cpufreq` crash fix in Debian ([PR #155](https://github.com/vagnum08/cpupower-gui/pull/155)) for 27.04 auto-sync
- [ ] **Tech:** Land `fluidsynth.service` userns fix - [LP #2175621](https://bugs.launchpad.net/bugs/2175621) / [Debian #1159342](https://bugs.debian.org/1159342) (upstream [PR #1973](https://github.com/FluidSynth/fluidsynth/pull/1973) merged; 27.04 / 26.10 / 26.04 debdiffs awaiting `~ubuntu-sponsors`)
- [ ] **Tech:** Sync `rtirq` 20240905 ([Salsa MR !3](https://salsa.debian.org/multimedia-team/rtirq/-/merge_requests/3), [LP #1914110](https://bugs.launchpad.net/bugs/1914110)) and package [`rtcqs`](https://codeberg.org/rtcqs/rtcqs) ([Debian #1158383](https://bugs.debian.org/1158383)) for `ubuntustudio-audio-core`
- [ ] **Tech:** Fix `blender` Extensions add-on error ([Debian #1151174](https://bugs.debian.org/1151174), [Salsa MR !33](https://salsa.debian.org/multimedia-team/blender/-/merge_requests/33))
- [ ] **Tech:** Track open Debian Salsa MRs for 27.04 auto-sync (zero Ubuntu delta): [darktable 5.8.0](https://salsa.debian.org/debian-phototools-team/darktable/-/merge_requests/10), [inkscape 1.4.4](https://salsa.debian.org/multimedia-team/inkscape/-/merge_requests/11), [scribus 1.6.7](https://salsa.debian.org/debian/scribus/-/merge_requests/5), [obs-pipewire-audio-capture 1.2.2](https://salsa.debian.org/debian/obs-pipewire-audio-capture/-/merge_requests/1), [fmit 1.4.7](https://salsa.debian.org/debian/fmit/-/merge_requests/2), [pdfarranger 1.14.0](https://salsa.debian.org/python-team/packages/pdfarranger/-/merge_requests/3), [picplanner 0.5.4](https://salsa.debian.org/debian/picplanner/-/merge_requests/2), [photocollage 1.5.0](https://salsa.debian.org/debian/photocollage/-/merge_requests/2), [idjc 0.9.12](https://salsa.debian.org/multimedia-team/idjc/-/merge_requests/2)

### Seeds & ISO

- [ ] **Creative:** Flag abandoned or broken apps in the current seed and decide on remaining third-party snap `gtk-theme-orchis`
- [ ] **Tech:** Drop leftover `core24` snaps from `tenacious` seed once `firefox` settles on `core26`
- [ ] **Tech:** Monitor `update_excuses` for FTBFS / autopkgtest blockers and test Snapshot 3 (2027-01-28) on [Test Observer](https://tests.ubuntu.com)

## Upcoming Milestones

### 2027-02-25 to 2027-03-18 - UI Freeze

- [ ] **Creative:** Update wallpaper with the 27.04 mascot and review installer slides
- [ ] **Tech:** Package updated artwork into `ubuntustudio-look` and fix outdated installer slides in `ubuntustudio-live-settings`
- [ ] **Tech:** Refresh `ubuntustudio-meta` after Debian Import Freeze

### 2027-03-29 to 2027-04-01 - Beta Freeze / Beta Release

- [ ] **Creative:** Onboard testers with access to team channels
- [ ] **Joint:** Test Beta ISO (UEFI install, 26.10 -\> 27.04 upgrade, creative workflows) on [Test Observer](https://tests.ubuntu.com) and fix release blockers

### 2027-04-08 (Kernel Freeze) -\> 2027-04-15 (RC) -\> 2027-04-22 (Release)

- [ ] **Tech:** Critical bug fixes only, pull final package versions from ISO manifest, and test RC ISO on [Test Observer](https://tests.ubuntu.com)
- [ ] **Creative:** Finalize 27.04 Release Notes and sign off on RC in `#flavors:ubuntu.com`

## Website & Documentation (ubuntustudio.org)

- [ ] **Creative:** Review website content (workflows section / blog series)
- [ ] **Tech:** Write Windows audio plugins guide (`vstenv` / `vstbridge` / `yabridge` from [Discourse #93543](https://discourse.ubuntu.com/t/running-windows-audio-plugins-yabridge-vstbridge-on-ubuntu-studio/93543)) for `ubuntustudio.org/help/`
- [ ] **Joint:** Add release version tags/badges to `ubuntustudio.org/help/` pages
- [ ] **Tech:** Set up staging/preview workflow for `ubuntustudio.org` website edits
- [ ] **Tech:** Switch `www.ubuntustudio.org` DNS to `ubuntustudio-official.github.io` once Canonical IS completes the ticket

## References

- [Official Ubuntu 27.04 (Tenacious T-Rex) Release Schedule](https://documentation.ubuntu.com/release-notes/27.04/schedule/)
- [Ubuntu Discourse: Ubuntu Studio 27.04 (tenacious) roadmap discussion](https://discourse.ubuntu.com/t/ubuntu-studio-27-04-tenacious-roadmap-discussion/93266)
- [Ubuntu Studio Access & Resources](/get-involved/development/access/)
- [Ubuntu Studio 27.04 Highlights](/get-involved/development/highlights/)
- [Ubuntu Studio ISO Testing Guide](/get-involved/development/testing/)
- [Ubuntu Test Observer (ISO verification)](https://tests.ubuntu.com)
