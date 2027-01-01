---
title: "Latest Versions from Our Testing PPA"
linkTitle: "Install the Newest Apps (Testing PPA)"
topic: "Install and update"
weight: 26
summary: "Try a newer version of an app from the Ubuntu Studio Testing PPA using Ubuntu Studio Installer or the terminal, and go back if needed."
---

Sometimes we build a newer version of an app for Ubuntu Studio 26.04 LTS. It can be an important new release, or an app that our users asked for. We put it in our Testing PPA first, so people can try it. If it works well, we want to send it to [Ubuntu Backports](/help/backports/) for everyone.

A PPA is an extra software source that you turn on yourself. You can test apps from it in two ways: using **Ubuntu Studio Installer** or manually in the **terminal**. Our example is **darktable**, but the steps are the same for every app.

{{< note >}}
**These are unofficial packages.** They are built by the Ubuntu Studio team in our PPA and have not been reviewed for the official Ubuntu archive yet. If you prefer official Ubuntu packages, see [Newer Apps via Ubuntu Backports](/help/backports/).
{{< /note >}}

## Before you start

- **See what is in the PPA now.** Open [the list of apps](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging). It changes often.
- **Make a copy of your projects.** A new version can convert them, and the old one may not open them after that. For darktable, also copy the folder `.config/darktable` from your home folder. It has your photo library.

## Way 1: Using Ubuntu Studio Installer

This is the easiest way. Ubuntu Studio Installer keeps the Testing PPA at low priority, so your normal system updates never switch other apps to test versions on their own.

{{< note >}}
This method requires **Ubuntu Studio Installer 3.0**. It is a test version for now, so [install it first](/help/test-our-apps/). For all steps with more pictures, see [Testing PPA](/help/add-remove-apps/#testing-ppa) on the Installer 3.0 page.
{{< /note >}}

1. Open **Ubuntu Studio Installer** and go to **System -> Testing PPA** in the left sidebar.
2. Click **Enable PPA** and enter your password when asked.
3. Find the app you want to test and click **Update**, then click **Apply changes** at the bottom right and confirm in **Review changes**.

{{< image src="newer_apps_installer_ppa_enabled.png" alt="Ubuntu Studio Installer showing Testing PPA enabled with darktable 5.8.0 and OBS Studio 33.0.3 available to update" width=640 >}}

### Go back to the original version in Installer

1. Open **System -> Testing PPA**. Installed test versions show a **Testing build** badge.
2. Click **Switch to stable** next to the app, then click **Apply changes** to downgrade back to the original Ubuntu 26.04 LTS version.
3. When you finish testing, click **Disable PPA** to remove the PPA and its pin file.

{{< image src="newer_apps_installer_ppa_revert.png" alt="Ubuntu Studio Installer showing darktable with a Testing build badge and a Switch to stable button" width=640 >}}

## Way 2: Using the terminal

Open a terminal. Copy the commands below and paste them there with **Ctrl+Shift+V**. If it asks for your password, type it and press **Enter**. You do not see the password while you type.

### Install one app

This is the safest terminal method. Only one app changes, and the rest of your system stays as it is. For another app, use its name instead of `darktable`.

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

### Update all your apps

This updates all apps that you already have and that are in the PPA. It does not install new apps. The PPA stays on, so you also get future updates from this PPA together with your regular system updates.

```bash
sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
sudo apt upgrade
```

{{< image src="newer_apps_ppa_all.png" alt="Terminal with darktable under Upgrading and the question Continue" width=640 >}}

Press **Y** and **Enter** to install. You may see other names in the list too. These are your usual system updates.

### Go back to the original version in the terminal

The original version is the one that comes with Ubuntu Studio 26.04 LTS.

#### One app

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

#### All apps

These commands bring back the original versions and turn the PPA off. Read the list before you press **Y**:

```bash
sudo apt install ppa-purge
sudo ppa-purge ppa:ubuntustudio-ppa/backports-staging
```

{{< image src="newer_apps_purge.png" alt="Terminal with darktable under the packages that will be downgraded" width=640 >}}

To check the result, run `apt list --installed | grep '~ppa'`. If one of your apps is still in the list, use [the steps for one app](#one-app).

## Tell us how it works

Open a copy of a real project, save it, and open it again. Try your plugins and the devices you use, for example an audio interface, a camera, or a drawing tablet.

Then write to us in [Matrix](https://matrix.to/#/#ubuntustudio:ubuntu.com) or on [Ubuntu Discourse](https://discourse.ubuntu.com/c/flavors/ubuntustudio/188). Tell us the app, its version, and what works or does not work. "It works" helps too.

## Ask for an app

Do you need a newer version of an app that is not in the PPA? Post a request in our [26.04 LTS Backports Megathread](https://discourse.ubuntu.com/t/26-04-lts-backports-megathread/93724) on Ubuntu Discourse, or write to us in [Matrix](https://matrix.to/#/#ubuntustudio:ubuntu.com). Tell us which app and version you need, and what you need it for. We cannot build everything, but it helps us choose what to do next.
