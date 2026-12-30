---
title: "Monitor Colors and ICC Profiles"
topic: "Graphics"
weight: 20
summary: "Give your monitor a color profile, set up Krita, GIMP and darktable to match, and measure your monitor with DisplayCAL."
---

Your photo looks fine on your screen, but on another one it is too red or too dark? Every monitor shows colors a bit differently. A **color profile** (a file that ends in `.icc` or `.icm`) tells the system how your monitor does it, so the system can correct the colors.

This page shows how to set a profile, what to choose in **Krita**, **GIMP** and **darktable**, and how to measure your own monitor. It is for **Ubuntu Studio 26.04 LTS**.

{{< note >}}
**The most important rule:** set the profile of your monitor in System Settings and nowhere else. If you also choose it in Krita or GIMP, the colors are corrected twice and look wrong.
{{< /note >}}

## Do you need this?

- **You draw or edit photos for the web, and your colors look fine.** You can leave everything as it is.
- **You print, work for clients, or your screen looks too colorful.** A profile helps.
- **You need colors you can really trust.** Then measure your monitor with a colorimeter, a small device that you put on the screen. [How to do it](#measure-your-own-monitor).

## Get a profile

There are three ways, from the simplest to the best:

1. **Built-in** - the monitor tells the system about its colors. You do not need a file. Not every monitor supports it, and the values are not always exact.
2. **From the manufacturer** - look for your model on the website, on the page with drivers. Sometimes the `.icc` or `.icm` file is inside a driver for Windows, in a `.zip` file. This profile is made for the model, not for the monitor on your desk.
3. **Measured** - you make a profile of your own monitor with a colorimeter. This is the best one.

Do not use a profile from somebody else with the same monitor. Two monitors of the same model can look different.

## Set the profile

1. Save the profile in a folder where it can stay, such as **Documents**. Do not delete or move the file later, because the system needs it.
2. Open **System Settings**, click **Display & Monitor** and then **Display Configuration**.
3. If you have more than one monitor, click the right one at the top. Each monitor has its own profile.
4. Open the list **Color profile** and choose **ICC profile**. If you want to try the profile from the monitor, choose **Built-in**. It is gray if your monitor does not support it.

   {{< image src="color_profile_list.png" alt="Display Configuration with the list Color profile open" width=640 >}}

5. Click the button next to the empty field and choose your file.

   {{< image src="color_profile_file.png" alt="Window to choose the ICC profile" width=640 >}}

6. In **Color accuracy**, choose **Prefer color accuracy**. It needs a bit more power from your graphics card. If your computer gets slow, go back to **Prefer efficiency**.
7. Leave **sRGB color intensity** at **0%**. Higher values make colors stronger, but not correct.

   {{< image src="color_profile_set.png" alt="Display Configuration with an ICC profile and Prefer color accuracy" width=640 >}}

8. Click **Apply**, and then **Keep** in the small window. If you do not click it in time, the old setting comes back.

The colors change right away. It can look strange for the first few minutes, often a bit less colorful. This is normal. Your eyes get used to it.

To turn the profile off, choose **None** in the list **Color profile**.

## Turn off Night Light

**Night Light** makes the screen warmer in the evening. This is nice for reading, but not for work with colors. Click **Night Light** on the left and set **Switching times** to **Always off**, or turn it off while you work.

{{< image src="color_night_light.png" alt="Night Light settings with Always off" width=640 >}}

Also turn off things like *dynamic contrast*, *eco mode* or *automatic brightness* in the menu of your monitor.

## Check your apps

The system already corrects the colors for your monitor. The apps should send normal **sRGB** colors and leave the rest to the system. In Krita and GIMP this is the default, so you only need to check it.

### Krita

1. Click **Settings**, **Configure Krita...** and **Color Management**.
2. Open the **Display** tab.
3. **Use system monitor profile** should be off, and your screen should have the profile **sRGB-elle-V2-srgbtrc.icc**.

{{< image src="color_krita.png" alt="Color Management in Krita with the sRGB profile for the screen" width=640 >}}

Do not choose the profile of your monitor here, even if an older guide says so. This was right in the past, but not in Ubuntu Studio 26.04.

### GIMP

1. Click **Edit** and **Preferences**, and then **Color Management** on the left.
2. **Monitor profile** should be **None**, and **Try to use the system monitor profile** should be off.

{{< image src="color_gimp.png" alt="Color Management in GIMP with Monitor profile set to None" width=640 >}}

### darktable

1. Right-click the small monitor icon at the bottom, on the right side below the photos.
2. In **display profile**, choose **sRGB (web-safe)**.

{{< image src="color_darktable.png" alt="darktable with the display profile sRGB (web-safe)" >}}

{{< note >}}
This is for darktable 5.4, the version in Ubuntu Studio 26.04. From version 5.8, darktable works together with the system. If you have a newer version, leave **system display profile**.
{{< /note >}}

## Measure your own monitor

For this you need a colorimeter, for example from Calibrite, X-Rite or Datacolor. We did not have one for this page, so we show the settings, but we could not test the measurement itself.

### Install DisplayCAL from Flathub

DisplayCAL is already in the menu of Ubuntu Studio 26.04, but this version does not start. It does not work with the Python version in 26.04. Use the version from Flathub:

```bash
sudo apt install flatpak
sudo flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
sudo flatpak install flathub net.displaycal.DisplayCAL
```

It needs about 1.6 GB of disk space, because it brings everything it needs, and the download can take a few minutes. Then start it with this command:

```bash
flatpak run net.displaycal.DisplayCAL
```

After you log out and in again, you also find it in the application menu. If you see DisplayCAL there twice, one of them is the old version that does not start.

### Before you measure

1. Turn the monitor on at least 30 minutes before.
2. In **Display Configuration**, set **Color profile** to **None**. This is important. If there is a profile, the new one will be wrong.
3. Turn off **Night Light** and **HDR**.
4. Set **Scale** to **100%** if you can. With other values the color patches can be in the wrong place.
5. Set the brightness of the monitor to a level that is good for your room, and do not change it later.

### Set up DisplayCAL

1. Connect the colorimeter and open DisplayCAL. It should show up under **Instrument**. If it does not, click the round arrow next to the monitor.

   {{< image src="color_displaycal.png" alt="DisplayCAL with the monitor and the instrument" width=640 >}}

2. Open the **Calibration** tab.
3. Turn off **Interactive display adjustment** and set **Tone curve** to **As measured**.
4. The button at the bottom now says **Profile only**. This is what you want. The system makes the correction itself, so DisplayCAL only needs to measure.

   {{< image src="color_displaycal_calibration.png" alt="Calibration tab with Tone curve As measured and the button Profile only" width=640 >}}

5. Click **Profile only**. If DisplayCAL asks about calibration corrections, turn off the option to embed them in the profile.
6. Put the colorimeter on the screen where DisplayCAL shows the window, and start. It takes from a few minutes to more than half an hour. Do not move other windows over the test window during this time.

### Use the new profile

When the measurement is done, do not install the profile in DisplayCAL. Copy it to your documents:

```bash
cp ~/.var/app/net.displaycal.DisplayCAL/data/DisplayCAL/storage/*/*.icc ~/Documents/
```

Then set it in System Settings, as shown in [Set the profile](#set-the-profile).

Monitors change with time. If color is important for your work, measure again every few months.

## Save pictures with the right colors

- **For the web and for other people**, save or export in **sRGB**. It looks right almost everywhere.
- **For print**, ask the print shop which profile they want before you start.
- If the app asks if it should **embed the color profile**, say yes. Then other programs know how to show the picture.

## If something does not look right

**The whole screen is too dark or has a strong color.** The profile is not good for your monitor. Set **Color profile** to **None** and try another one.

**Only Krita, GIMP or darktable look different from other apps.** The colors are probably corrected twice. Go through [Check your apps](#check-your-apps) again.

**The colors on my wide gamut monitor look less strong than before.** This is how it should be. Without a profile, normal pictures are too colorful on such a monitor. In 26.04, Krita, GIMP and darktable only use the sRGB range on the screen, so they do not show the extra colors of your monitor.

**Still stuck?** [Ask us](/support/) and tell us which monitor you have, where the profile is from and in which app you see the problem.
