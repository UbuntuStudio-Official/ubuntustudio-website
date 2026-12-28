---
title: "Get Newer Apps on 26.04 LTS"
topic: "Getting started"
weight: 25
summary: "Install a newer version of an app from Ubuntu Backports, and go back if something does not work."
---

Ubuntu Studio 26.04 LTS gets security and bug fixes, but its apps mostly stay on the version they had at release. This keeps your computer predictable while you work on a project. This page shows how to install a newer version of an app, and how to go back to the original one.

## Ways to get newer apps

| Way | What you get | Good for |
|---|---|---|
| [Ubuntu Backports](#update-an-app-from-ubuntu-backports) **(recommended)** | A newer version from Ubuntu itself | Most people |
| [Snap, Flatpak, or AppImage](#other-ways) | An app that works separately from your system | Apps that are not in Backports |
| [Newer Ubuntu Studio](#other-ways) | A whole new system | People who want everything new |

**Ubuntu Backports** is a part of Ubuntu with newer versions of some apps. It is already on, but **your system does not tell you about these versions and does not install them by itself**.

You install the newer version once, with the command on this page. After that, the next versions of this app from Backports come together with your system updates. Your other apps stay as they are.

### What we recommend

1. If your apps do what you need, keep the original versions.
2. If you need a newer version of an app, look in Ubuntu Backports first.
3. If it is not there, wait for it if you can. We may already have a [test version in our PPA](/help/test-new-versions/), but do not use it on a computer you need for work.
4. If you cannot wait, look at [other ways](#other-ways). Keep in mind that Snap and Flatpak apps may not see your plugins or external drives.

## Before you start

- **Make a copy of your projects.** A new version can convert them, and the old one may not open them after that. For darktable, also copy the folder `.config/darktable` from your home folder. It has your photo library.
- **Open a terminal.** You type all commands from this page there. If it asks for your password, type it and press **Enter**. You do not see the password while you type.

## Update an app from Ubuntu Backports

### 1. See what is there

These commands show all apps on your computer that have a newer version in Backports:

```bash
sudo apt update
apt list --upgradable -t resolute-backports
```

{{< image src="newer_apps_backports_list.png" alt="Terminal with a list of installed apps that have a newer version in resolute-backports" width=640 >}}

You only see the list, nothing changes yet. "Resolute" is the code name of Ubuntu 26.04.

If you see `(END)` at the bottom, press **Q** to close the list. If the lines are cut, make the terminal window wider and run the command again.

Look at the lines with `resolute-backports`. Other lines are your usual system updates. If your app is not in the list, it is not in Backports yet. See [what we recommend](#what-we-recommend).

### 2. Install the newer version

Our example is `lsp-plugins-lv2`, a set of audio plugins. For another app, use its name from the list, the part before the `/`. Close the app and run:

```bash
sudo apt install lsp-plugins-lv2/resolute-backports
```

{{< image src="newer_apps_install.png" alt="Terminal with two packages under Upgrading and the question Continue" width=640 >}}

Write down all names under **Upgrading** and **Installing**. You need them if you want to go back later. Then press **Y** and **Enter**.

## Go back to the original version

The original version is the one that comes with Ubuntu Studio 26.04 LTS, without Backports.

1. Remove everything that you wrote down. In our example, these are two names:

   ```bash
   sudo apt remove lsp-plugins-lv2 lsp-plugins-r3d-glx
   ```

2. Install the app again. Now you get the original version:

   ```bash
   sudo apt install lsp-plugins-lv2
   ```

Sometimes step 1 also removes a plugin that works only with this app. Write its name down too, and install it again after step 2.

If you do not have the names, this command shows everything on your computer that comes from Backports:

```bash
apt list --installed | grep bpo
```

{{< note >}}
**Before you press Y**, read what will be removed. If you see other apps that you use, press **N** and [ask us](/help/). Your projects are not deleted. If the new version already converted them, use the copy that you made.
{{< /note >}}

## Security updates

The Ubuntu Security Team does not check Backports. Security fixes come from the people who made the package, so they can take longer. This is why we recommend updating only the apps you need. You can read more on the [Ubuntu help page about Backports](https://help.ubuntu.com/community/UbuntuBackports).

## Other ways

- **Snap or Flatpak:** search for the app on [Snapcraft](https://snapcraft.io/) or [Flathub](https://flathub.org/). You can have it together with the version from Ubuntu Studio. It may not see your plugins or external drives.
- **AppImage:** one file that you download from the official website of the app and run. You update it yourself.
- **Newer Ubuntu Studio:** all apps are newer, but you need to upgrade the whole system again every few months. Take it from the [Download](/download/) page. Our [FAQ](/help/faq/) helps you choose.

We do not recommend PPAs from people you do not know. Ubuntu does not check them, and they can replace important parts of your system.

## If something goes wrong

**You see "Release 'resolute-backports' was not found".** The app is not in Backports, or there is a mistake in its name.

**You see "Unsatisfied dependencies" when you install.** The app needs other packages from Backports too. Try `sudo apt install -t resolute-backports` and the name of the app.

**You see "Unsatisfied dependencies" when you go back.** A part of the newer version is still installed. Find it with `apt list --installed | grep bpo`, remove it, and install the app again.

**The app does not start.** Start it from a terminal and send us the last lines that you see, or go back to the original version.

Still stuck? [Ask us](/help/).

## Help us test

Before we send a new version to Backports, we test it in our own PPA. If you have a second computer or a virtual machine, you can [help us test new versions](/help/test-new-versions/).
