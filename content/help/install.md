---
title: "Install Ubuntu Studio"
aliases:
  - /help/content/setups/05-installation/
topic: "Install and update"
weight: 17
summary: "Install Ubuntu Studio from your USB stick, step by step."
---

You need a [bootable USB stick](/help/bootable-usb/) and a computer that meets the [system requirements](/download/#requirements). The pictures show Ubuntu Studio 26.04 LTS. Other versions can look a little different.

{{< note >}}
**Back up your files first.** Copy everything you want to keep to another drive or to the cloud. One wrong choice on the disk screen can erase your whole computer.
{{< /note >}}

## Start the installer

1. [Start your computer from the USB stick](/help/bootable-usb/#start-from-the-usb-stick).
2. In the first menu, keep **Try or Install Ubuntu Studio** and press **Enter**.
3. The installer opens by itself. Choose your language and keyboard layout.
4. Connect to the internet if you can. If the installer offers an update for itself, click **Update now**.
5. Choose **Install Ubuntu Studio** and click **Next**.

{{< image src="install_2604_try.png" alt="Installer window with two choices: Install Ubuntu Studio and Try Ubuntu Studio" width=640 >}}

Want to look around first? Choose **Try Ubuntu Studio**. Nothing on your computer will change. To install it later, start from the stick again.

## Choose what to install

1. On **Type of installation**, keep **Interactive installation**.
2. On **Applications**, choose how much you want:
   - **Ubuntu Studio Desktop** installs our apps for audio, graphics, video and photography. This is the best choice for most people. Publishing apps, such as Scribus and Calibre, are not included. You can add them later with [Ubuntu Studio Installer](/help/ubuntu-studio-installer/).
   - **Ubuntu Studio Desktop (minimized)** installs only the basics. You can add the apps you need later in the same way.

{{< image src="install_2604_apps.png" alt="Applications screen with the minimized and the full installation" width=640 >}}

3. The next screen offers extra software that is not open source. Both boxes are empty at first:
   - Tick the first one if you have an NVIDIA graphics card, or if your Wi-Fi does not work.
   - Tick the second one for more media formats, such as MP3 and MP4.

{{< image src="install_2604_drivers.png" alt="Screen with two boxes: graphics and Wi-Fi software, and additional media formats" width=640 >}}

## Choose the disk

Take your time here, this is the most important step. If you have Windows and want to keep it, read [Keep Windows](#keep-windows) first.

{{< image src="install_2604_disk.png" alt="Disk setup screen with Erase disk and install Ubuntu Studio, and Manual installation" width=640 >}}

- **Erase disk and install Ubuntu Studio** deletes everything on the disk, Windows and your files included. Choose it only if you do not need anything on that disk. If you have more than one disk, check that you picked the right one.
- **Manual installation** is for people who know how to set up partitions.

After that you can encrypt the disk. **No encryption** is the simple choice. **Encrypt with a passphrase** protects your files if someone steals your computer, but you type the passphrase every time you turn it on. If you forget it, you lose your files.

### Keep Windows

If the installer finds Windows, it can also offer to install Ubuntu Studio next to it.

- In Windows, check if **BitLocker** or **Device encryption** is on. If it is, save your recovery key somewhere outside this computer. The installer may ask you to turn encryption off in Windows first.
- If you do not see an option to install next to Windows, stop and close the installer. **Do not choose Erase disk**, it deletes Windows. [Ask us for help](/help/) instead.

## Finish the installation

1. Create your account and choose your time zone.
2. On **Ready to install**, read the list once more, above all the disk. Until you click **Install**, you can still go back.

{{< image src="install_2604_review.png" alt="Ready to install screen with a list of all choices and the Install button" width=640 >}}

3. Click **Install** and wait.
4. When you see **Installation complete**, click **Restart now**.
5. When the screen says **Please remove the installation medium**, take out the USB stick and press **Enter**.

## The first start

Log in with your new account. Ubuntu Studio asks you to restart once more to finish the audio setup. This is normal.

Then go on with [Getting Started](/help/getting-started/) to check your sound and open your first project.
