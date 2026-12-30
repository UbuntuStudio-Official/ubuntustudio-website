---
title: "Audio Configuration 3.0"
topic: "Audio"
weight: 11
summary: "What every option in Ubuntu Studio Audio Configuration 3.0 does, and when you need it."
---

Ubuntu Studio already works well for most people without any changes. Open **Ubuntu Studio Audio Configuration** if you hear clicks, want less delay or need a special setup. This page explains every option.

{{< note >}}
This page is about version 3.0, which is a test version for now. First [install the 3.0 test version](/help/install-version-3/). For the version that comes with Ubuntu, see [Ubuntu Studio Audio Configuration](/help/audio-configuration/).
{{< /note >}}

## How it works

The window has three pages: **Sound**, **Connections** and **Kernel**.

1. Change an option. You see **Will be turned on** or **Will be turned off** next to it.
2. Click **Apply** at the bottom, or **Undo** if you changed your mind. Nothing changes before you click **Apply**.
3. The app tells you if you need your password, or if you have to restart your music apps or the computer.

**Reset to recommended** at the top brings back our settings for the open page. Click **Apply** after it. So you can try things out and always go back.

## Which option do I need?

| Problem | What to do |
| --- | --- |
| I hear clicks or crackling all the time | [Make the buffer bigger](#buffer-size-and-sample-rate) |
| I play a note and hear it too late | [Make the buffer smaller](#buffer-size-and-sample-rate) |
| My audio interface clicks or starts late after silence | [Keep audio devices awake](#keep-audio-devices-awake) |
| My music has a different sample rate than my system | [Switch sample rate automatically](#switch-sample-rate-automatically) |
| I need an output that makes no sound | [Dummy audio device](#dummy-audio-device) |

## Sound

{{< image src="audio3_sound.png" alt="Sound page with the buffer size and two options" width=640 >}}

### Buffer size and sample rate

At the top, you see the settings that work right now: the buffer size, the sample rate and the delay in milliseconds.

In Ubuntu Studio, you change them in the small **pw** window in the system tray. On a desktop without it, you change them here. A small buffer means less delay, but more work for your computer. Try **256** for recording and **1024** for mixing. If you hear clicks, choose a bigger number.

{{< image src="audio_pw_widget.png" alt="PipeWire Settings above the system tray with Quantum set to 256" width=440 >}}

### Keep audio devices awake

After a few seconds without sound, the system puts your audio interface to sleep. Some USB interfaces click when they wake up, or cut off the first moment of the sound. Turn this option on if you hear that. The sound stops for a moment when you click **Apply**.

{{< image src="audio3_awake.png" alt="Sound page with Keep audio devices awake selected" width=640 >}}

### Switch sample rate automatically

Normally, everything plays at one sample rate, 48 kHz. Most CDs and many music files have 44.1 kHz, so the system converts them. With this option, the sample rate follows your music, from 44.1 to 192 kHz. It changes only when no other app is playing.

If you make music in Ardour or REAPER, leave it off and set one sample rate for your project.

## Connections

{{< image src="audio3_connections.png" alt="Connections page with the settings for JACK apps and the dummy device" width=640 >}}

### Use PipeWire for JACK apps

Leave this on. Ardour, REAPER, Carla and many other music apps use JACK, and this option connects them to the sound system. Turn it off only if you want to run the old JACK server yourself.

### More JACK options

Click **More JACK options** to see them. The recommended settings are right for almost everybody.

{{< image src="audio3_jack.png" alt="Connections page with the list of JACK options" width=640 >}}

| Option | What it does |
| --- | --- |
| Show monitor ports | Apps can record what you hear |
| Keep monitor and input ports together | Both show under one device name |
| Show MIDI devices | Your MIDI keyboard shows up in JACK apps |
| Short device names | The names are easier to read in apps such as qpwgraph |

**Automatic JACK port connections** controls if apps can connect themselves. With **Allow**, they can, and this is the default. The other choices are for people who make all connections by hand.

After a change, restart your music apps.

### Dummy audio device

This is an audio device without sound. You can send sound from one app to another through it, or use it when no real device is connected.

- **Enable Dummy Device now** turns it on.
- **Start Dummy Device on login** turns it on each time you sign in.

### FireWire

You see this part only if your computer has a FireWire port. It is for older FireWire audio interfaces. Connect the interface, turn it on and click **Set up FireWire device**. Then choose the device, the buffer size and the sample rate, and click **Save FireWire setup**. You need your password. We could not test this part, because we do not have a FireWire interface.

## Kernel

{{< image src="audio3_kernel.png" alt="Kernel page with four options, the first three are on" width=640 >}}

These options change how your computer divides its time between tasks, so that sound comes first. The first three are on in Ubuntu Studio. Leave them on.

| Option | What it does |
| --- | --- |
| Faster response | Other work can be stopped sooner when sound needs attention |
| Handle devices in separate threads | Can reduce clicks and gaps |
| Move kernel cleanup work away | Keeps background work away from sound |
| Fewer timer interruptions | Off by default. Try it only if the first three are not enough |

You need your password and a restart after a change.

## A message about your user account

If you see a message at the top that your user account is not fully configured for low-latency audio, click **Fix it** and type your password. Then log out and log in again. Without this, music apps cannot get priority over other apps.

## Go back to the old version

See [Go back to the normal version](/help/install-version-3/#go-back-to-the-normal-version). Before that, click **Reset to recommended** and **Apply** on the **Sound** page, because the old version cannot turn these options off.

## Need help?

Tell us the name of your audio interface, your version of Ubuntu and what you see. Ask in the [testing topic on Ubuntu Discourse](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com).
