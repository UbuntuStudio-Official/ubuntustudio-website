---
title: "Get Newer Apps on 26.04 LTS"
topic: "Getting started"
weight: 25
summary: "Update one app or get all our newer apps at once, and go back if something does not work."
---

Ubuntu Studio 26.04 LTS gets security and bug fixes, but its apps mostly stay on the version they had at release. This keeps your computer predictable while you work on a project. If you need newer versions, you can update one app or all the apps we have.

## What do you want?

| You want | Do this |
|---|---|
| A newer version of **one app** | [Update one app](#update-one-app) |
| **All newer apps** that we have | [Update all apps](#update-all-apps) |
| The **old version** back | [Go back](#go-back-to-the-normal-version) |
| An app that is not here | [Other ways](#other-ways) |

If you are not sure, update one app. The rest of your system stays as it is.

{{< note >}}
**Make a copy of your projects first.** A new version can convert them, and the old one may not open them after that. For darktable, also copy the folder `.config/darktable` from your home folder. It has your photo library.
{{< /note >}}

## Update one app

Open a terminal and check where the newer version is. Our example is `lsp-plugins-lv2`, a set of audio plugins. Use the name of your app instead, for example `darktable`.

```bash
sudo apt update
apt list -a lsp-plugins-lv2
```

{{< image src="newer_apps_list.png" alt="Terminal with two versions of the app, the newer one in resolute-backports" width=640 >}}

### If you see "resolute-backports"

The newer version is in Ubuntu Backports, a part of Ubuntu. This is the best way. Close the app and run:

```bash
sudo apt install lsp-plugins-lv2/resolute-backports
```

{{< image src="newer_apps_install.png" alt="Terminal with two packages under Upgrading and the question Continue" width=640 >}}

Write down the names under **Upgrading** and **Installing**, you need them if you want to go back. Then press **Y** and **Enter**.

### If you do not see it

Look in [our PPA](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging). We put newer apps there first, and later send them to Backports. We test each one on a clean system, but it is still newer and less tested than the normal version. If your app is there, run these commands one by one. The example is `darktable`:

```bash
sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
sudo apt install darktable
sudo add-apt-repository --remove ppa:ubuntustudio-ppa/backports-staging
```

{{< image src="newer_apps_ppa_one.png" alt="Terminal with darktable under Upgrading and the question Continue" width=640 >}}

Here too, write down the names under **Upgrading** and **Installing**. The last command turns the PPA off, so it does not update your other apps. Your new version stays.

## Update all apps

This installs the newer version of every app that you have and that is in our PPA. Later you get more of them with your normal updates. Do not do this in the middle of an important project.

[See what is in the PPA now](https://launchpad.net/~ubuntustudio-ppa/+archive/ubuntu/backports-staging), then run:

```bash
sudo add-apt-repository ppa:ubuntustudio-ppa/backports-staging
sudo apt upgrade
```

{{< image src="newer_apps_ppa_all.png" alt="Terminal with a list of apps under Upgrading and the question Continue" width=640 >}}

Read the list, then press **Y** and **Enter**. The list can also have normal Ubuntu updates.

## Go back to the normal version

### One app

1. Remove the packages that you wrote down. For our example:

   ```bash
   sudo apt remove lsp-plugins-lv2 lsp-plugins-r3d-glx
   ```

2. Install the app again. Now you get the normal version. If step 1 also removed a plugin of this app, add its name to the command:

   ```bash
   sudo apt install lsp-plugins-lv2
   ```

Did not write the names down? This command shows all newer packages you have:

```bash
apt list --installed | grep bpo
```

### All apps

These commands turn our PPA off and bring back the normal versions:

```bash
sudo apt install ppa-purge
sudo ppa-purge ppa:ubuntustudio-ppa/backports-staging
```

{{< image src="newer_apps_purge.png" alt="Terminal with the apps that go back to their normal versions" width=640 >}}

Then run `apt list --installed | grep bpo`. If you still see an app there, go back with [the steps for one app](#one-app).

{{< note >}}
Your settings and projects stay. If the new version already converted them, use your copy. Read the list before you press **Y**. If apt wants to remove other apps, not only plugins of this app, press **N** and [ask us](/help/).
{{< /note >}}

## Good to know

- Apps from Backports get newer versions with your normal updates.
- The Ubuntu Security Team does not look after Backports and PPAs. Fixes come from the people who made the package and can take longer.
- When an app from our PPA comes to Backports, you move to the Backports version with your normal updates.

## Other ways

- **Snap or Flatpak:** search for the app on [Snapcraft](https://snapcraft.io/) or [Flathub](https://flathub.org/). It installs next to your normal version. It may not see your plugins or external drives.
- **AppImage:** one file that you download from the official website of the app and run. You update it yourself.
- **Newer Ubuntu Studio:** newer versions of everything, but you need to upgrade again every few months. Take it from the [Download](/download/) page. Our [FAQ](/help/faq/) helps you choose.

We do not recommend PPAs from other people. Ubuntu does not check them, and one PPA can replace many packages.

## If something goes wrong

**"Release 'resolute-backports' was not found".** The app is not in Backports, or the name is wrong.

**"Unsatisfied dependencies" when you go back.** One newer package is still installed. Find it with `apt list --installed | grep bpo`, remove it too, and install the app again.

**The app does not start.** Start it from a terminal and send us the last lines, or go back to the normal version.

Still stuck? [Ask us](/help/). Do you want to help us test? See [how to test new packages](/get-involved/development/testing/#testing-new-packages).
