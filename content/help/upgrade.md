---
title: "Upgrade from Ubuntu Studio 24.04 LTS to 26.04 LTS"
linkTitle: "Upgrade from 24.04 to 26.04"
topic: "Install and update"
weight: 18
summary: "Move from 24.04 LTS to 26.04 LTS without a new installation: what to prepare, what to click, and how to fix the known issues."
---

Ubuntu Studio 24.04 LTS gets updates until April 2027. You can upgrade it to 26.04 LTS and keep your files, apps and settings. You do not need a USB stick.

The pictures are from a real upgrade of Ubuntu Studio 24.04.5 to 26.04.1. It took about 45 minutes on a fast connection. Plan more time if your computer or your internet is slower.

{{< note >}}
**Back up your files first.** Copy everything you want to keep to another drive or to the cloud. Do not start the upgrade just before an important project. Please also read the [known issues](#known-issues).
{{< /note >}}

## Before you start

- **Install all updates.** Open **Discover**, go to **Updates** and install everything. Then restart.
- **Check your free space.** The upgrade downloads almost 5 GB. Have at least 15 GB free.
- **Write down your extra software sources.** If you added PPAs or other sources, the upgrade turns them off. You can turn them on again later, if they support 26.04.
- **Connect your laptop to power** and close all apps.

## Start the upgrade

You see a notification that a new version is available. Click **Upgrade**.

{{< image src="upgrade_2604_notification.png" alt="Notification Upgrade available with the Upgrade button" >}}

If you do not see it, open **Konsole** from the application menu and run this command. It asks the same questions, but in the terminal:

```bash
do-release-upgrade
```

Enter your password. Then a window about the new version opens. Click **Upgrade**.

{{< image src="upgrade_2604_release.png" alt="Release Notes window with the buttons Upgrade and Cancel" >}}

## Answer the questions

The upgrade stops and waits when it has a question, so stay near your computer. You may not see all of these.

### Foreign packages

You may see this question even if you never added anything yourself. Click **Yes**. The button **No** is already selected, and it stops the upgrade.

{{< image src="upgrade_2604_foreign.png" alt="Question about the unofficial package go-mtpfs with the buttons Yes and No" >}}

If the list has apps that you installed from another source, they may not work after the upgrade until you install a new version.

### Start the upgrade

Now you see how much will change. This is the last moment when you can safely stop. Click **Start Upgrade**.

{{< image src="upgrade_2604_start.png" alt="Window with the number of packages and the button Start Upgrade" >}}

### Lock screen disabled

Click **Close**. The download does not start before you do this.

{{< image src="upgrade_2604_lock.png" alt="Message Lock screen disabled with the Close button" >}}

Now the download and the installation run by themselves. Do not turn off your computer.

{{< image src="upgrade_2604_progress.png" alt="Upgrade window with the list of steps and a progress bar" >}}

### Configuration file change

This question is about a settings file. If you never changed this file yourself, click **Replace**. If you changed it and want to keep your version, click **Keep**.

{{< image src="upgrade_2604_config.png" alt="Question about the file gdomap_probes with the buttons Keep and Replace" >}}

### Remove obsolete packages

These are old packages that 26.04 does not need. Click **Remove**.

{{< image src="upgrade_2604_obsolete.png" alt="Question Remove obsolete packages with the buttons Remove and Keep" >}}

### Restart

Click **Restart Now**.

{{< image src="upgrade_2604_restart.png" alt="Question Restart the system to complete the upgrade with the button Restart Now" >}}

## After the upgrade

Log in as usual. To check your version, run this command in Konsole:

```bash
lsb_release -ds
```

It should show Ubuntu 26.04.1 LTS or newer.

Then check your sound, your audio interface and the apps you use most. Some apps from 24.04 can be missing:

- **Quassel** and **Haruna** are still available. Install them again with Discover.
- **Synfig Studio** and **SooperLooper** are not available in 26.04.

## Known issues

We found two problems after the upgrade. Our team reported both and is working on getting them fixed. We will remove this section when the fixes are out.

### Windows have no title bar

You cannot move or close windows with the mouse, because the bar with the buttons is missing. The upgrade removes the old window theme, but your settings still use it.

{{< image src="upgrade_2604_nobar.png" alt="Discover window without a title bar and without the close button" width=640 >}}

To fix it, press **Alt + F2**, type `konsole` and press **Enter**. Then run this command:

```bash
plasma-apply-lookandfeel -a org.ubuntustudio-dark.desktop
```

The title bars come back at once. If you use the light theme, run this command instead:

```bash
plasma-apply-lookandfeel -a org.ubuntustudio.desktop
```

The command sets the standard Ubuntu Studio look again. If you changed your colors, icons or wallpaper, set them again after it.

You may then see the message **Some required themes are missing**. Click **Yes**, so that Firefox and other Snap apps match the rest of your desktop.

Details: [bug 2194842](https://bugs.launchpad.net/bugs/2194842)

### The computer starts with a wrong kernel

The upgrade can install a special Linux kernel for NVIDIA systems, also on computers without an NVIDIA card. Check it in Konsole:

```bash
uname -r
```

If the name ends with **generic**, everything is fine. If it ends with **nvidia-bos**, first check that the normal kernel is installed too:

```bash
ls /boot
```

Look for a file with a name like **vmlinuz-7.0.0-56-generic**. The numbers can be different. If there is no such file, stop here and [ask us](/help/). If it is there, remove the NVIDIA kernel:

```bash
sudo apt remove "linux-*nvidia-bos*" "linux-*nvidia-hwe*" "linux-*nvidia-lowlatency*"
```

Press **Y** and **Enter**.

Then you see a warning, because you are removing the kernel that is running now. You have the normal kernel, so you can continue. Press **Tab** to select **No**, and then **Enter**.

{{< image src="upgrade_2604_kernel.png" alt="Question Abort kernel removal with the answers Yes and No" >}}

Restart your computer and run `uname -r` again. Now the name should end with **generic**.

Details: [bug 2194846](https://bugs.launchpad.net/bugs/2194846)

## If something goes wrong

If the system does not start or too much is broken, a fresh installation is often faster than a repair. Your backup is important here, because a new installation can erase the disk. See [Install Ubuntu Studio](/help/install/).

Do you need help? [Ask us](/help/) and write what you see on the screen.
