---
title: "Audio Interface, MIDI and First Recording"
topic: "Audio"
weight: 12
summary: "Connect an audio interface and a MIDI keyboard, check the sound and make your first recording in Ardour."
---

You have a microphone, a guitar or a MIDI keyboard and want to record it. This page shows every step, from the cable to the first track in **Ardour**. Ardour is already installed in Ubuntu Studio.

No audio interface or MIDI keyboard yet? You can still follow this page with the microphone in your laptop and the on-screen keyboard in Ardour. This is how we made the pictures, on Ubuntu Studio 26.04 LTS. The names of your devices will be different.

## Connect your audio interface

1. Turn down your speakers or headphones.
2. Connect the audio interface to a USB port on the computer itself, not through a hub.
3. Wait a few seconds. Most USB audio interfaces do not need a driver. Look for the words **class-compliant** in the description of yours.

{{< note >}}
**Focusrite Scarlett:** the 3rd and 4th generation come with a simple mode turned on, where the interface also shows up as a USB drive. Turn this mode off to use everything it can do. Install the control app with `sudo apt install alsa-scarlett-gui`, open it and follow the window about **MSD Mode**.
{{< /note >}}

## Check the sound

1. Click the speaker icon in the system tray. Then click the gear icon at the top of the small window.

   {{< image src="audio_volume.png" alt="Audio Volume window above the system tray, with the output, the microphone and the gear icon" width=420 >}}

2. The **Sound** settings open. **Playback Devices** are your speakers and headphones. **Recording Devices** are your microphones and inputs. If you see more than one device, select your audio interface in both lists.

   {{< image src="audio_settings.png" alt="Sound settings with playback devices and recording devices" width=640 >}}

3. Click **Test** and then **Front Left** and **Front Right**. You should hear a sound from each side.

   {{< image src="audio_test.png" alt="Speaker test with the buttons Front Left and Front Right" width=640 >}}

If you hear nothing, check the volume in this window and the volume knob on your audio interface.

### If you see only two inputs

Does your interface have more inputs than you see in your music apps? Change its **Profile** to **Pro Audio**. Then all inputs and outputs are available.

{{< note >}}
**Turn down your speakers first.** When we changed to Pro Audio, the volume jumped to 100%.
{{< /note >}}

{{< image src="audio_profile.png" alt="List of profiles with Pro Audio selected" width=640 >}}

With this profile, the inputs have names such as **AUX0** and **AUX1**. AUX0 is the first input. One device can also show up more than once in the list.

{{< image src="audio_pro.png" alt="Sound settings after the change to Pro Audio, with the volume at 100%" width=640 >}}

If you have only one or two inputs, keep the normal profile. To go back, choose the old profile in the same list.

## Start Ardour

1. Open **Ardour** from the application menu. The first time, it asks a few questions, such as where to keep your projects. You can click **Forward** on each page and **Apply** at the end.

   {{< image src="ardour_welcome.png" alt="Welcome window of Ardour" width=480 >}}

2. Choose **Empty Template**, type a name under **Session name** and click **Open**. A session is what Ardour calls a project.

   {{< image src="ardour_session.png" alt="Ardour Session Setup with the name My first recording" width=520 >}}

3. Now comes the most important setting. Under **Audio System**, Ardour shows **ALSA**. Change it to **JACK/Pipewire**.

   {{< image src="ardour_audio_system.png" alt="Ardour Audio/MIDI Setup with JACK/Pipewire in the Audio System list" width=560 >}}

   With ALSA, Ardour can take the audio interface only for itself, and your browser and other apps have no sound. With JACK/Pipewire, everything works at the same time.

4. Click **Connect to JACK/Pipewire**. The red text is not an error. It only says that the sound system is already running.

   {{< image src="ardour_setup_jack.png" alt="Ardour Audio/MIDI Setup with JACK/Pipewire and the connect button" width=560 >}}

Did you already start with ALSA? Open **Window > Audio/MIDI Setup** and change it there.

## Record a microphone or a guitar

{{< note >}}
Use headphones and turn off your speakers. If the microphone hears the speakers, you can get a loud, sharp noise.
{{< /note >}}

1. Press **Ctrl+Shift+N**. Choose **Audio Tracks**, type a name and click **Add and Close**. **Mono** is right for one microphone or one guitar. Choose **Stereo** if you record two inputs together, for example a synthesizer with two cables.

   {{< image src="ardour_add_audio.png" alt="Ardour window to add an audio track with the name Voice" width=560 >}}

2. Click the new track. On the left, under the name of the track, there is a small button for the input. Click it and choose your input. **in 1** is the first one.

   {{< image src="ardour_input.png" alt="Input menu of the Voice track in Ardour with in 1 selected" width=640 >}}

3. Click the big round button on the left. The track is now ready to record, but nothing is recorded yet.
4. Speak, sing or play as loud as you will during the recording, and look at the green level. The loudest moments should be around **-12**, and it should never reach the red part. Turn the **gain** knob on your audio interface until it looks right.

   {{< image src="ardour_voice_armed.png" alt="Ardour with the Voice track ready to record and a green level on the left" width=640 >}}

5. Click the round record button at the top, then the play button next to it. Record something and press **Space** to stop.

   {{< image src="ardour_voice_recorded.png" alt="Ardour with a finished recording on the Voice track" width=640 >}}

6. Click the big round button on the left again to turn it off. Press **Home** to go back to the start and **Space** to listen.
7. Press **Ctrl+S** to save.

## Connect a MIDI keyboard

A MIDI keyboard has no sound of its own. It sends notes to an instrument on your computer. So you need a track with an instrument.

1. Connect the keyboard with a USB cable and turn it on. If it has only the round MIDI plugs, connect it to the MIDI input of your audio interface.
2. In Ardour, press **Ctrl+Shift+N** and choose **MIDI Tracks**. Type a name. Under **Instrument**, you can leave **ACE Reasonable Synth**, a simple synthesizer. Click **Add and Close**.

   {{< image src="ardour_add_midi.png" alt="Ardour window to add a MIDI track with ACE Reasonable Synth" width=560 >}}

3. Click the big round button on the left and play. You should hear the notes.

Ardour connects MIDI keyboards to the track by itself. To check it, open **Window > MIDI Connections**. Choose **Hardware** at the top and **Tracks** on the right. A green dot means that the device is connected to the track. If there is no dot, click the empty square to connect it.

{{< image src="ardour_midi_connections.png" alt="Ardour MIDI Connection Manager with a green dot between the MIDI device and the track" width=480 >}}

### No MIDI keyboard?

Press **Alt+K** in Ardour. You can play the on-screen keyboard with the mouse or with the letters on your computer keyboard. **A** is the note C.

{{< image src="ardour_keyboard.png" alt="On-screen MIDI keyboard in Ardour with letters on the keys" width=640 >}}

### Record the notes

Record in the same way as a microphone: click the round record button at the top, then play, and press the stop button at the end. The notes show up as small lines on the track.

{{< image src="ardour_midi_recorded.png" alt="Ardour with recorded notes on the MIDI track" width=640 >}}

## Less delay when you play

Do you press a key and hear the note a moment later? This delay is called latency. You can make it smaller.

1. Click **pw** in the system tray.
2. Under **Quantum**, choose a smaller number, for example **256**. It works right away, also when Ardour is open. The time in milliseconds at the top of the Ardour window changes too. The **Latency** line in the small window can still show the old number.

   {{< image src="audio_pw_widget.png" alt="PipeWire Settings above the system tray with Quantum set to 256" width=440 >}}

| Quantum | Delay at 48000 Hz | Good for |
| --- | --- | --- |
| 1024 | 21.3 ms | Mixing and listening |
| 256 | 5.3 ms | Recording and playing instruments |
| 128 | 2.7 ms | If your computer is fast enough |

This is the delay of one buffer. The real delay is a little longer, because the audio interface also needs some time. If you hear clicks, choose a bigger number.

### Clicks after silence

Some USB audio interfaces click or start late when they were silent for a few seconds. The reason is that the system puts them to sleep.

**Ubuntu Studio Audio Configuration 3.0** has an option for this. It is not in Ubuntu Studio 26.04 LTS yet, but you can [install the test version](/help/audio-configuration/#version-30-for-testing). Open it, select **Keep audio devices awake** on the **Sound** page and click **Apply**.

{{< image src="audio3_awake.png" alt="Ubuntu Studio Audio Configuration 3.0 with Keep audio devices awake selected" width=640 >}}

## Problems

**There is no sound from Ardour, or no signal from the microphone.** Open **qpwgraph** from the application menu. It draws every connection as a line. Your microphone and MIDI keyboard are on the left, Ardour is in the middle and your speakers are on the right. If a line is missing, draw it with the mouse from one port to the other. Green is audio and red is MIDI. If the boxes cover each other, move them with the mouse.

{{< image src="audio_qpwgraph.png" alt="qpwgraph with the inputs on the left, Ardour in the middle and the speakers on the right" width=640 >}}

**The browser has no sound while Ardour is open.** Ardour uses ALSA. Open **Window > Audio/MIDI Setup** in Ardour and change **Audio System** to **JACK/Pipewire**.

**The recording is very quiet.** Turn up the gain on your audio interface, not the volume in Ardour. For a guitar, use the input with the **Inst** or **Hi-Z** switch and turn the switch on.

**A condenser microphone gives no signal.** It needs power from the audio interface. Turn on the switch with the name **48V** or **Phantom**.

**The MIDI keyboard makes no sound.** Check that the big round button on the track is on, and that the track has an instrument. Then look at **Window > MIDI Connections**.

**You hear clicks and crackling.** Choose a bigger **Quantum** in the **pw** window. See also [Hearing clicks, pops, or crackling?](/help/audio-configuration/#hearing-clicks-pops-or-crackling)

## What next?

- Do you prefer REAPER? See our [REAPER](/help/reaper/) page.
- Do you want to use plugins from Windows? See [Windows Audio Plugins](/help/windows-audio-plugins/).

## Need help?

Tell us the name of your audio interface or MIDI keyboard, your version of Ubuntu Studio and what you see. Ask on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com).
