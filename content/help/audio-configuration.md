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

If you record live instruments, want lower latency, or hear clicks and crackling, click the **`pw`** widget in the system tray. For more settings, open **Ubuntu Studio Audio Configuration** from the application menu.

Is this your first recording? Start with [Audio Interface, MIDI and First Recording](/help/first-recording/).

## Which audio interfaces work?

Any **USB Class-Compliant** audio interface works plug-and-play in Ubuntu Studio with no extra drivers needed (for example: Focusrite Scarlett, Behringer UMC, PreSonus AudioBox, Audient, Steinberg UR, and most modern USB microphones). Interfaces that require proprietary Windows/macOS mixer apps for basic routing may have limited controls on Linux.

## Hearing clicks, pops, or crackling?

- Increase **Quantum** (buffer size, e.g. from `128` to `256` or `512`) when mixing or playing back heavy projects - click the **`pw`** widget in the system tray, or use **Ubuntu Studio Audio Configuration** on desktops without the widget.
- Plug your audio interface directly into a motherboard USB port instead of an unpowered hub.
- Switch your power profile to **Performance** while recording.
- Avoid running low-latency audio inside a virtual machine.

## Using Ubuntu Studio Audio Configuration

Open **Ubuntu Studio Audio Configuration** from the application menu. User-level audio settings (Quantum, Sample Rate, JACK options, Dummy Device) apply to your session without a password; system-wide changes (Kernel Boot Parameters, installing `ffado-tools`) ask for your administrator password.

### Ubuntu Studio 26.10 and newer (tabbed interface)

The window is organized into tabs:

{{< media-text src="audio_config_qt_2704_window.png" alt="Ubuntu Studio Audio Configuration - Audio tab" >}}
**Audio:**
- **PipeWire-JACK enabled**: Checked by default so JACK apps work directly through PipeWire. Only disable this if you specifically want legacy JACKd2 with QJackCtl.
- **Quantum** and **Sample Rate (Hz)**: On desktops without the system tray widget, pick values directly from the dropdowns (lower Quantum = less delay for live recording; higher Quantum = fewer clicks during mixing). Not all audio interfaces support every sample rate.
- **JACK Options** and **Self-Connect Mode**: Fine-tune how JACK clients connect and behave under PipeWire.
{{< /media-text >}}

{{< media-text side="right" src="pipewire_widget_2704_window.png" alt="PipeWire Settings (pw) widget in the system tray" >}}
**System tray `pw` widget:**
On Ubuntu Studio (KDE Plasma) and GNOME with the PipeWire Settings extension, **Quantum** and **Sample Rate** are managed directly from the **`pw`** widget in the system tray, so those dropdowns appear greyed out in the main app to avoid conflicts.
{{< /media-text >}}

{{< media-text src="audio_config_kernel_2704_window.png" alt="Ubuntu Studio Audio Configuration - Kernel tab" >}}
**Kernel:**
- Enable or disable low-latency kernel boot parameters (default is the first three: `preempt=full`, `threadirqs`, and `rcu_nocbs=all`; optional fourth: `nohz_full=all`).
- Requires your administrator password and a **reboot** to take effect.
{{< /media-text >}}

{{< media-text side="right" src="audio_config_dummy_2704_window.png" alt="Ubuntu Studio Audio Configuration - Dummy Device tab" >}}
**Dummy Device:**
- **Dummy device active**: Start or stop a virtual audio device for routing when no physical interface is connected.
- **Start dummy device at login**: Keep the dummy device running automatically on every login.
{{< /media-text >}}

- **FireWire** *(shown only when a FireWire controller is detected)*: Configure or remove FireWire (FFADO) integration with PipeWire (installs `ffado-tools` if needed).

### Ubuntu Studio 26.04 LTS (menu interface)

On Ubuntu Studio 26.04 LTS, the same features are shown as a menu list instead of tabs:

{{< image src="audio_config_menu.png" alt="Ubuntu Studio Audio Configuration on 26.04 LTS with a list of four options" width=500 >}}

- **Configure Current Audio Configuration**: On the standard Ubuntu Studio desktop, buffer size and sample rate are in the **`pw`** widget, and the app tells you to use it. Then it shows the JACK options. On desktops without the widget, you pick buffer size and sample rate here.
- **Change Kernel Boot Parameters**: Turn low-latency kernel options on or off (requires password and reboot).
- **START / STOP Dummy Audio Device**: Start or stop the virtual routing device and configure autostart at login.
- **DISABLE / ENABLE PipeWire-JACK**: Only needed if you want to switch to legacy native JACK via QJackCtl.
- **Configure FireWire (FFADO) Audio Device**: Shown when FireWire hardware is present.

### Version 3.0 for testing

Ubuntu Studio Audio Configuration 3.0 has a new window and fixes several errors of the old version. It is planned for Ubuntu Studio 27.04. You can already try it on 24.04 LTS, 26.04 LTS and the development version of 27.04. We took the pictures on Ubuntu Studio 26.04 LTS.

{{< note >}}
This is a test version from our PPA, not an official Ubuntu package. It comes together with **Ubuntu Studio Installer 3.0**, because both apps are in one package.
{{< /note >}}

#### Install it

1. Open **Konsole** and add our PPA. Press **Enter** when it asks:

   ```bash
   sudo add-apt-repository ppa:ubuntustudio-dev/ubuntustudio-installer
   ```

   {{< image src="audio3_ppa_add.png" alt="Terminal with the question Press Enter to continue" width=640 >}}

2. Install the new version:

   ```bash
   sudo apt install ubuntustudio-installer
   ```

   {{< image src="audio3_ppa_install.png" alt="Terminal after the installation of ubuntustudio-installer 3.0.0" width=640 >}}

3. Open **Ubuntu Studio Audio Configuration** from the application menu.

#### What you can set

After each change, click **Apply** at the bottom. **Reset to recommended** brings back our settings for the open page.

**Sound** shows the buffer size, the sample rate and the delay. On the standard Ubuntu Studio desktop, you change them in the **`pw`** widget. There are two more options:

- **Keep audio devices awake**: try it if your audio interface clicks or starts late after a few seconds of silence.
- **Switch sample rate automatically**: the sample rate follows your music, from 44.1 to 192 kHz.

{{< image src="audio3_sound.png" alt="Sound page of Ubuntu Studio Audio Configuration 3.0" width=640 >}}

**Connections** has the settings for JACK apps and the dummy device. Leave **Use PipeWire for JACK apps** on. Ardour, REAPER and other music apps need it.

{{< image src="audio3_connections.png" alt="Connections page of Ubuntu Studio Audio Configuration 3.0" width=640 >}}

**Kernel** has the options that help with low latency. The first three are on, and this is right for most people. You need to restart the computer after a change.

{{< image src="audio3_kernel.png" alt="Kernel page of Ubuntu Studio Audio Configuration 3.0" width=640 >}}

#### Go back to the old version

1. If you turned on options on the **Sound** page, click **Reset to recommended** and **Apply** there. The old version cannot turn them off.
2. Run these commands in **Konsole**. Press **Y** when it asks:

   ```bash
   sudo apt install ppa-purge
   sudo ppa-purge ppa:ubuntustudio-dev/ubuntustudio-installer
   ```

   {{< image src="audio3_ppa_purge.png" alt="Terminal with ubuntustudio-installer in the list of packages that will be downgraded" width=640 >}}

This brings back the version from Ubuntu and turns the PPA off. Does it work for you, or did you find an error? Tell us in the [testing topic on Ubuntu Discourse](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714).

## Notes on Kernel Boot Parameters and Legacy Releases

- **Ubuntu Studio 24.10 and newer (including 26.04 LTS, 26.10, and 27.04)**: Ubuntu Studio uses the standard Ubuntu Generic kernel with low-latency boot parameters enabled by default (`preempt=full`, `threadirqs`, `rcu_nocbs=all`), replacing the older separate low-latency kernel.
- **Legacy 24.04 LTS note**: Switching back to PulseAudio/JACK via Studio Controls is deprecated and unsupported on 24.04 LTS, and removed in 24.10 and newer releases.

{{< next-bar
  label="Still stuck?"
  title="Ask the community or return to the setup guide"
  text="Post your audio interface model and Ubuntu Studio version on Ubuntu Discourse for fast help."
  primary_label="Help & Support" primary_url="help/"
  secondary_label="Back to Getting Started" secondary_url="help/getting-started/" >}}
