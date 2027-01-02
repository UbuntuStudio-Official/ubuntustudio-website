---
title: "REAPER"
linkTitle: "Record Music with REAPER"
topic: "Audio"
weight: 15
summary: "Install REAPER, record your first track, add plugins and export your song."
---

[REAPER](https://www.reaper.fm) is a program for recording, editing and mixing music. It has a real Linux version, so you do not need Wine. On this page we install it, record a few notes and a microphone, add a reverb and save the result as an MP3.

REAPER is a commercial program and its source code is closed, so we do not include it in Ubuntu Studio. You download it from the official website, and this page shows you how.

We tested these steps with REAPER 7.86 on Ubuntu Studio 26.04 LTS.

{{< note >}}
You can try the full program for 60 days. After that you need a license. It costs $60 if you make music for yourself, for a school or non-profit, or if you earn less than $20,000 a year with it. For everyone else it costs $225. Taxes are not included. Check the current prices on the [REAPER license page](https://www.reaper.fm/purchase.php). If you want a free program, **Ardour** is already installed in Ubuntu Studio.
{{< /note >}}

## Install REAPER

### 1. Download it

Open the [REAPER download page](https://www.reaper.fm/download.php), find **Linux x86_64** and click **Download**. This is the right version for almost every PC and laptop.

{{< image src="reaper_download.png" alt="REAPER download page in Firefox with the Linux x86_64 version" width=640 >}}

### 2. Extract the file

Open **Dolphin** and go to **Downloads**. Right-click the file and choose **Extract > Extract here**.

{{< image src="reaper_extract.png" alt="Dolphin with the right-click menu of the REAPER file and Extract here" width=640 >}}

### 3. Open a terminal in the new folder

Open the folder `reaper_linux_x86_64`. Right-click an empty place in it and choose **Open Terminal Here**.

{{< image src="reaper_open_terminal.png" alt="Dolphin in the REAPER folder with Open Terminal Here selected in the menu" width=640 >}}

### 4. Run the installer

Type this command and press **Enter**:

```bash
./install-reaper.sh
```

The installer asks four questions. Type the answer and press **Enter** each time.

1. **Command:** type `i` to install.

   {{< image src="reaper_install_1.png" alt="REAPER installer in the terminal, waiting for a command" width=640 >}}

2. **Path to install:** type `2`. REAPER goes to the `opt` folder in your home folder, and you do not need a password. Choose `1` only if other users of this computer need REAPER too.

   {{< image src="reaper_install_2.png" alt="REAPER installer asks where to install, with the answer 2" width=640 >}}

3. **Desktop integration:** type `y`. This adds REAPER to the application menu.
4. **Proceed with installation:** type `y`.

   {{< image src="reaper_install_3.png" alt="REAPER installer asks to confirm the installation" width=640 >}}

When you see **Installation complete**, close the terminal. You can delete the downloaded file and the extracted folder.

{{< image src="reaper_install_4.png" alt="REAPER installer with the text Installation complete" width=640 >}}

## Start REAPER

Open the application menu, type `reaper` and click **REAPER**.

{{< image src="reaper_menu.png" alt="Ubuntu Studio application menu with REAPER in the search results" width=320 >}}

Without a license, REAPER shows this window at the start. During your 60 days, wait a few seconds and click **Still Evaluating**. If you want to keep REAPER after that, buy a license, click **Import license key…** and choose your file.

{{< image src="reaper_first_run.png" alt="REAPER window about the license with the Still Evaluating button" width=500 >}}

This is the main window. Your tracks will be on the left, the timeline is on the right and the mixer is at the bottom.

{{< image src="reaper_main.png" alt="REAPER main window with an empty project" width=640 >}}

## Check the sound

You do not have to set up anything here. REAPER finds the Ubuntu Studio sound system by itself. To check it, look at the top right corner of the window. You should see **JACK** at the end of the line, like in the picture above.

If you do not see it, open **Options > Preferences** (**Ctrl+P**), go to **Audio > Device** and choose **JACK** as the **Audio system**.

{{< image src="reaper_audio.png" alt="REAPER audio device settings with JACK selected" width=640 >}}

If you have an audio interface with more than two inputs, change **Input channels** here to the number of inputs that you have.

You do not set the buffer size in REAPER. Click **pw** in the system tray and change **Quantum**. We explain it in [Less delay when you play](/help/first-recording/#less-delay-when-you-play).

## Record your first notes

You do not need a MIDI keyboard for this. We use a simple synthesizer from REAPER and the computer keyboard.

1. Click the round **+** button on the left to add a track.

   {{< image src="reaper_track.png" alt="REAPER with one empty track" width=640 >}}

2. Click **FX** on the track. Type `reasynth` in the **Filter** field, select **VSTi: ReaSynth** and click **Add**.

   {{< image src="reaper_fx_reasynth.png" alt="REAPER plugin list with ReaSynth" width=640 >}}

3. The synthesizer opens. You can leave the settings as they are and close the window.

   {{< image src="reaper_reasynth.png" alt="ReaSynth window with the sound settings" width=500 >}}

4. Click the round record button on the track, so it turns red. Then right-click it and choose **Input: MIDI > Virtual MIDI Keyboard**. If you have a real MIDI keyboard, choose **All MIDI Inputs**.

   {{< image src="reaper_input_midi.png" alt="Track input menu with Virtual MIDI Keyboard selected" width=640 >}}

5. Press **Alt+B** to open the virtual keyboard. Click the keys with the mouse or play with **Q**, **W**, **E**, **R** and the other letters. You should hear the notes.

   {{< image src="reaper_vkeyboard.png" alt="REAPER virtual MIDI keyboard with letters on the keys" width=640 >}}

6. Click the red record button in the main window, next to the play button. Play something and click the stop button.
7. REAPER asks what to do with the recording. Click **Save All**.

   {{< image src="reaper_save_take.png" alt="REAPER window to save or delete the new recording" width=500 >}}

Your notes are now on the track. Press **Space** to listen.

{{< image src="reaper_recorded.png" alt="REAPER with the recorded notes on the track" width=640 >}}

## Record a microphone or a guitar

{{< note >}}
Put on headphones first. REAPER plays the microphone back while the track is ready to record. With speakers you can get a loud, sharp noise.
{{< /note >}}

1. Click the round **+** button to add another track.
2. Click the round record button on the new track, so it turns red. On the first track, click it again to turn it off.
3. Right-click the record button and open **Input: Mono**. Choose the input where your microphone or guitar is connected. The names are different on every computer. Use **Input: Stereo** for a stereo source, such as a synthesizer with two cables.

   {{< image src="reaper_input_audio.png" alt="Track input menu with the list of mono inputs" width=640 >}}

4. Speak or play and look at the level on the track. It should move clearly, but not reach the top. If it is too low or too high, turn the gain knob on your audio interface.
5. Click the red record button next to the play button, record something, stop and click **Save All**.

{{< image src="reaper_recorded_audio.png" alt="REAPER with a MIDI track and a microphone recording" width=640 >}}

Do you see an almost flat line, like on the second track in this picture? The recording is too quiet. Turn up the gain and record it again.

## Add a plugin

REAPER finds the LV2 and CLAP plugins from Ubuntu Studio by itself. There are hundreds of them. Let's add a reverb.

1. Click **FX** on the track. If a plugin window opens, click **Add** at the bottom.
2. Type `dragonfly`, select **LV2: Dragonfly Hall Reverb** and click **Add**.

   {{< image src="reaper_fx_dragonfly.png" alt="REAPER plugin list with four Dragonfly reverbs" width=640 >}}

3. The reverb opens. Press **Space** to play your track and try some of the presets at the top.

   {{< image src="reaper_dragonfly_open.png" alt="Dragonfly Hall Reverb open in REAPER" width=640 >}}

### Windows plugins

First install the plugin with one of the two ways from our [Windows Audio Plugins](/help/windows-audio-plugins/) page. We tested **VST Environment** with REAPER.

Then start REAPER again. It finds the new plugins by itself. In the list, choose the line that starts with **VST3**. The lines with **LV2** are the Linux plugins from Ubuntu Studio.

{{< image src="reaper_fx_windows.png" alt="REAPER plugin list with the Windows VST3 version of Dragonfly Hall Reverb selected" width=640 >}}

This is the Windows version of the same reverb. It looks and works the same.

{{< image src="reaper_windows_plugin.png" alt="Windows version of Dragonfly Hall Reverb open in REAPER" width=640 >}}

If your plugin is not in the list, open **Options > Preferences > Plug-ins > VST** and click **Re-scan…**. Check that the folders `~/.vst` and `~/.vst3` are in the first field.

{{< image src="reaper_vst.png" alt="REAPER VST settings with the folders .vst and .vst3" width=640 >}}

## Save your project

Press **Ctrl+S** and type a name. Select these two options before you click **Save**:

- **Create subdirectory for project** makes a separate folder for this song.
- **Move all media into project directory** puts all your recordings into that folder.

Then you have the whole song in one place and can copy it to another disk or computer.

{{< image src="reaper_save.png" alt="REAPER save window with both folder options selected" width=500 >}}

## Export your song

The project file opens only in REAPER. To send your song to somebody, export it as WAV or MP3.

1. Open **File > Render** (**Ctrl+Alt+R**).
2. If you use reverb or delay, select **Tail** at the top. Without it, the end of the song can be cut off.
3. Choose the **Format** at the bottom. **WAV** has the full quality.

   {{< image src="reaper_render.png" alt="REAPER render window with the WAV format" width=500 >}}

4. For a smaller file, choose **MP3**. The **Bitrate** is only 128 kbps at first. Set it to 320 kbps for better quality.

   {{< image src="reaper_render_mp3.png" alt="REAPER render window with the MP3 format" width=500 >}}

5. Click **Render 1 file**. When it is ready, click **Open folder…** to find your file.

   {{< image src="reaper_render_done.png" alt="REAPER window after the export with the picture of the sound" width=640 >}}

## Problems

**You do not hear anything, or REAPER does not get sound from the microphone.** Open **qpwgraph** from the application menu. It shows what is connected. There should be lines from your microphone to REAPER and from REAPER to your speakers or headphones. If a line is missing, draw it with the mouse from one port to the other.

{{< image src="reaper_qpwgraph.png" alt="qpwgraph with lines from the microphone to REAPER and from REAPER to the output" width=640 >}}

**You hear clicks and crackling.** Make the buffer (**Quantum**) bigger. See [Hearing clicks, pops, or crackling?](/help/audio-configuration/#hearing-clicks-pops-or-crackling)

**Everything in REAPER is too small.** On a 4K screen, REAPER does not always follow the scale from your system settings. You can set it yourself:

1. Close REAPER.
2. Open **Konsole** and run this command. It opens the settings file of REAPER in the **Kate** text editor:

   ```bash
   kate ~/.config/REAPER/reaper.ini
   ```

3. Near the top, find the line that starts with `ui_scale=1.0`. Change `1.0` to `1.5` for 150%, or to `2.0` for 200%. Do not change the rest of the line.

   {{< image src="reaper_kate_scale.png" alt="REAPER settings file in Kate with ui_scale set to 1.5" width=640 >}}

4. Press **Ctrl+S**, close Kate and start REAPER again.

If you do not like the result, change the number back to `1.0`.

{{< image src="reaper_scaled.png" alt="REAPER with bigger text and buttons at 150%" width=640 >}}

## Update or remove REAPER

**Update:** REAPER does not get updates from Ubuntu. Download the new version, close REAPER and install it in the same way, in the same place. Your settings and projects stay.

**Remove:** close REAPER, open **Konsole** and run:

```bash
~/opt/REAPER/uninstall-reaper.sh
```

Type `y` for both questions.

{{< image src="reaper_uninstall.png" alt="REAPER uninstaller with the text Uninstallation complete" width=640 >}}

Your songs in **Documents > REAPER Media** stay on the computer. The settings stay too, in the hidden folder `.config/REAPER` in your home folder. Delete that folder if you do not need them.

## Need help?

Ask on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com). For questions about REAPER itself, there is the [REAPER forum](https://forum.cockos.com/) and the [user guide](https://www.reaper.fm/userguide.php).
