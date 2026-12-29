---
title: "Test New Versions from Our PPA"
topic: "Install and update"
weight: 26
summary: "Try a newer version of an app from the Ubuntu Studio PPA, tell us how it works, and go back."
---

Sometimes we build a newer version of an app for Ubuntu Studio 26.04 LTS. It can be an important new release, or an app that our users asked for. We put it in our PPA first, so people can try it. If it works well, we want to send it to [Ubuntu Backports](/help/backports/) for everyone.

A PPA is an extra software source that you turn on yourself. This page shows how to install an app from it, and how to go back. Our example is **darktable**, but the steps are the same for every app.

{{< note >}}
**These are test versions.** Something may not work, so do not use them on a computer you need for work. If you only want a newer app, see [Get Newer Apps on 26.04 LTS](/help/backports/).
{{< /note >}}

## Before you start

- **See what is in the PPA now.** Open [the list of apps](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging). It changes often.
- **Make a copy of your projects.** A new version can convert them, and the old one may not open them after that. For darktable, also copy the folder `.config/darktable` from your home folder. It has your photo library.
- **Open a terminal.** Copy the commands from this page and paste them there with **Ctrl+Shift+V**. If it asks for your password, type it and press **Enter**. You do not see the password while you type.

## Install one app

This is the best way to test. Only one app changes, and the rest of your system stays as it is. For another app, use its name instead of `darktable`.

1. Turn the PPA on. Press **Enter** when it asks:

   ```bash
   sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
   ```

2. Close the app and install the test version:

   ```bash
   sudo apt install darktable
   ```

3. Write down all names under **Upgrading** and **Installing**. You need them if you want to go back later. Then press **Y** and **Enter**.

{{< image src="newer_apps_ppa_one.png" alt="Terminal with darktable under Upgrading and the question Continue" width=640 >}}

4. Turn the PPA off, so it does not update your other apps:

   ```bash
   sudo add-apt-repository --remove ppa:ubuntustudio-ppa/backports-staging
   ```

The test version stays installed. When the app comes to Ubuntu Backports, your system updates switch it to that version.

## Update all your apps

This updates all apps that you already have and that are in the PPA. It does not install new apps. The PPA stays on, so you also get the next test versions with your system updates. Do this only on a test computer or in a virtual machine.

```bash
sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
sudo apt upgrade
```

{{< image src="newer_apps_ppa_all.png" alt="Terminal with darktable under Upgrading and the question Continue" width=640 >}}

Press **Y** and **Enter** to install. You may see other names in the list too. These are your usual system updates.

## Tell us how it works

Open a copy of a real project, save it, and open it again. Try your plugins and the devices you use, for example an audio interface, a camera, or a drawing tablet.

Then write to us in [Matrix](https://matrix.to/#/#ubuntustudio:ubuntu.com) or on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188). Tell us the app, its version, and what works or does not work. "It works" helps too.

## Ask for an app

Do you need a newer version of an app that is not in the PPA? Post a request in our [26.04 LTS Backports Megathread](https://discourse.ubuntu.com/t/26-04-lts-backports-megathread/93724) on Ubuntu Discourse, or write to us in [Matrix](https://matrix.to/#/#ubuntustudio:ubuntu.com). Tell us which app and version you need, and what you need it for. We cannot build everything, but it helps us choose what to do next.

## Go back to the original version

The original version is the one that comes with Ubuntu Studio 26.04 LTS.

### One app

1. Remove all packages that you wrote down. In our example, there are two:

   ```bash
   sudo apt remove darktable darktable-lua-scripts
   ```

   Before you press **Y**, read the list under **Removing**. If you see plugins for this app, write their names down too. If you see other apps that you use, press **N** and [ask us](/help/).

2. Install the app again. The PPA must be off, as in step 4 of [Install one app](#install-one-app). If step 1 removed any plugins, add their names at the end:

   ```bash
   sudo apt install darktable
   ```

Your projects are not deleted. If the new version already converted them, use the copy that you made.

### All apps

These commands bring back the original versions and turn the PPA off. Read the list before you press **Y**:

```bash
sudo apt install ppa-purge
sudo ppa-purge ppa:ubuntustudio-ppa/backports-staging
```

{{< image src="newer_apps_purge.png" alt="Terminal with darktable under the packages that will be downgraded" width=640 >}}

To check the result, run `apt list --installed | grep '~ppa'`. If one of your apps is still in the list, use [the steps for one app](#one-app).
