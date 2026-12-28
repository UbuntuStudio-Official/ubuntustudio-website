---
title: "Get Newer Apps on 26.04 LTS"
topic: "Getting started"
weight: 25
summary: "Install newer versions of creative apps from Ubuntu Backports, and go back if something does not work."
---

Ubuntu Studio 26.04 LTS gets security and bug fixes, but its apps mostly stay on the version they had at release. This keeps your computer predictable while you work on a project.

Sometimes you need a newer version: for a new camera, a new plugin format, or a feature you miss. This page shows all the ways to get one, starting with the safest.

## Choose your way

| Way | Good for | Keep in mind |
|---|---|---|
| Stay on the LTS version | Projects with a deadline | You wait for new features |
| **Ubuntu Backports** | A newer version of one app, still from Ubuntu | Only some apps are there |
| Snap or Flatpak | Apps that are not in Backports | May not see your plugins or external drives |
| AppImage from the app's website | Trying a new version quickly | You update it yourself |
| Newer Ubuntu Studio | New versions of everything | Each version gets updates for only 9 months |
| Our testing PPA | Helping us test | Not for important work |

We recommend Backports first. It is part of Ubuntu, and you change only the app you choose.

{{< note >}}
**Back up your work first.** A new version can convert your projects or your photo library. The old version may not open them after that.
{{< /note >}}

## Make a backup

Close the app and copy your project folders to another drive. Some apps also keep important data in your home folder:

- **darktable**: `~/.config/darktable` has your photo library
- **OBS Studio**: `~/.config/obs-studio` has your scenes and settings

For example, for darktable:

```bash
cp -a ~/.config/darktable ~/darktable-backup
```

Ardour and Audacity keep the work in the project itself, so copy the whole session folder or the `.aup3` file.

## Install from Ubuntu Backports

Ubuntu Backports is an official Ubuntu repository with newer versions of some apps. For 26.04 LTS it is called `resolute-backports`, because `resolute` is the code name of 26.04.

We use `lsp-plugins-lv2` as the example, a set of audio plugins. For another app, change the name in every command.

### 1. Check that Backports is on

It is on by default. Open a terminal and run:

```bash
grep -r backports /etc/apt/sources.list.d/
```

If you see a line with `resolute-backports`, it is on. If you see nothing, open this file:

```bash
sudo nano /etc/apt/sources.list.d/ubuntu.sources
```

Find the line that starts with `Suites: resolute resolute-updates` and add `resolute-backports` at the end:

```
Suites: resolute resolute-updates resolute-backports
```

Save with **Ctrl+O** and **Enter**, and close with **Ctrl+X**. Do not change the line with `resolute-security`.

### 2. See what is there

```bash
sudo apt update
apt list --all-versions 2>/dev/null | grep resolute-backports
```

If your app is not in the list, it is not in Backports yet.

### 3. Look at the versions

```bash
apt-cache policy lsp-plugins-lv2
```

- **Installed** is the version you have now. **Write it down**, you need it if you want to go back.
- **Candidate** is the version Ubuntu would install by default.
- The line with `resolute-backports` shows the newer version.

{{< image src="backports_2604_policy.png" alt="Terminal with the normal version 1.2.27-1 installed and the newer version 1.2.35-1~bpo26.04.1 in resolute-backports" width=640 >}}

The number `100` next to the backport is its priority. Normal packages have `500`. This is why a backport never installs by itself.

### 4. Install it

```bash
sudo apt install lsp-plugins-lv2/resolute-backports
```

{{< image src="backports_2604_install.png" alt="Terminal with two packages under Upgrading and the question Continue" width=640 >}}

Apt can also update other packages that belong to the app. Here it is `lsp-plugins-r3d-glx`. Read the list before you press **Y**. If apt wants to remove apps you use, press **N** and [ask us](/help/).

If apt says that some packages cannot be installed, try this command. It can also take other needed packages from Backports:

```bash
sudo apt install -t resolute-backports lsp-plugins-lv2
```

### 5. Check it

Run `apt-cache policy lsp-plugins-lv2` again. **Installed** should end with `~bpo26.04.1` or a similar number. Then open a **copy** of a project and try the things you use most.

## What happens with updates

- Your other apps stay on their normal versions.
- When a newer backport of this app comes out, you get it with your normal updates.
- The Ubuntu Security Team does not look after Backports. Fixes come from the people who made the backport, so they can take longer.

If you want to stay on exactly this version, for example until a project is done:

```bash
sudo apt-mark hold lsp-plugins-lv2
```

While the package is on hold, it gets no updates at all, also no security fixes. To remove the hold:

```bash
sudo apt-mark unhold lsp-plugins-lv2
```

## Go back to the normal version

First, find everything you have from Backports:

```bash
apt list --installed 2>/dev/null | grep bpo26.04
```

One app can have several packages, for example `lsp-plugins-lv2` and `lsp-plugins-r3d-glx`. They must go back together, in one command.

Then look up the normal version of each package:

```bash
apt-cache policy lsp-plugins-lv2
```

Take the highest version that has `500` next to it, and write it after each package:

```bash
sudo apt install \
  lsp-plugins-lv2=1.2.27-1 \
  lsp-plugins-r3d-glx=1.2.27-1
```

{{< image src="backports_2604_rollback.png" alt="Terminal with both packages under Downgrading and the question Continue" width=640 >}}

Your packages should be under **Downgrading**. This is what you want. After that your normal updates will not bring the backport back.

Sometimes a package exists only in Backports and has no version with `500`. Put a minus after its name, and apt removes it: `sudo apt install APP=VERSION PACKAGE-`.

If the new version already changed your projects or library, use your backup.

{{< note >}}
Guides on the web often say `sudo apt install APP/resolute`. This does **not** go back from a backport. Apt answers that you already have the newest version.
{{< /note >}}

## Other ways

### Snap and Flatpak

Both install an app next to your system, and it can be newer than the Ubuntu version. Search for the app on [Snapcraft](https://snapcraft.io/) or [Flathub](https://flathub.org/).

- The app runs with limited access. It may not see your LV2 and VST plugins, external drives, or some devices until you allow it.
- It keeps its own settings, so your old settings do not appear there by themselves.
- You can have both versions at once. Check which one you open, and do not open the same project in both.

For audio apps with many plugins, the normal Ubuntu package is usually the easier choice.

### AppImage

Some apps offer an AppImage on their own website. It is one file that you download and run. Your installed version stays, but both can use the same settings, so make a backup first. Download it only from the official website of the app.

### Newer Ubuntu Studio

If you want new versions of everything, take the newest Ubuntu Studio from the [Download](/download/) page. You need to upgrade again every few months. Our [FAQ](/help/faq/) helps you choose.

### PPAs from other people

A PPA is a repository that anyone can make. Ubuntu does not check it, and one PPA can replace many packages on your computer. It can also cause problems when you upgrade to the next Ubuntu. We do not recommend this for a computer you work on.

## If something goes wrong

**Apt says "is already the newest version".** You probably left out `/resolute-backports`. If you did not, the app is not in Backports. Look at the list from step 2.

**Apt says "Unsatisfied dependencies" when you go back.** One package of the app is missing in your command. Find them all with `apt list --installed 2>/dev/null | grep bpo26.04`.

**The app does not start after the update.** Start it from a terminal and read the last lines. Send them to us, or go back to the normal version.

**You found a bug in a backport.** Run `ubuntu-bug` with the package name, for example `ubuntu-bug lsp-plugins-lv2`.

Still stuck? [Ask us](/help/). Tell us the app, the output of `apt-cache policy`, and what you did.

## Help us test

We test new versions in our own PPA before they go to Backports. If you have a second computer or a virtual machine, see [how to test new packages](/get-involved/development/testing/#testing-new-packages).
