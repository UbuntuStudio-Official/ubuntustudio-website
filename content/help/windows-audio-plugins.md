---
title: "Windows Audio Plugins"
topic: "Audio"
weight: 20
summary: "Use your Windows VST plugins in Ardour, Carla, REAPER and other Linux apps."
---

Many Windows audio plugins also work on Ubuntu Studio. You need two things: **Wine**, which runs Windows software on Linux, and a **bridge**, which shows Windows plugins to your music app as if they were Linux plugins.

{{< note >}}
The bridges on this page are not part of Ubuntu. Other people make them, and you install them yourself. Not every plugin works, so try yours before you need it for a project.
{{< /note >}}

## Look for a Linux version first

Linux plugins are easier to install and do not need Wine.

- **Already in Ubuntu Studio:** hundreds of effects and instruments, such as LSP Plugins, Dragonfly Reverb, x42, ZamAudio and Yoshimi.
- **From other companies:** u-he, Pianoteq, AudioThing, ToneBoosters, Harrison and ACMT also make plugins for Linux. Look for a Linux download on the website of your plugin.

{{< image src="windows_plugins_carla_native.png" alt="Carla with the list of Linux plugins that come with Ubuntu Studio 26.04 LTS" width=640 >}}

## Choose a bridge

| Your plugins | What to use |
| --- | --- |
| Plugins from a store app, such as Native Access, Arturia Software Center or Waves Central | [VST Environment](#vst-environment) |
| Free plugins, or a few plugins with a normal installer | [vstbridge](#vstbridge) |

**What we recommend:** if you are not sure, start with VST Environment. It brings its own Wine and sets everything up for you. Choose vstbridge if you want to use Wine from Ubuntu and manage the folders yourself.

You need only one of them.

## VST Environment

[VST Environment](https://github.com/dguedry/vstenv) (vstenv) is an app that installs Windows plugins and adds them to your music app. It does not support 32-bit plugins.

1. Open **Konsole** and run:

   ```bash
   sudo apt install flatpak
   flatpak remote-add --if-not-exists --user flathub https://dl.flathub.org/repo/flathub.flatpakrepo
   flatpak remote-add --if-not-exists --user vstenv https://dguedry.github.io/vstenv/vstenv.flatpakrepo
   flatpak install --user vstenv io.github.dguedry.vstenv
   ```

2. Open **VST Environment** from the application menu. If it is not there, log out and log in again. The first start takes a few minutes, because the app downloads Wine. It also asks two questions:
   - **Help make plugins work on Linux?** This sends information about your plugins to the developers. Click **No thanks** if you do not want this.
   - **Make plugins run faster?** Click **Turn it on**. You need your password for this.

   {{< image src="windows_plugins_vstenv_faster.png" alt="VST Environment asks if you want to make plugins run faster" width=640 >}}

3. Download the Windows version of your plugin. For a store app, find it under **Vendor stores** on the **Install** tab and click it to open its download page.

   {{< image src="windows_plugins_vstenv.png" alt="VST Environment with the Install tab open" width=640 >}}

4. On the **Install** tab, click **Install Windows software…** and choose the file that you downloaded. You do not need to extract a `.zip` file.

   {{< image src="windows_plugins_vstenv_file.png" alt="A window to choose the plugin file, with dragonfly-reverb-3.2.10-win64.zip selected" width=640 >}}

5. If you installed a store app, open it from the **Install** tab, sign in and install your plugins there.

   {{< image src="windows_plugins_vstenv_native_access.png" alt="Native Access on Ubuntu Studio, before you log in" width=640 >}}

6. Open the **Plugins** tab. Your plugins are in the list under **Bridged plugins**.

   {{< image src="windows_plugins_vstenv_plugins.png" alt="VST Environment with the Dragonfly plugins on the Plugins tab" width=640 >}}

7. [Scan for the plugins in your music app](#find-the-plugins-in-your-music-app).

If something does not work, open the **Health** tab. It shows what is wrong and how to fix it.

## vstbridge

[vstbridge](https://github.com/rations/vstbridge) works with the Wine version from Ubuntu 26.04 LTS and newer. It comes with a small app, **vstbridgectl**, where you choose your plugin folders.

### 1. Install Wine

Open **Konsole** and run:

```bash
sudo apt install wine
wineboot -u
```

The second command creates the hidden folder `.wine` in your home folder. This is where your Windows software will be. If Wine asks to install Mono, click **Install**.

### 2. Install your Windows plugins

If your plugin has an installer, run it with Wine. Use the name of your file, and keep the folder that the installer suggests:

```bash
wine ~/Downloads/PluginInstaller.exe
```

For an `.msi` file, use this command:

```bash
wine msiexec /i ~/Downloads/PluginInstaller.msi
```

If you downloaded only the plugin itself, copy it to one of these folders. In **Dolphin**, press **Ctrl+H** to see the `.wine` folder. If the last folder does not exist, create it.

| Plugin file | Folder |
| --- | --- |
| `.vst3` | `~/.wine/drive_c/Program Files/Common Files/VST3` |
| `.dll` (VST2) | `~/.wine/drive_c/Program Files/Common Files/VstPlugins` |
| `.clap` | `~/.wine/drive_c/Program Files/Common Files/CLAP` |

### 3. Install vstbridge

1. Open the [vstbridge download page](https://github.com/rations/vstbridge/releases) and download the newest file that ends with `x86_64.tar.gz`.
2. In **Dolphin**, right-click the file and extract it. You get a folder with the name `vstbridge`.
3. Open this folder, right-click an empty place, open a terminal there and run:

   ```bash
   ./install.sh
   ```

4. The installer asks about the **iLok fix**. Press **Enter** to skip it, or type **y** if your plugins use iLok.

   {{< image src="windows_plugins_vstbridge_install.png" alt="Terminal with the vstbridge installer and the question about the iLok fix" width=640 >}}

Keep the `vstbridge` folder. To remove vstbridge later, run `./uninstall.sh` in it. Then delete the `vstbridge` folders in `~/.vst`, `~/.vst3` and `~/.clap`, if you have them.

### 4. Add your plugin folders

1. Open **vstbridgectl** from the application menu.
2. On the **Directories** tab, click **+ Add Directory**.
3. Choose the folder with your Windows plugins and click **Add**. In this example, it is `.wine/drive_c/Program Files/Common Files/VST3` in your home folder.

   {{< image src="windows_plugins_vstbridge_folder.png" alt="A window to choose the plugin folder, with four Dragonfly plugins in the VST3 folder" width=640 >}}

4. The folder is now in the list. Add your other plugin folders in the same way.

   {{< image src="windows_plugins_vstbridgectl.png" alt="vstbridgectl with the VST3 folder from Wine on the Directories tab" width=640 >}}

5. Open the **Sync** tab and click **Sync Now**. Wait until you see how many plugins are ready.

   {{< image src="windows_plugins_vstbridge_sync.png" alt="vstbridgectl after the sync, with the text Finished setting up 4 plugins" width=640 >}}

Click **Sync Now** again each time you install or remove a Windows plugin. Then [scan for the plugins in your music app](#find-the-plugins-in-your-music-app).

## Find the plugins in your music app

These steps are the same for both bridges. Our example is the Windows version of Dragonfly Hall Reverb.

### Ardour

1. Open **Edit > Preferences > Plugins** and click **Scan for Plugins**. The first scan can take a few minutes.

   {{< image src="windows_plugins_ardour_scan.png" alt="Ardour preferences with the Scan for Plugins button on the Plugins page" width=640 >}}

2. In the mixer strip of your track, right-click the empty area under **Fader** and choose **New Plugin > Plugin Selector…**.
3. Find your plugin and select the line with **VST3**. Click **Add**, then **Insert Plugin(s)**.

   {{< image src="windows_plugins_ardour_selector.png" alt="Ardour Plugin Selector with the VST3 version of Dragonfly Hall Reverb selected" width=640 >}}

4. The plugin window opens. If it does not, double-click the plugin in the mixer strip.

   {{< image src="windows_plugins_ardour_plugin.png" alt="The Windows version of Dragonfly Hall Reverb open in Ardour" width=640 >}}

### Carla

1. Click **Add Plugin**, then **Refresh**.
2. Select **VST2** and **VST3** and click **Scan**. When you see **Done**, click **Close**.

   {{< image src="windows_plugins_carla_refresh.png" alt="Carla Refresh window with VST2 and VST3 selected, after the scan" width=500 >}}

3. In the list on the left, select **VST3**. Find your plugin, select it and click **Add Plugin**.

   {{< image src="windows_plugins_carla_add.png" alt="Carla with the VST3 version of Dragonfly Hall Reverb selected" width=640 >}}

4. Click the gear icon next to the plugin name to open the plugin window.

   {{< image src="windows_plugins_carla_vst3_gui.png" alt="The Windows version of Dragonfly Hall Reverb open in Carla" width=640 >}}

### REAPER

Start REAPER again. It finds the new plugins by itself. Click **FX** on your track, choose the line that starts with **VST3** and click **Add**. See our [REAPER](/help/reaper/#windows-plugins) page for pictures.

### Bitwig Studio

Scan for plugins again in the settings. Your plugins are in the hidden folders `.vst`, `.vst3` and `.clap` in your home folder.

Ardour and Carla do not load CLAP plugins. Use the VST3 version of the plugin there.

## Problems

**The plugin is not in the list.** Check that you scanned for plugins again. With vstbridge, also check that you added the right folder and clicked **Sync Now**.

**Ardour shows errors after the scan.** The Plugin Manager shows **Error** next to some files, also next to your Windows plugins. This is normal, because Ardour tries to read the Windows files too. If you can find the plugin when you add it to a track, it works.

{{< image src="windows_plugins_ardour_errors.png" alt="Ardour Plugin Manager with Error and OK next to the Dragonfly plugins" width=640 >}}

**The plugin window is black or empty.** With VST Environment, open the **Plugins** tab and click the gear button next to the plugin. Change one setting at a time, click **Apply** and open the plugin again.

{{< image src="windows_plugins_vstenv_troubleshoot.png" alt="VST Environment with the Troubleshoot settings of one plugin" width=640 >}}

With vstbridge, some plugins need DXVK, which helps Wine draw them. Close your music app, then run:

```bash
sudo apt install winetricks
winetricks dxvk
```

**A store app does not open or install plugins in Wine.** Use [VST Environment](#vst-environment). It has fixes for many store apps.

**You want to use yabridge.** vstbridge is based on [yabridge](https://github.com/robbert-vdh/yabridge). The last yabridge release, 5.1.1, does not work well with the Wine version in Ubuntu 26.04 LTS: you cannot click in plugin windows. This is why we do not recommend it here.

## Need help?

Tell us the name of the plugin, your music app and the bridge that you use. Ask on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com). You can also read what worked for other people in the [Discourse topic about Windows plugins](https://discourse.ubuntu.com/t/running-windows-audio-plugins-yabridge-vstbridge-on-ubuntu-studio/93543).
