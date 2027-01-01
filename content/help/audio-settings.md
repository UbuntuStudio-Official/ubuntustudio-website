---
title: "Sound Settings in Audio Configuration 3.0"
linkTitle: "Sound Settings (Audio Configuration 3.0)"
aliases:
  - /help/audio-configuration-3/
topic: "Installer and Audio Configuration 3.0 (testing)"
weight: 30
summary: "What every option in Ubuntu Studio Audio Configuration 3.0 does, and when you need it."
---

**Ubuntu Studio Audio Configuration** changes the settings for low-latency sound. Low latency means that you hear a note almost at the same moment you play it.

- **On Ubuntu, Kubuntu and other flavors**, do the [first setup](#first-setup-on-ubuntu) once. It takes a few minutes and one restart.
- **On Ubuntu Studio**, most of it is already done. You only [turn on the new audio options](#performance), which takes a minute.

We took the pictures on Ubuntu 26.04 LTS. On Ubuntu Studio and Kubuntu, the window has other colors, but the pages and options are the same.

{{< note >}}
This page is about version 3.0, which is a test version for now. First [install the test version](/help/test-our-apps/). For the version that comes with Ubuntu, see [Ubuntu Studio Audio Configuration](/help/audio-configuration/).
{{< /note >}}

## Open the app

Press the **Super** key (the one with the Windows logo on most keyboards), type `audio conf` and click **Ubuntu Studio Audio Configuration**. On Ubuntu Studio, it is also in the application menu.

{{< image src="audio3_search.png" alt="Search in Ubuntu with the Ubuntu Studio Audio Configuration icon" width=640 >}}

## First setup on Ubuntu

Skip this part if you use Ubuntu Studio.

### 1. Let music apps go first

Ubuntu treats all apps the same. Music apps need to go first, or you hear clicks when the computer is busy. When your user account is not ready for this, you see a message at the top of the window.

1. Click **Fix it** and type your password.

   {{< image src="audio3_fix.png" alt="Message about the user account at the top, with the button Fix it" width=640 >}}

2. The message changes to **Audio permissions are set up**. You do not have to restart now. Do the next step first and restart once at the end.

   {{< image src="audio3_fixed.png" alt="Message Audio permissions are set up, restart your computer to finish" width=640 >}}

### 2. Turn on the performance options

1. Open **Performance**. On Ubuntu, everything here is off.

   {{< image src="audio3_performance_off.png" alt="Performance page on Ubuntu with all options off" width=640 >}}

2. Click **Reset to recommended**. It selects all the options that we recommend for music.

   {{< image src="audio3_performance_changes.png" alt="Performance page with the text Will be turned on next to six options" width=640 >}}

3. Click **Apply**. If you see a password window, type your password.

4. Save your work in other apps and click **Restart now**.

   {{< image src="audio3_restart.png" alt="All done, with the button Restart now" width=640 >}}

5. Open the app again after the restart. The options should be on, and there is no message at the top.

   {{< image src="audio3_performance.png" alt="Performance page with all recommended options on" width=640 >}}

Now choose your [buffer size](#buffer-size-and-sample-rate), and you are ready to make music. If you use Ardour, also change [one setting in Ardour](#ardour).

## How it works

The window has three pages: **Sound**, **Connections** and **Performance**. Under the title of each page, **Learn more** opens this guide in your browser.

1. Change an option. You see **Will be turned on** or **Will be turned off** next to it.
2. Click **Apply** at the bottom, or **Undo** if you changed your mind. Nothing changes before you click **Apply**.
3. The app tells you if you need your password, or if you have to restart your music apps or the computer.

**Reset to recommended** at the top brings back our settings for the open page. Click **Apply** after it. So you can try things out and always go back.

## Which option do I need?

| Problem | What to do |
| --- | --- |
| I hear clicks or crackling all the time | [Turn on the performance options](#performance), then [make the buffer bigger](#buffer-size-and-sample-rate) |
| I hear clicks only in Ardour | [Change one setting in Ardour](#ardour) |
| I play a note and hear it too late | [Make the buffer smaller](#buffer-size-and-sample-rate) |
| My audio interface clicks or starts late after silence | [Keep audio devices awake](#keep-audio-devices-awake) |
| My music has a different sample rate than my system | [Switch sample rate automatically](#switch-sample-rate-automatically) |
| I need an output that makes no sound | [Dummy audio device](#dummy-audio-device) |

## Sound

{{< image src="audio3_sound.png" alt="Sound page with the buffer size and two options" width=640 >}}

### Buffer size and sample rate

A small buffer means less delay, but more work for your computer. Try **256** for recording and **1024** for mixing. If you hear clicks, choose a bigger number. For the sample rate, **48 kHz** is right for most people.

**On Ubuntu and other flavors:**

1. Click the number you want, for example **256**.
2. Click **Apply**. It works right away, without a password or a restart, and stays after you restart the computer.

{{< image src="audio3_buffer.png" alt="Sound page with buffer size 256 selected and the button Apply" width=640 >}}

**On Ubuntu Studio**, this part only shows the settings that work right now. You change them in the small **pw** window in the system tray.

{{< image src="audio_pw_widget.png" alt="PipeWire Settings above the system tray with Quantum set to 256" width=440 >}}

### Keep audio devices awake

After a few seconds without sound, the system puts your audio interface to sleep. Some USB interfaces click when they wake up, or cut off the first moment of the sound. Turn this option on if you hear that. The sound stops for a moment when you click **Apply**.

{{< image src="audio3_ubuntu_awake.png" alt="Sound page with Keep audio devices awake selected" width=640 >}}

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

## Performance

These options help your computer play sound without gaps. They work for all your music apps.

Click **Reset to recommended**, then **Apply**. This is the right choice for most people. You need your password, and a restart if something changes in the **Kernel** part.

{{< image src="audio3_performance.png" alt="Performance page with the Audio and Kernel parts" width=640 >}}

### Audio

On Ubuntu Studio, these three options are off until you turn them on.

| Option | What it does |
| --- | --- |
| Audio interface first | Your audio interface gets attention before other devices, such as a network card. If you use a USB interface, other devices on the same USB controller get it too |
| Let music apps keep the processor awake | The processor takes very short naps to save power, and waking up takes time. Ardour and some other apps can stop these naps while they are open |
| Memory settings for music | The system keeps your apps in memory for longer. It also helps apps that watch folders with many samples |

**Audio interface first** needs **Handle devices in separate threads** from the **Kernel** part. When you turn it on, the app turns on both.

### Processor

**Performance power mode** makes your computer faster, but also warmer and louder, and the battery runs out sooner. Turn it on before you record and turn it off when you finish. **Reset to recommended** does not change it. If your computer does not have this mode, you do not see this part.

### Kernel

The kernel is the main part of the system. It decides which app gets the processor next. On Ubuntu Studio, these options are already on. Changes work after a restart.

| Option | What it does |
| --- | --- |
| Faster response | The kernel can stop other work sooner when sound needs attention |
| Handle devices in separate threads | Lets your audio interface go before other devices |
| Move kernel cleanup work away | Keeps background work out of the way of sound |

If you turned on **Fewer timer interruptions** in an older version, you still see it here. We no longer recommend it, so you can turn it off.

### Ardour

**Let music apps keep the processor awake** only gives apps the permission. In Ardour, you also choose it yourself:

1. Turn on **Let music apps keep the processor awake** and click **Apply**.
2. Open your session in Ardour and choose **Edit > Preferences** at the top.
3. Click **Performance** on the left.
4. Find **CPU DMA latency** and choose **Lowest (prevent CPU sleep states)**.

   {{< image src="audio3_ardour_dma.png" alt="Ardour Preferences with CPU DMA latency set to Lowest" width=640 >}}

Your computer uses more power while Ardour is open. When you close Ardour, everything goes back to normal.

## Remove the app or go back to the old version

**On Ubuntu Studio**, do not remove the app. The Ubuntu Studio desktop needs it. If you want the old version, see [Go back to the normal version](/help/test-our-apps/#go-back-to-the-normal-version).

**On Ubuntu, Kubuntu and other flavors**, you can remove the app with all its system settings:

1. Open **Sound** and **Connections**, click **Reset to recommended** and **Apply** on each page.
2. Open a terminal and run these commands. Press **Y** for the first one and **Enter** for the second one:

   ```bash
   sudo apt purge ubuntustudio-installer
   sudo add-apt-repository --remove ppa:ubuntustudio-dev/ubuntustudio-installer
   ```

   {{< image src="audio3_remove.png" alt="Terminal with ubuntustudio-installer under Removing and the question Continue" width=640 >}}

3. Restart your computer.

This removes Ubuntu Studio Installer too, because both apps are in one package. The creative apps that you installed stay on your computer.

## Need help?

Tell us the name of your audio interface, your version of Ubuntu and what you see. Ask in the [testing topic on Ubuntu Discourse](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com).
