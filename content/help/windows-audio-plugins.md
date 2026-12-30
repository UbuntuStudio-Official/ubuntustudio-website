---
title: "Windows Audio Plugins"
topic: "Audio"
weight: 20
summary: "How to run Windows VST2, VST3, and CLAP audio plugins on Ubuntu Studio, and what to try first."
---

Ubuntu Studio ships with native Linux audio plugins in LV2, LADSPA, VST2, VST3, and CLAP formats. If you are moving from Windows and have projects or commercial plugins you still need, you can run many Windows plugins through Wine and a plugin bridge.

{{< note >}}
**Ubuntu archive note:** Official Ubuntu flavors can only ship packages from the Ubuntu repositories. Neither **yabridge** nor **vstbridge** is packaged in Debian or Ubuntu today, so running Windows plugins requires third-party tools that you install yourself.
{{< /note >}}

## Try native Linux plugins first

Before setting up Wine, check whether a native Linux plugin already covers what you need. Native plugins load faster, use less memory, and do not break on Wine updates.

- **Included in Ubuntu Studio:** LSP Plugins, Calf, Dragonfly Reverb, x42, ZamAudio, Yoshimi, Surge XT, and Dexed.
- **Native commercial plugins:** u-he, Pianoteq, AudioThing, ToneBoosters, Harrison, and ACMT offer native Linux builds.
- **Host support:** Ardour, Carla, Qtractor, Bitwig Studio, and REAPER all load native Linux LV2, VST3, and CLAP plugins.

{{< image src="windows_plugins_carla_native.png" alt="Carla Add New plugin window on Ubuntu Studio 26.04 LTS showing over one thousand pre-installed native Linux plugins" width=640 >}}

## Ways to run Windows plugins

Three community tools bridge Windows VST2, VST3, and CLAP plugins into a native Linux DAW.

| Tool | Best for | Wine requirement | Interface |
| --- | --- | --- | --- |
| **vstbridge** | Newer Ubuntu releases with stock Wine 10 or 11 | Modern Wine or `winehq-staging` | CLI plus `vstbridgectl-gtk` GUI |
| **yabridge** | Established setups pinned to older Wine | Wine 9.21 or older for window embedding | CLI |
| **vstenv** | Isolated Flatpak environment | Bundled inside Flatpak | Flatpak |

## Option 1: vstbridge (recommended for Ubuntu Studio 26.04 LTS and newer)

[vstbridge](https://github.com/rations/vstbridge) is an active fork of yabridge that works with the stock Wine versions shipped in Ubuntu 26.04 LTS and newer, including Wine 10 and 11. It includes a graphical manager, **vstbridgectl**, so you do not have to manage plugin paths in the terminal.

### Step 1: Install Wine and create your Wine prefix

Open **Konsole** and install Wine from the Ubuntu repositories, then initialize the default Wine prefix:

```bash
sudo apt update
sudo apt install wine64 wine
wineboot -u
```

If you need older **32-bit** Windows VST2 plugins as well, enable 32-bit support and install `wine32`:

```bash
sudo dpkg --add-architecture i386
sudo apt update
sudo apt install wine32:i386
```

### Step 2: Install your Windows plugins into Wine

How you install a plugin depends on what the vendor provides:

- **Windows `.exe` installer:** run `wine ~/Downloads/PluginInstaller.exe` and keep the default install path inside `C:\Program Files\...`.
- **Windows `.msi` installer:** run `wine msiexec /i ~/Downloads/PluginInstaller.msi`.
- **Standalone plugin files** (`.vst3`, `.dll`, or `.clap`): copy them into the standard Wine plugin folders:
  - VST3: `~/.wine/drive_c/Program Files/Common Files/VST3/`
  - VST2: `~/.wine/drive_c/Program Files/Common Files/VstPlugins/`
  - CLAP: `~/.wine/drive_c/Program Files/Common Files/CLAP/`

In **Dolphin**, press `Ctrl+H` to show hidden folders such as `.wine`.

### Step 3: Install vstbridge

1. Download the latest `vstbridge-*-x86_64.tar.gz` archive from the [vstbridge releases page](https://github.com/rations/vstbridge/releases).
2. Extract it and run the install script:

```bash
cd ~/Downloads
tar -xzf vstbridge-*-x86_64.tar.gz
cd vstbridge
./install.sh
```

This installs the bridge files to `~/.local/share/vstbridge/` and adds **vstbridgectl** to your application menu. To remove it later, run `~/.local/share/vstbridge/uninstall.sh`.

### Step 4: Add plugin folders and sync

1. Open **vstbridgectl** from the application menu, or run `~/.local/share/vstbridge/vstbridgectl-gtk`.
2. On the **Directories** tab, click **+ Add Directory** and select each folder inside `~/.wine/drive_c/` that contains your Windows VST2, VST3, or CLAP plugins.

{{< image src="windows_plugins_vstbridgectl.png" alt="vstbridgectl graphical window on the Directories tab with the Wine VST3 plugin folder added" width=640 >}}

3. Switch to the **Sync** tab and click **Sync**.
4. Check the **Status** tab to confirm each plugin is listed as `synced`.

Bridge wrappers are created under `~/.vst/vstbridge/`, `~/.vst3/vstbridge/`, and `~/.clap/vstbridge/`. Whenever you install or remove Windows plugins later, open **vstbridgectl** and click **Sync** again.

### Step 5: Scan and load in your DAW or Carla

Most Linux DAWs scan `~/.vst`, `~/.vst3`, and `~/.clap` automatically:

- **Carla:** click **Add Plugin** -> **Refresh**, make sure **VST3** and **VST2** are checked, click **Scan**, then **Close**. Check **VST3** under **Format** on the left, add your plugin, and click the gear icon on the plugin strip to open its GUI.
- **Ardour:** open **Edit** -> **Preferences** -> **Plugins** -> **VST3**, verify `~/.vst3` is listed, and click **Scan for Plugins**.
- **REAPER and Bitwig Studio:** trigger a plugin rescan in Preferences; both scan `~/.vst3`, `~/.vst`, and `~/.clap` by default.

{{< image src="windows_plugins_carla_vst3_gui.png" alt="Bridged 64-bit Windows VST3 plugin Dragonfly Hall Reverb running with its custom GUI inside Carla on Ubuntu Studio 26.04 LTS" width=640 >}}

## Option 2: yabridge

[yabridge](https://github.com/robbert-vdh/yabridge) is the most widely documented bridge, with one important caveat: **yabridge 5.1.1 breaks plugin window embedding on Wine 9.22 and newer**.

To use yabridge reliably:

- Pin Wine to **9.21 or older**, or manage a dedicated 9.21 Wine runner inside **Bottles**.
- Keep a separate Wine prefix for audio plugins so general Wine updates do not break your studio setup.
- Run `yabridgectl add <plugin-dir>` and `yabridgectl sync` after installing new plugins.

## Option 3: vstenv

If you do not want to manage system Wine versions at all, community projects such as **vstenv** package the Wine and bridge stack inside a Flatpak environment. Check your DAW's documentation first, because Flatpak sandboxing can restrict access to external plugin directories.

## Common issues and troubleshooting

### Plugin window is blank or clicks are offset

This usually means yabridge is running on Wine 9.22 or newer, or a Direct3D-based plugin needs DXVK in its Wine prefix (`winetricks dxvk`, or `dxvk1092` on older GPUs). Switch to **vstbridge**, pin yabridge to Wine 9.21, or test the plugin in an XWayland window.

### Plugin managers and copy protection

Free and drag-and-drop Windows plugins usually work with little effort. Commercial license managers such as **Native Access**, **iLok**, or **Waves Central** are the main source of trouble in Wine:

- Keep a backup of working Wine prefixes before updating a license manager.
- Some installers download temporary `.iso` images that fail to mount inside Wine. Extracting the installer manually from the downloaded image often works around this.
- If a manager opens once after installation and fails on later launches, check whether its background helper service stopped in the Wine prefix or check the [LinuxMusicians forum](https://linuxmusicians.com/) for the exact Wine runner version that works for that vendor.

### Older plugins crashing on multi-NUMA CPUs

On multi-die CPUs such as older AMD Threadripper systems, some 10-year-old Windows plugins crash under Wine across NUMA nodes. Pinning that specific plugin's Wine loader to a single NUMA node with `numactl --cpunodebind=0 --membind=0` fixes the crash without changing system-wide settings.

## Need help?

Share your DAW, Wine version, and bridge setup in [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188) or the [Ubuntu Studio Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com). Community notes and real-world test reports from users are also collected in [Discourse #93543](https://discourse.ubuntu.com/t/running-windows-audio-plugins-yabridge-vstbridge-on-ubuntu-studio/93543).
