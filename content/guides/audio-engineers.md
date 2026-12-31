---
title: "Ubuntu Studio for Audio Engineers"
url: "/ubuntu-studio-for-audio-engineers/"
nav_active: "Features"
summary: "Record, edit, mix, and master with Ardour and other free tools on a system set up for low-latency audio."
---

{{< image src="audio-engineers-hero-6c7d0045a6.jpg" alt="A modern music studio featuring a curved mixing desk, two studio monitors on stands, a computer, and various audio equipment, illuminated by LED lighting." width=1024 align="center" caption=`*Photo: Dayron Villaverde, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Recording_studio_console_for_DAW_work_(2016-03-23_15.01.29_by_DayronV_@pixabay_1290087).jpg)*` >}}

Audio engineering is about precision: clean signal paths, accurate monitoring, reliable timing, and the freedom to build a workflow that fits the job. Ubuntu Studio is configured for exactly that, with a low-latency PipeWire audio system that is JACK-compatible, a real-time-ready kernel setup, and a deep toolbox of recording, mixing, mastering, and measurement software.

## Record, edit, and mix

- **Ardour** – a professional DAW with unlimited tracks and buses, flexible routing, automation, plugin delay compensation, and surround-capable mixing.
- **Qtractor** – an audio and MIDI multitrack sequencer with a streamlined interface.
- **Audacity** – fast destructive editing, noise reduction, restoration, and batch work.
- **JACK Mixer and Meterbridge** – JACK-based mixing and metering utilities for monitoring and testing.
- **Kid3** – edit tags and metadata for finished masters and releases.

## Process and master with plugins

The audio plugin workflow installs one of the largest collections of open-source effects and tools available, in LV2, LADSPA, and DSSI formats:

- **Dynamics:** compressors, limiters, gates, and expanders from the Linux Studio Plugins (LSP), x42, ZAM, ABGate, and Steve Harris (SWH) collections.
- **Equalization:** EQ10Q, the FIL plugins, and x42 and LSP parametric equalizers.
- **Reverb and space:** Dragonfly Reverb, Zita-Rev1, Rev plugins, and JConvolver for convolution reverb with your own impulse responses.
- **Pitch and time:** Rubber Band, Autotalent, and Zita-AT1 for pitch correction and time-stretch.
- **Spatial:** AMB plugins for Ambisonics, and Zita-LRX crossover filters for multi-band work.
- **Analysis and metering:** the x42 meters and analyzers, including EBU R128 loudness, phase and correlation, and spectrum tools.
- **Channel strip and utility tools:** Zita-Mu1 for stereo monitoring control, plus the CAPS, TAP, MDA, and CMT collections.
- **Plugin hosting:** **Carla** hosts LV2, LADSPA, DSSI, VST, and other plugin formats in a rack or patchbay and can run them as standalone JACK applications.

## Routing and signal flow

- **PipeWire and JACK** – a unified audio engine that supports both desktop audio and professional low-latency routing at the same time.
- **Patchance, Helvum, and QjackCtl** – see and re-route every audio and MIDI connection graphically.
- **Ray Session** – save and recall whole sessions made up of multiple applications and their connections.
- **A2jmidid, Zita-ajbridge, and QMidiNet** – bridge ALSA MIDI to JACK, use additional sound cards as extra channels, and send MIDI over the network.
- **JackTrip** – high-quality, low-latency audio between remote locations for network performance and remote sessions.

## Hardware support

- **Sound settings and the pw widget** – choose your interface from the speaker icon in the system tray, and set the buffer size and sample rate in the **pw** widget next to it.
- **Ubuntu Studio Audio Configuration** – low-latency options for the system and for JACK apps, with support for FireWire devices through **FFADO**.
- **ALSA tools and mixers** – QasMixer, QasHctl, and QasConfig expose every control of your interface.
- **Scarlett GUI** – full control of Focusrite Scarlett and Clarett interfaces. It comes with Ubuntu Studio 26.10. On 26.04 LTS, install it with `sudo apt install alsa-scarlett-gui`.
- **rtirq** – gives the interrupts for your audio hardware real-time priority for the lowest dependable latency.
- **MCPdisp** – a Mackie Control Protocol display for control surfaces.

## Synchronize with picture and other systems

- **xjadeo** – a video player that syncs to JACK transport, to score or sound-design against picture.
- **Ableton Link utilities** – keep tempo in sync between networked applications and devices.

{{< image src="audio-engineers-2-1536x1024-d9dbb2d161.jpg" alt="A monochrome image of a recording studio featuring a large audio mixing console, various speakers, and soundproofing panels on the walls. There is a studio chair in front of the console, and cables are visible around the equipment." width=1024 align="center" caption=`*Photo: DomenicoDiTommaso, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Control_Room_@Southern_Recording_Club.jpg)*` >}}

## Why engineers choose Ubuntu Studio

- **Stability.** LTS releases are supported for three years, so a studio system can stay put while the work gets done.
- **Control.** Every connection, buffer, and plugin is visible, scriptable, and under your control.
- **No licensing overhead.** Install the whole workflow on every machine in the facility without a license server or a subscription.
- **Open formats.** Your sessions and files are in open, documented formats you can keep for decades.

## Get started

1.  [Download Ubuntu Studio](/download/) or add the audio workflow to an existing Ubuntu install with the **Ubuntu Studio Installer**.
2.  Click the speaker icon in the system tray and choose your audio interface. Then set the buffer size in the **pw** widget next to it.
3.  Launch Ardour and open your first session.

*See also: [Recording Studios](/ubuntu-studio-for-recording-studios/) · [Musicians](/ubuntu-studio-for-musicians/) · [Houses of Worship](/ubuntu-studio-for-houses-of-worship/)*

{{< try-live-bar >}}
