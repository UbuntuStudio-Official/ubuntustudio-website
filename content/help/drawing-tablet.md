---
title: "Drawing Tablets"
topic: "Graphics"
weight: 10
summary: "Connect a Wacom, Huion, XP-Pen or other drawing tablet, set up the pen and the buttons, and check the pressure in Krita and GIMP."
---

This page shows how to connect a drawing tablet, set it up and check that Krita and GIMP feel how hard you press. In many cases you only plug the tablet in and start to draw.

It is for **Ubuntu Studio 26.04 LTS**.

{{< note >}}
**About the pictures:** we did not have a real tablet for this page, so we used a program that acts like a small Wacom Intuos. The writing was done by hand with a mouse and sent through this program. This is also why you see an orange message at the top of the settings in our pictures. With most tablets you will not see it. [What the orange message means](#you-see-an-orange-message).
{{< /note >}}

## Before you start: install updates

When Ubuntu 26.04 came out, the pen did not draw in Krita for many people. An update from November 2026 fixes this, so install all updates first:

```bash
sudo apt update
sudo apt full-upgrade
```

Then restart your computer.

To see if you have the fix, run this command:

```bash
apt policy xwayland
```

Look at the line **Installed**. It should say `2:24.1.10-1ubuntu0.1` or a newer version.

{{< image src="tablet_xwayland.png" alt="Terminal with the installed version of xwayland, 2:24.1.10-1ubuntu0.1" width=640 >}}

{{< note >}}
On forums you will find other fixes for this problem, such as an older `xwayland` package or a special command to start Krita. With this update you do not need them.
{{< /note >}}

## Connect the tablet

1. Connect the tablet with its USB cable. Do this the first time even if the tablet also has Bluetooth. It is easier to find a problem this way.
2. Do not install a driver from the website of the manufacturer yet. Ubuntu Studio already comes with drivers for most Wacom tablets and many Huion tablets, and other tablets often work too.
3. Hold the pen a little above the tablet and move it. The cursor on the screen should follow.

## Check the pen

1. Open **System Settings** and click **Drawing Tablet** in the list on the left. It is only there when a tablet is connected.
2. Click **Test Tablet...** in the top right corner.
3. Draw in the box on the left. Start with a light touch, then press harder.

{{< image src="tablet_test.png" alt="Tablet Tester with a handwritten letter S on the left and the pressure values on the right" width=640 >}}

Look at the number after **P** on the right. This is the pressure. It should go up when you press harder. **TX** and **TY** show the tilt of the pen. They stay at 0 if your pen does not support tilt.

If the pressure changes here, your tablet works. You can go straight to [Krita](#draw-in-krita), or change a few settings first.

## Choose the screen

Open the **Display** tab. **Map to screen** sets which screen the tablet draws on:

- **Follow the Current Screen** - the tablet uses the screen you work on. This is the default.
- **All Screens** - the tablet covers all your screens together.
- **The name of a screen** - the tablet always stays on this screen. Choose this if you have a pen display, a tablet with a screen in it, and pick that screen.

{{< image src="tablet_display.png" alt="Display tab with the list Map to screen open" width=640 >}}

If you have only one screen, you do not need to change anything.

### Circles look like eggs

This happens when your tablet and your screen have a different shape. The picture gets stretched.

1. In **Map to screen**, choose the name of your screen.
2. In **Mapped Area**, choose **Keep Aspect Ratio and Fit**.
3. Click **Apply**.

{{< image src="tablet_area.png" alt="Display tab with the list Mapped Area open" width=640 >}}

{{< image src="tablet_aspect.png" alt="Display tab with Keep Aspect Ratio and Fit selected" width=640 >}}

## Set up the pen

Open the **Pen** tab.

{{< image src="tablet_pen.png" alt="Pen tab with the mode, the two pen buttons and the pressure curve" width=640 >}}

- **Mode** - keep **Pen** for drawing. Every point on the tablet is then the same point on the screen. With **Mouse**, the pen works like a mouse.
- **Pen button 1** and **Pen button 2** - the buttons on the side of the pen. If you use Krita, leave them at **Application-defined**. [See why](#the-buttons-on-the-pen).
- **Pen Pressure** - how strong the line gets when you press.
- **Calibrate** - some pen displays let you calibrate the pen here. If the button says **Calibration Not Supported**, skip it.

### Make the pen softer or harder

Do you have to press too hard to get a thick line? Change the curve:

1. Take the small handle in the bottom left corner of the graph and drag it up. The line now bends up, and a light touch gives more pressure.
2. Click **Apply**.
3. Click **Test Tablet...** and try it.

{{< image src="tablet_curve.png" alt="Pen tab with the pressure curve bent up" width=640 >}}

If your lines get thick too fast, drag the handle to the right instead. To go back, click **Defaults** and then **Apply**. **Defaults** also resets the screen and the buttons.

## Set up the buttons on the tablet

If your tablet has buttons, you find them in the **Pad** tab. You can give each one a keyboard shortcut. Here is how to make a button for undo:

1. Open the **Pad** tab and click **Application-defined** next to the button you want to change.
2. Choose **Send keyboard key**.
3. Click **None** and press `Ctrl` + `Z` on your keyboard.
4. Click **OK** and then **Apply**.

{{< image src="tablet_pad_key.png" alt="Select Button Action window with the shortcut Ctrl+Z" width=640 >}}

{{< image src="tablet_pad.png" alt="Pad tab with Ctrl+Z on the first button" width=640 >}}

Now press the button in Krita. It takes back your last line.

Not sure which button is which? Set up one, try it, and then go on with the next.

These shortcuts work well in Krita:

| Shortcut | What it does |
| --- | --- |
| `Ctrl` + `Z` | Undo |
| `E` | Eraser on and off |
| `[` and `]` | Smaller and bigger brush |
| `M` | Flip the view like in a mirror |

## Draw in Krita

1. Open **Krita** from the application menu. The first start can take a minute or two, because Krita prepares its brushes.
2. Press `Ctrl` + `N` and click **Create**.
3. Choose a brush in **Brush Presets** on the right and draw. Press lightly, then harder.

{{< image src="tablet_krita.png" alt="Krita with the handwritten words Ubuntu Studio, with thinner and thicker lines" >}}

Lines that get thicker and darker when you press harder mean that everything works. If all lines look the same, try another brush first. Not every brush reacts to pressure.

### The buttons on the pen

Hold the pen above the canvas and press the side buttons. One of them opens a round menu with brushes and colors, right under the pen. Press the button again to close it.

{{< image src="tablet_krita_palette.png" alt="Round menu of Krita with brushes and a color wheel" >}}

This is why we leave the pen buttons at **Application-defined**. When we set a button to a right mouse click, the menu opened at the mouse cursor and not under the pen.

### Pressure settings in Krita

Krita has its own pressure curve. It is only for Krita and works on top of the one in System Settings. Change only one of them, or it gets hard to find out what does what.

1. Click **Settings** and **Configure Krita...**.
2. Click **Tablet settings** on the left.

{{< image src="tablet_krita_settings.png" alt="Tablet settings in Krita with the pressure curve and the button Open Tablet Tester" width=640 >}}

Click **Open Tablet Tester...** to see what Krita gets from your pen. Draw in the box and look at **P** again.

{{< image src="tablet_krita_tester.png" alt="Tablet Tester of Krita with a handwritten letter S and the pressure values" width=640 >}}

## Draw in GIMP

In GIMP, choose the **Paintbrush** and draw. The line gets thicker when you press harder.

{{< image src="tablet_gimp.png" alt="GIMP with the handwritten word Studio and a smiley" >}}

If it does not, look at the settings of the brush on the left. **Enable dynamics** should be on, with **Pressure Size** below it.

## If something does not work

### System Settings does not see the tablet

**Drawing Tablet** is not in the list, or the page says **No drawing tablets found**.

{{< image src="tablet_not_found.png" alt="Drawing Tablet page with the text No drawing tablets found" width=640 >}}

1. Try another USB port and another cable. Some cables only charge and do not send data. Connect the tablet to the computer itself, not through a hub.
2. Check if the computer sees the tablet at all:

   ```bash
   lsusb
   ```

   Look for the name of your tablet. Some tablets show only a number: `056a` is Wacom, `256c` is Huion and `28bd` is XP-Pen.

3. If the tablet is not in this list, the problem is the cable, the port or the tablet, not your settings.
4. If it is in the list, but the pen does not work, go to [Your tablet needs another driver](#your-tablet-needs-another-driver).

### The pen works in System Settings, but not in Krita

Install all updates and restart your computer, as shown in [Before you start](#before-you-start-install-updates).

### You see an orange message

The message says: **This device is managed by a user-space driver that you installed.** You see it if you installed a driver from Huion or XP-Pen, or OpenTabletDriver. Set up the tablet in the program of that driver and leave the page in System Settings alone. If you change settings in both places, they can get in each other's way.

If you installed the driver only because a website told you to, remove it, restart and try the tablet without it.

### Your tablet needs another driver

Is your tablet new or from a smaller brand, and the pen or the buttons do not work? You have two options:

- **OpenTabletDriver** is free and open source and supports tablets from many brands. First find yours in the [list of tablets](https://opentabletdriver.net/Tablets) and read the notes next to it. Then follow the [steps for Ubuntu](https://opentabletdriver.net/Wiki/Install/Linux).
- **The driver from the manufacturer**. Huion and XP-Pen have drivers for Linux on their websites. Check that yours works with **Wayland**, because Ubuntu Studio 26.04 uses it.

Use only one of them at a time.

{{< note >}}
OpenTabletDriver turns off the drivers that come with Ubuntu Studio for Wacom and Huion. If your tablet already works, do not install it.
{{< /note >}}

### Still stuck?

[Ask us](/support/) and tell us the name of your tablet, what `lsusb` shows and what you see in **Test Tablet...**. If you have a tablet that works well, or one that does not, tell us too. This helps us to make this page better.
