---
# Copied from the Ubuntu Wiki by scripts/sync_wiki.py. Edit the wiki page, not this file.
title: "27.04 Highlights"
linkTitle: "27.04 Highlights"
url: "/get-involved/development/highlights/"
weight: 30
summary: "What is changing in the next release."
wiki: "Ubuntu_Studio/dev/27.04-highlights"
wiki_edited: "2026-12-20"
---

Working scratchpad for collecting notable changes during the Ubuntu Studio 27.04 (Tenacious T-Rex) cycle. Items gathered here will be used to draft the final [Ubuntu Studio 27.04 Release Notes](https://wiki.ubuntu.com/Ubuntu_Studio/27.04) before Release Candidate.

Both technical and creative contributors can add notable updates as they land. Versions below reflect the `tenacious` archive as of **2026-12-18** (Snapshot 2) and will be refreshed from the final ISO manifest before RC.

## Key Component & Application Versions

| Area | Component / Package | Version (2026-12-18) | Notes |
|---|---|---|---|
| Core | Linux kernel | 7.3 | Current in `tenacious` |
| Desktop | KDE Plasma | 6.7.5 | Wayland default |
| Desktop | KDE Frameworks | 6.30.0 | |
| Desktop | Qt | 6.11.2 | |
| Desktop | Snap bases | `core26` / `gnome-core26` / `mesa-2604` | Landed for Snapshot 2 ([MP #517904](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/517904)) |
| Audio | PipeWire | 1.6.11 | |
| Audio | WirePlumber | 0.5.19 | |
| Audio | Ardour | 9.10.0 | |
| Audio | Audacity | 4.0.2 | |
| Audio | Carla | 2.5.10 | |
| Audio | qpwgraph | 1.0.4 | |
| Audio | Hydrogen | 1.2.7 | |
| Audio | LMMS | 1.2.2 | |
| Audio | LSP Plugins | 1.2.37 | |
| Audio | Calf Studio Gear (`calf-plugins`) | 0.90.9 | GTK 2 dependency dropped |
| Audio | `ubuntustudio-installer` | 2.2.5 | |
| Video | OBS Studio | 33.0.3 | |
| Video | Kdenlive | 26.08.3 | |
| Video / 3D | Blender | 5.2.3 | |
| Graphics | GIMP | 3.2.8 | |
| Graphics | Krita | 6.0.5 | |
| Graphics | Inkscape | 1.4.3 | |
| Graphics | MyPaint | 2.0.1 | |
| Photography | darktable | 5.4.1 | |
| Photography | digiKam | 9.1.0 | |
| Publishing | Scribus | 1.6.6 | |
| Publishing | MuseScore 3 | 3.2.3 | |

## Artwork & Creative

- 27.04 mascot wallpaper & installer slides: *(planned for UI Freeze)*

## Packaging & Seeds

- Seed cleanup for `tenacious` ([MP #518617](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518617), merged): removed unavailable entries, updated transitional packages to their real targets, and restored `fcitx5-frontend-gtk4`, `fonts-gemunu-libre`, `libqca-qt6-plugins`, and `broadcom-sta-dkms`.
- Dropped `snap:freeshow` from seeded snaps ([MP #518650](https://code.launchpad.net/~steelf/ubuntu-seeds/+git/ubuntustudio/+merge/518650); users who need it can still install it directly via snap/deb/AppImage).
- Rebuilt `ubuntustudio-meta` 27.04.3 against cleaned `tenacious` seeds ([LP #2193391](https://bugs.launchpad.net/bugs/2193391)).
- Fixed `cpupower-gui` Balanced profile CPU frequency lock on passive/acpi-cpufreq systems ([LP #2178313](https://bugs.launchpad.net/bugs/2178313), `1.0.0-6ubuntu5`).

## Known Issues

- **`cpupower-gui` on 26.04 LTS / 26.10** ([LP #2178313](https://bugs.launchpad.net/bugs/2178313)): Fixed in 27.04 (`1.0.0-6ubuntu5`); SRU updates for 26.10 and 26.04 LTS are pending. Workaround on 26.04/26.10: switch to the Performance profile in `cpupower-gui`.
