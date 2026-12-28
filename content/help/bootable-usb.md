---
title: "Make a Bootable USB Stick"
aliases:
  - /help/content/setups/00-bootmedia/
topic: "Install and update"
weight: 15
summary: "Put Ubuntu Studio on a USB stick from Windows, macOS, or Ubuntu."
---

You need:

- a USB stick, 8 GB or larger
- the Ubuntu Studio file (ISO) from the [Download](/download/) page

{{< note >}}
**This erases everything on the USB stick.** Copy your files somewhere else first.
{{< /note >}}

## On Windows or macOS

We use balenaEtcher here because it is free and works the same way on both systems.

1. Download [balenaEtcher](https://etcher.balena.io/) and open it.
2. Plug in the USB stick.
3. Click **Flash from file** and choose the Ubuntu Studio ISO.
4. Click **Select target** and choose your USB stick. Check the name and size, so you do not pick another drive.
5. Click **Flash!** and wait until it is finished.

If Windows asks you to format the stick after that, click **Cancel**. If macOS says it cannot read the disk, click **Eject**. The stick is fine, these systems just cannot read it.

On Windows you can also use [Rufus](https://rufus.ie/). When it asks how to write the image, keep **Write in ISO Image mode**.

## On Ubuntu

1. Plug in the USB stick and open the **Disks** app. If you do not have it, install it with `sudo apt install gnome-disk-utility`.
2. Choose your USB stick on the left. Check the name and size, so you do not pick your system drive.
3. Open the menu with three dots and click **Restore Disk Image**.
4. Choose the Ubuntu Studio ISO, click **Start Restoring**, and confirm.
5. When it is finished, eject the stick.

## Start from the USB stick

1. Leave the stick in the computer and restart it.
2. Open the boot menu while the computer starts. The key is often **F12**, on some computers **Esc**, **F2**, or **F10**.
3. Choose the USB stick.
4. In the next menu, keep **Try or Install Ubuntu Studio** and press **Enter**.

The installer opens by itself. Choose **Try Ubuntu Studio** to look around without changing your computer. To install it, follow our [installation guide](/help/install/).

The stick works on PCs with an Intel or AMD processor and on Intel Macs. It does not work on Macs with Apple Silicon (M1 and newer).

## If it does not start

- Try another USB port, and plug the stick straight into the computer, not into a hub.
- If the screen stays black, start again and choose **Ubuntu Studio (safe graphics)**.
- Write the stick again, or try another one.
- Check that your download is complete, as shown below.

## Check your download (optional)

A long number called a checksum tells you if the file was downloaded without errors. Open a terminal in the folder with the ISO and run one command.

Windows (PowerShell):

```powershell
Get-FileHash ubuntustudio-{{< release "lts" "version" >}}-desktop-amd64.iso
```

macOS:

```bash
shasum -a 256 ubuntustudio-{{< release "lts" "version" >}}-desktop-amd64.iso
```

Ubuntu:

```bash
sha256sum ubuntustudio-{{< release "lts" "version" >}}-desktop-amd64.iso
```

If you downloaded another version, change the file name. Then click **Checksums** under your version on the [Download](/download/) page and open the `SHA256SUMS` file. The number next to your ISO must be the same. Capital letters do not matter. If it is different, download the ISO again.
