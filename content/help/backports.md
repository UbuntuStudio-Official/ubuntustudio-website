---
title: "Get Newer Apps on 26.04 LTS"
topic: "Getting started"
weight: 25
summary: "Update one app or several apps at once, and go back if something does not work."
---

Ubuntu Studio 26.04 LTS gets security and bug fixes, but its apps mostly stay on the version they had at release. This keeps your computer predictable while you work on a project. This page shows how to install newer versions, and how to go back to the original ones.

## Ways to get newer apps

| Way | What you get | Good for |
|---|---|---|
| [One app from Ubuntu Backports](#update-one-app-from-ubuntu-backports) **(recommended)** | A newer version from Ubuntu itself | Most people |
| [One app from our PPA](#update-one-app-from-our-ppa) | A newer version from the Ubuntu Studio team | Apps that are not in Backports yet |
| [All apps from our PPA](#update-all-apps-from-our-ppa) | All newer apps that we have, now and later | People who always want new versions |
| [Snap, Flatpak, or AppImage](#other-ways) | An app that works separately from your system | Apps that are not in Backports or our PPA |
| [Newer Ubuntu Studio](#other-ways) | A whole new system | People who want everything new |

**Ubuntu Backports** is a part of Ubuntu with newer versions of some apps. It is already on, but it does not install anything by itself.

**Our PPA** is an extra software source that the Ubuntu Studio team makes. We put newer apps there first, and later send them to Backports. We try each app on a fresh installation of 26.04 before we put it there.

### What we recommend

1. If your apps do what you need, keep the original versions.
2. If you need a newer version of one app, look in Ubuntu Backports first.
3. If it is not there, take this one app from our PPA.
4. Update all apps only if you have no urgent project.

## Before you start

- **Make a copy of your projects.** A new version can convert them, and the old one may not open them after that. For darktable, also copy the folder `.config/darktable` from your home folder. It has your photo library.
- **Open a terminal.** You type all commands from this page there. If it asks for your password, type it and press **Enter**. You do not see the password while you type.

## Update one app from Ubuntu Backports

Our example is `lsp-plugins-lv2`, a set of audio plugins. For another app, use its name instead, for example `darktable`.

First, check if Backports has a newer version:

```bash
sudo apt update
apt list -a lsp-plugins-lv2
```

{{< image src="newer_apps_list.png" alt="Terminal with two versions of the app, the newer one in resolute-backports" width=640 >}}

Look for a line with `resolute-backports`. "Resolute" is the code name of Ubuntu 26.04. If there is no such line, the app is not in Backports, so try [our PPA](#update-one-app-from-our-ppa).

If the line is there, close the app and run:

```bash
sudo apt install lsp-plugins-lv2/resolute-backports
```

{{< image src="newer_apps_install.png" alt="Terminal with two packages under Upgrading and the question Continue" width=640 >}}

Write down all names under **Upgrading** and **Installing**. You need them if you want to go back later. Then press **Y** and **Enter**.

## Update one app from our PPA

Check if the app is in [the list of apps in our PPA](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging). If it is there, close the app and run these three commands one by one. Our example is `darktable`:

```bash
sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
sudo apt install darktable
sudo add-apt-repository --remove ppa:ubuntustudio-ppa/backports-staging
```

The first command turns our PPA on. Press **Enter** when it asks. The second one installs the app:

{{< image src="newer_apps_ppa_one.png" alt="Terminal with darktable under Upgrading and the question Continue" width=640 >}}

Write down all names under **Upgrading** and **Installing**, then press **Y** and **Enter**. The third command turns the PPA off again, so it does not update your other apps. The new version of your app stays installed.

## Update all apps from our PPA

This updates every app on your computer that has a newer version in our PPA. The PPA stays on, so you also get the next versions together with your system updates. Do not do this in the middle of an important project.

Look at [the list of apps in our PPA](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging), then run:

```bash
sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
sudo apt upgrade
```

{{< image src="newer_apps_ppa_all.png" alt="Terminal with a list of apps under Upgrading and the question Continue" width=640 >}}

Press **Y** and **Enter** to install. You may see other names in the list too. These are your usual system updates.

## Go back to the original version

The original version is the one that comes with Ubuntu Studio 26.04 LTS, without Backports and our PPA.

### One app

1. Remove everything that you wrote down. In our example, these are two names:

   ```bash
   sudo apt remove lsp-plugins-lv2 lsp-plugins-r3d-glx
   ```

2. Install the app again. Now you get the original version:

   ```bash
   sudo apt install lsp-plugins-lv2
   ```

Sometimes step 1 also removes a plugin that works only with this app. Write its name down too, and install it again after step 2.

If you do not have the names, this command shows everything on your computer that comes from Backports or our PPA:

```bash
apt list --installed | grep bpo
```

### All apps

These commands bring back the original versions and turn our PPA off:

```bash
sudo apt install ppa-purge
sudo ppa-purge ppa:ubuntustudio-ppa/backports-staging
```

{{< image src="newer_apps_purge.png" alt="Terminal with the apps that go back to their original versions" width=640 >}}

Check the result with `apt list --installed | grep bpo`. If one of your apps is still in the list, use [the steps for one app](#one-app).

{{< note >}}
**Before you press Y**, read what will be removed. If you see other apps that you use, press **N** and [ask us](/help/). Your projects are not deleted. If the new version already converted them, use the copy that you made.
{{< /note >}}

## Good to know

- After you install an app from Backports, its next versions come together with your system updates.
- If you installed an app from our PPA and later it comes to Backports, your system updates switch it to the version from Backports.
- The Ubuntu Security Team does not check Backports and PPAs. Security fixes come from the people who made the package, so they can take longer.

## Other ways

- **Snap or Flatpak:** search for the app on [Snapcraft](https://snapcraft.io/) or [Flathub](https://flathub.org/). You can have it together with the version from Ubuntu Studio. It may not see your plugins or external drives.
- **AppImage:** one file that you download from the official website of the app and run. You update it yourself.
- **Newer Ubuntu Studio:** all apps are newer, but you need to upgrade the whole system again every few months. Take it from the [Download](/download/) page. Our [FAQ](/help/faq/) helps you choose.

We do not recommend PPAs from people you do not know. Ubuntu does not check them, and they can replace important parts of your system.

## If something goes wrong

**You see "Release 'resolute-backports' was not found".** The app is not in Backports, or there is a mistake in its name.

**You see "Unsatisfied dependencies" when you go back.** A part of the newer version is still installed. Find it with `apt list --installed | grep bpo`, remove it, and install the app again.

**The app does not start.** Start it from a terminal and send us the last lines that you see, or go back to the original version.

Still stuck? [Ask us](/help/). If you want to help us test newer apps, see [how to test new packages](/get-involved/development/testing/#testing-new-packages).
