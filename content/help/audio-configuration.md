---
title: "Ubuntu Studio Audio Configuration"
aliases:
  - /audio-configuration/
  - /help/content/support/UbuntuStudio--AudioConfiguration/
  - /help/content/handbook/UbuntuStudio--ProAudioIntro/
  - /help/content/tips/05-audio/
  - /help/content/handbook/ubuntustudio-proaudiointro/
topic: "Audio"
weight: 10
summary: "How PipeWire works, which audio interfaces work, and how to fix clicks and crackling."
---

Ubuntu Studio uses **PipeWire** to handle both everyday desktop sound and low-latency studio recording automatically. Most audio hardware works right away without extra setup.

If you record live instruments, want lower delay (latency), or hear clicks and crackling, use the built-in **Ubuntu Studio Audio Configuration** app from the application menu.

{{< cards >}}

{{< card title="Which audio interfaces work?" >}}
Any **USB Class-Compliant** audio interface works plug-and-play in Ubuntu Studio with no extra drivers needed (for example: Focusrite Scarlett, Behringer UMC, PreSonus AudioBox, Audient, Steinberg UR, and most modern USB microphones).

Interfaces that require proprietary Windows/macOS mixer apps for basic routing may have limited controls on Linux.
{{< /card >}}

{{< card title="Hearing clicks, pops, or crackling?" >}}
- Open **Ubuntu Studio Audio Configuration** and increase the buffer size (e.g. from `128` to `256` or `512`) when mixing or playing back heavy projects.
- Plug your audio interface directly into a motherboard USB port instead of an unpowered hub.
- Switch your power profile to **Performance** while recording.
- Avoid running low-latency audio inside a virtual machine.
{{< /card >}}

{{< /cards >}}

## Using Ubuntu Studio Audio Configuration

Open **Ubuntu Studio Audio Configuration** from the menu. Changes apply system-wide and ask for your administrator password.

{{< media-text src="Screenshot_20240429_125644-65b453123a.png" alt="Ubuntu Studio Audio Configuration main window" >}}
- **Configure Current Audio Configuration:** Adjust audio buffer size and sample rate (lower buffer = less delay for live recording; higher buffer = fewer clicks during mixing).
- **Change Kernel Boot Parameters:** Turn low-latency kernel options on or off (Ubuntu Studio 24.10 and newer).
- **START / STOP Dummy Audio Device:** Create a virtual audio device for routing when no physical interface is connected.
- **DISABLE / ENABLE PipeWire-JACK:** Only needed if you want to switch to legacy native JACK via QjackCtl.
{{< /media-text >}}

## Advanced: PipeWire Quantum & Kernel Boot Parameters

{{< media-text side="right" src="Screenshot_20240429_130216-f7f1c25152.png" alt="PipeWire Quantum configuration dialog" >}}
**PipeWire Quantum / Sample Rate:** Enter values in the format shown in the prompt, or leave blank to restore defaults. Not all audio interfaces support every sample rate.
{{< /media-text >}}

{{< media-text src="Screenshot_20241010_181100-96e1194f32.png" alt="Kernel boot parameters configuration dialog" >}}
**Kernel boot parameters (24.10 and newer):** Ubuntu Studio uses the Ubuntu Generic kernel with low-latency boot parameters enabled by default (<kbd>preempt=full</kbd> and <kbd>threadirqs</kbd>), replacing the older separate low-latency kernel.
{{< /media-text >}}

{{< callout >}}
**Legacy 24.04 LTS note:** Switching back to PulseAudio/JACK via Studio Controls is deprecated and unsupported on 24.04 LTS, and removed in 24.10 and newer releases.
{{< /callout >}}

{{< next-bar
  label="Still stuck?"
  title="Ask the community or return to the setup guide"
  text="Post your audio interface model and Ubuntu Studio version on Ubuntu Discourse for fast help."
  primary_label="Help & Support" primary_url="help/"
  secondary_label="Back to Getting Started" secondary_url="help/getting-started/" >}}
