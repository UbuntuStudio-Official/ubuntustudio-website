---
title: "MuseScore 4"
linkTitle: "Write Sheet Music with MuseScore 4"
topic: "Audio"
weight: 17
summary: "Install the newest MuseScore Studio, add it to the menu, write your first notes and open your old scores."
---

[MuseScore Studio](https://musescore.org) is a free program for writing sheet music. You can enter notes, listen to them, print them or save them as a PDF.

Ubuntu Studio comes with MuseScore 3. This version is from 2019 and it cannot open scores made in MuseScore 4. On this page we install MuseScore 4 from the official website. You can keep both versions, they work side by side.

We plan to include MuseScore 4 in Ubuntu Studio 27.04. Until then, you can install it with the steps below.

We tested these steps with MuseScore Studio 4.7.8 on Ubuntu Studio 26.04 LTS.

## Install MuseScore 4

### 1. Download it

Open the [MuseScore download page](https://musescore.org/en/download) and click **Download AppImage** next to the penguin. The file has about 184 MB.

{{< image src="musescore_download.png" alt="MuseScore download page in Firefox with the Download AppImage button" width=640 >}}

An AppImage is a whole program in one file. It does not change your system and it does not need a password.

### 2. Start it

Open **Dolphin**, go to **Downloads** and double-click the MuseScore file. Click **Launch**.

{{< image src="musescore_launch.png" alt="Dolphin asks Would you like to launch this file, with the Launch button" >}}

The first time you also see a warning. You downloaded the file from the official website, so click **Continue**.

{{< image src="musescore_continue.png" alt="Dolphin warning This will start the program, with the Continue button" >}}

MuseScore opens and asks a few questions. Choose the light or dark theme, click **Next** two times and then **Finish**.

{{< image src="musescore_theme.png" alt="First window of MuseScore with the light and dark theme" >}}

### 3. Add it to the menu

Now MuseScore works, but it is not in the application menu yet. Close MuseScore, open **Konsole** from the menu and run this command:

```bash
~/Downloads/MuseScore*.AppImage install
```

It moves the file from **Downloads** to a hidden folder in your home folder and adds MuseScore to the menu. When you see **Finished installing MuseScore**, close Konsole.

{{< image src="musescore_install.png" alt="Konsole after the install command, with the text Finished installing MuseScore" width=640 >}}

Open the menu and type `musescore`. The new version is called **MuseScore Studio 4.7 Portable**.

{{< image src="musescore_menu.png" alt="Application menu with MuseScore 3 and MuseScore Studio 4.7 Portable" >}}

If it has an empty icon, log out and log in again.

## Write your first notes

1. Press **Ctrl + N**. Choose a group on the left, for example **Keyboards**, and double-click an instrument. Then click **Done**.

   {{< image src="musescore_new.png" alt="New score window with a list of instruments and the Done button" width=640 >}}

2. Click the first empty bar and press **N**. Now you can enter notes.
3. Press **5** for quarter notes and type the names of the notes: `E E F G G F E D`.
4. Press **Esc** and click the **Play** button at the top to listen.

{{< image src="musescore_score.png" alt="MuseScore with the first notes of Ode to Joy" width=640 >}}

To save, press **Ctrl + S**. You can save your score on your computer or in the MuseScore cloud. The cloud needs a free account, your computer does not.

{{< image src="musescore_save.png" alt="Question How would you like to save, with the cloud and your computer" width=640 >}}

## Sound and MIDI keyboard

The sound works without any setup. If you want to change something, open **Edit > Preferences > Audio & MIDI**. Here you can choose your audio device, and your MIDI keyboard in **MIDI input**.

{{< image src="musescore_audio.png" alt="Audio and MIDI page in the MuseScore preferences" width=640 >}}

MuseScore has its own basic sounds. On the download page you can also find **MuseSounds Manager** with more realistic instruments. It is a separate program, it is not open source, and the sounds can take up to 15 GB.

## Your old scores

- MuseScore 4 opens scores from MuseScore 3.
- MuseScore 3 **does not open** scores saved in MuseScore 4.

Keep a copy of your old scores before you save them in the new version. If you work with someone who has MuseScore 3, send them a MusicXML file. You can make it in **File > Export**.

## Update or remove MuseScore 4

MuseScore does not update together with the rest of your system. It checks for new versions when it starts. To update, remove the old version and then install the new one with the steps above.

To remove it, run this command:

```bash
~/.local/bin/MuseScore*.AppImage remove
```

It asks two questions. Press **Y** and **Enter** each time. Your scores stay in **Documents**.
