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

Working roadmap for the Ubuntu Studio 27.04 (tenacious) release cycle, focused on stability, seed/package maintenance, and team transition (larger application changes are planned for 27.10).

## Distribution (Ubuntu Studio 27.04)

### 2026-12-17 - Snapshot 2

- [x] **Tech:** Fix failing tenacious daily ISO (`core26` / `gnome-core26` / `mesa-2604`, [MP #517904](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/517904) - restored green daily builds)
- [x] **Tech:** Verify 20261215 ISO install and log Pass on [Test Observer](https://tests.ubuntu.com/#/images/42771)

### 2026-12-17 to 2026-12-31 - Post-Snapshot 2 Cleanup

- [x] **Tech:** Clean up tenacious seeds ([MP #518617](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518617) merged - removed typos, dead and transitional packages)
- [x] **Tech:** Rebuild `ubuntustudio-meta` (27.04.3) against updated tenacious seeds ([LP #2193391](https://bugs.launchpad.net/bugs/2193391) - keeps metapackages in sync with cleaned seeds)
- [x] **Tech:** Verify 20261219 tenacious ISO clean install and creative apps on [Test Observer](https://tests.ubuntu.com)
- [x] **Tech:** Fix `cpupower-gui` Balanced CPU frequency lock in 27.04 ([LP #2178313](https://bugs.launchpad.net/bugs/2178313) - stops CPU from getting stuck at low frequency; `1.0.0-6ubuntu5` landed in `tenacious`)
- [ ] **Tech:** Land `cpupower-gui` SRUs for 26.10 and 26.04 LTS ([LP #2178313](https://bugs.launchpad.net/bugs/2178313) - `1.0.0-6ubuntu4.1` and `1.0.0-6ubuntu0.26.04.4` uploaded to Unapproved queue, awaiting SRU review)
- [x] **Tech:** Sync `cpupower-gui` 1.0.2 from Debian ([Debian #1158327](https://bugs.debian.org/1158327), [LP #2194084](https://bugs.launchpad.net/bugs/2194084) - `1.0.2-2` synced to `tenacious`, drops Ubuntu delta)
- [ ] **Tech:** Sync `rtirq` 20240905 from Debian ([Salsa MR !3](https://salsa.debian.org/multimedia-team/rtirq/-/merge_requests/3) - green Salsa CI, [LP #1914110](https://bugs.launchpad.net/bugs/1914110) - updates real-time audio IRQ priority handling for lower latency)
- [x] **Tech:** Fix `ubuntustudio-panel-refresh` snap icon typo in `ubuntustudio-default-settings` ([LP #2193454](https://bugs.launchpad.net/bugs/2193454) - `27.04.1` uploaded to `tenacious`)
- [x] **Tech:** Fix remaining `ubuntustudio-default-settings` live/performance issues ([LP #2193456](https://bugs.launchpad.net/bugs/2193456), [LP #2193458](https://bugs.launchpad.net/bugs/2193458) - `27.04.2` uploaded to `tenacious`)
- [ ] **Tech:** Land `ubuntustudio-default-settings` GRUB lowlatency, PipeWire-JACK upgrade, and `ntsync` fixes ([LP #2194293](https://bugs.launchpad.net/bugs/2194293) - debdiffs for `27.04.3`, `26.10.10`, and `26.04.35` live-tested and submitted to `~ubuntu-sponsors`)
- [ ] **Tech:** Fix `fluidsynth.service` user unit `218/CAPABILITIES` failure under restricted userns ([LP #2175621](https://bugs.launchpad.net/bugs/2175621), [Debian #1159342](https://bugs.debian.org/1159342), [PR #1973](https://github.com/FluidSynth/fluidsynth/pull/1973) merged upstream - debdiffs for `27.04`, `26.10`, and `26.04 LTS` live-tested and submitted to `~ubuntu-sponsors`)
- [ ] **Tech:** Fix `blender` Extensions add-on error ([Debian #1151174](https://bugs.debian.org/1151174), [Salsa MR !33](https://salsa.debian.org/multimedia-team/blender/-/merge_requests/33) - fixes Extensions tab failing to load out of the box, found in 27.04 testing)
- [x] **Tech:** Sync `shotcut` 26.11.15 from Debian ([LP #2194087](https://bugs.launchpad.net/bugs/2194087), [LP #2194288](https://bugs.launchpad.net/bugs/2194288) - `patchelf` fix for [LP #2060779](https://bugs.launchpad.net/bugs/2060779) accepted in Debian `26.11.15+ds-2` closing [Debian #1159006](https://bugs.debian.org/1159006); synced to `tenacious` dropping the Ubuntu delta)
- [ ] **Tech:** Update `inkscape` to 1.4.4 in Debian for 27.04 auto-sync ([Salsa MR !11](https://salsa.debian.org/multimedia-team/inkscape/-/merge_requests/11) opened, built against `poppler 26.11` and `gcc 16`; zero Ubuntu delta)
- [ ] **Tech:** Update `darktable` to 5.8.0 in Debian for 27.04 auto-sync and 26.04 LTS backport ([Salsa MR !10](https://salsa.debian.org/debian-phototools-team/darktable/-/merge_requests/10) updated to 5.8.0+ds, builds on sid and resolute; zero Ubuntu delta)
- [ ] **Tech:** Update `scribus` to 1.6.7 in Debian for 27.04 auto-sync ([Salsa MR !5](https://salsa.debian.org/debian/scribus/-/merge_requests/5) opened, built against `poppler 26.11` and `gcc 16`; zero Ubuntu delta)
- [ ] **Tech:** Update `obs-pipewire-audio-capture` to 1.2.2 in Debian for 27.04 auto-sync ([Salsa MR !1](https://salsa.debian.org/debian/obs-pipewire-audio-capture/-/merge_requests/1); zero Ubuntu delta)
- [ ] **Tech:** Update `fmit` to 1.4.7 in Debian for 27.04 auto-sync ([Salsa MR !2](https://salsa.debian.org/debian/fmit/-/merge_requests/2); zero Ubuntu delta)
- [ ] **Tech:** Update `pdfarranger` to 1.14.0 in Debian for 27.04 auto-sync ([Salsa MR !3](https://salsa.debian.org/python-team/packages/pdfarranger/-/merge_requests/3); zero Ubuntu delta)
- [ ] **Tech:** Update `picplanner` to 0.5.4 in Debian for 27.04 auto-sync ([Salsa MR !2](https://salsa.debian.org/debian/picplanner/-/merge_requests/2); zero Ubuntu delta)
- [ ] **Tech:** Update `photocollage` to 1.5.0 in Debian for 27.04 auto-sync ([Salsa MR !2](https://salsa.debian.org/debian/photocollage/-/merge_requests/2); zero Ubuntu delta)
- [ ] **Tech:** Update `idjc` to 0.9.12 in Debian for 27.04 auto-sync ([Salsa MR !2](https://salsa.debian.org/multimedia-team/idjc/-/merge_requests/2); zero Ubuntu delta)

### 2027-01-01 to 2027-02-25 - Feature Freeze / Debian Import Freeze

- [ ] **Creative:** Flag abandoned or broken apps in the current seed
- [ ] **Creative:** Decide on remaining third-party snap in the seed (`gtk-theme-orchis`; `freeshow` dropped in [MP #518650](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518650) because it broke `core26` ISO builds)
- [ ] **Tech:** Add [`rtcqs`](https://codeberg.org/rtcqs/rtcqs) audio diagnostics tool to `ubuntustudio-audio-core` ([Debian #1158383](https://bugs.debian.org/1158383) - lets users check real-time audio readiness in one command)
- [x] **Tech:** Load the in-tree `ntsync` kernel module in `ubuntustudio-performance-tweaks` (`ubuntustudio-ntsync.conf` - included in `ubuntustudio-default-settings 27.04.3`, [LP #2194293](https://bugs.launchpad.net/bugs/2194293); `/dev/ntsync` already gets `0666` on 27.04 kernel 7.3)
- [ ] **Tech:** Drop leftover `core24` snaps from tenacious seed once `firefox` settles on `core26` (reduces ISO size and removes duplicate runtime)
- [ ] **Tech:** Land `ubuntustudio-installer` 3.0.0 in `tenacious` (redesigned Qt 6 / GTK 4 Installer and Audio Configuration; `3.0.0~ppa2` test builds published in [`ppa:ubuntustudio-dev/ubuntustudio-installer`](https://launchpad.net/~ubuntustudio-dev/+archive/ubuntu/ubuntustudio-installer) for 24.04 LTS, 26.04 LTS, and 27.04 Dev with Call for Testing on [Discourse #93714](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714) and [ubuntustudio.org](https://www.ubuntustudio.org/2026/12/call-for-testing-installer-and-audio-config-3-0/))
- [ ] **Tech:** Maintain curated 26.04 LTS (`resolute-backports`) creative-app backports via [`ppa:ubuntustudio-ppa/backports-staging`](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging) (`darktable 5.8.0` and `obs-studio 33.0.3` built and verified in staging; queue includes `ardour`, `audacity`, `gimp`, `lsp-plugins`, and `shotcut`)
- [ ] **Tech:** Monitor `update_excuses` for FTBFS / autopkgtest blockers (keep packages migrating cleanly into 27.04)
- [ ] **Tech:** Test Snapshot 3 (2027-01-28) on [Test Observer](https://tests.ubuntu.com)

### 2027-02-25 to 2027-03-18 - UI Freeze

- [ ] **Creative:** Update current wallpaper with the 27.04 mascot
- [ ] **Creative:** Review installer slides
- [ ] **Tech:** Package updated artwork into `ubuntustudio-look`
- [ ] **Tech:** Refresh `ubuntustudio-meta` after Debian Import Freeze

### 2027-03-29 to 2027-04-01 - Beta Freeze / Beta Release

- [ ] **Creative:** Onboard testers with access to team channels
- [ ] **Joint:** Test Beta ISO (UEFI install, 26.10 -\> 27.04 upgrade, creative workflows) on [Test Observer](https://tests.ubuntu.com)
- [ ] **Joint:** Review bugs together and fix release blockers

### 2027-04-08 (Kernel Freeze) -\> 2027-04-15 (RC) -\> 2027-04-22 (Release)

- [ ] **Tech:** Critical bug fixes only
- [ ] **Tech:** Pull final package versions from ISO manifest
- [ ] **Tech:** Test RC ISO on [Test Observer](https://tests.ubuntu.com)
- [ ] **Creative:** Draft 27.04 Release Notes as we go
- [ ] **Creative:** Sign off on RC in `#flavors:ubuntu.com`

## Website & Documentation (ubuntustudio.org)

- [x] **Joint:** Launch redesigned official website at [ubuntustudio.org](https://www.ubuntustudio.org/) (Hugo static site, updated Help/FAQ and Development pages)
- [x] **Tech:** Audit and update [`/help/audio-configuration/`](https://www.ubuntustudio.org/help/audio-configuration/) and [`/help/ubuntu-studio-installer/`](https://www.ubuntustudio.org/help/ubuntu-studio-installer/) against 26.04 LTS and 27.04 packages with fresh Qt 6 screenshots
- [x] **Tech:** Publish [`/help/backports/`](https://www.ubuntustudio.org/help/backports/) and [`/help/test-new-versions/`](https://www.ubuntustudio.org/help/test-new-versions/) guides for 26.04 LTS users and PPA testers
- [ ] **Creative:** Review website content (workflows section / blog series)
- [ ] **Tech:** Write Windows audio plugins guide (`vstenv` / `vstbridge` / `yabridge` + troubleshooting from [Discourse #93543](https://discourse.ubuntu.com/t/running-windows-audio-plugins-yabridge-vstbridge-on-ubuntu-studio/93543)) for `ubuntustudio.org/help/`
- [ ] **Joint:** Add release version tags/badges to `ubuntustudio.org/help/` pages (extending the wiki release-tagging idea so users and maintainers can see which Ubuntu Studio release each guide covers)
- [ ] **Tech:** Set up staging/preview workflow for `ubuntustudio.org` website edits

### Ongoing

- Website, documentation, and social media maintenance
- Onboarding new contributors and testers

### References

- [Official Ubuntu 27.04 (Tenacious T-Rex) Release Schedule](https://documentation.ubuntu.com/release-notes/27.04/schedule/)
- [Ubuntu Discourse: Ubuntu Studio 27.04 (tenacious) roadmap discussion](https://discourse.ubuntu.com/t/ubuntu-studio-27-04-tenacious-roadmap-discussion/93266)
- [Ubuntu Studio Access & Resources](/get-involved/development/access/)
- [Ubuntu Studio 27.04 Highlights](/get-involved/development/highlights/)
- [Ubuntu Studio ISO Testing Guide](/get-involved/development/testing/)
- [Ubuntu Test Observer (ISO verification)](https://tests.ubuntu.com)
