---
title: "Install the Test Version of Installer and Audio Configuration 3.0"
linkTitle: "Install Both Test Apps"
aliases:
  - /help/install-version-3/
topic: "Installer and Audio Configuration 3.0 (testing)"
weight: 10
summary: "Install the test version of Ubuntu Studio Installer 3.0 and Audio Configuration 3.0, or go back to the normal version."
---

**Ubuntu Studio Installer** and **Ubuntu Studio Audio Configuration** are two apps in one package. We rebuilt both of them for version 3.0. The new version is planned for Ubuntu Studio 27.04, but you can try it now.

| App | What it does | How to use it |
| --- | --- | --- |
| Ubuntu Studio Installer | Adds and removes creative apps, and can try test versions of them. It does not install the system | [Ubuntu Studio Installer 3.0](/help/add-remove-apps/) |
| Ubuntu Studio Audio Configuration | Changes the settings for low-latency sound | [Audio Configuration 3.0](/help/audio-settings/) |

{{< note >}}
This is a test version from our PPA, not an official Ubuntu package. A PPA is an extra software source that you turn on yourself. If you need your computer for important work, stay with the normal version.
{{< /note >}}

## Before you start

- You need Ubuntu 24.04 LTS, 26.04 LTS or the development version of 27.04.
- You do not need Ubuntu Studio. The package also works on Ubuntu, Kubuntu and the other official flavors.
- You do not have to remove the old version. The new one replaces it.

We took the pictures on Ubuntu Studio 26.04 LTS and Ubuntu 26.04 LTS.

## Install it

1. Open a terminal. In Ubuntu Studio and Kubuntu, it is **Konsole**. In Ubuntu, it is **Terminal**. Add our PPA:

   ```bash
   sudo add-apt-repository ppa:ubuntustudio-dev/ubuntustudio-installer
   ```

   Type your password if it asks. You do not see the password while you type. Then press **Enter** to continue.

   {{< image src="audio3_ppa_add.png" alt="Terminal with the question Press Enter to continue" width=640 >}}

2. Install the package:

   ```bash
   sudo apt install ubuntustudio-installer
   ```

   On Ubuntu, it also installs some packages that the apps need. Press **Enter** when you see **Continue?**

   {{< image src="audio3_ubuntu_install.png" alt="Terminal in Ubuntu with the question Continue" width=640 >}}

   On Ubuntu Studio, the list is shorter:

   {{< image src="audio3_ppa_install.png" alt="Terminal after the installation of ubuntustudio-installer 3.0.0" width=640 >}}

3. Open **Ubuntu Studio Installer** or **Ubuntu Studio Audio Configuration** from the application menu. If you see a list of sections on the left, you have the new version.

   {{< image src="installer3_main.png" alt="Ubuntu Studio Installer 3.0 with the list of sections on the left" width=640 >}}

On Ubuntu, Kubuntu and other flavors, do the [first setup](/help/audio-settings/#first-setup-on-ubuntu) in Audio Configuration next.

New test versions come with your normal system updates while the PPA is on.

## Two PPAs, two jobs

We have two PPAs, and it is easy to mix them up:

| PPA | What is in it | How to turn it on |
| --- | --- | --- |
| `ubuntustudio-dev/ubuntustudio-installer` | Installer 3.0 and Audio Configuration 3.0 | With the command on this page |
| `ubuntustudio-ppa/backports-staging` | Test versions of creative apps, such as darktable, Krita and OBS Studio | With one button in Installer 3.0. See [Testing PPA](/help/add-remove-apps/#testing-ppa) |

You need only the first one for the new Installer and Audio Configuration. The second one is optional.

## Go back to the normal version

Do these steps in this order. The old version does not have the buttons from steps 1 and 2.

1. Did you install test versions of apps with Installer 3.0? Open **Testing PPA** in Installer and click **Switch to stable** next to each of them. Then click **Apply changes**. When you finish, click **Disable PPA**.
2. Did you turn on options on the **Sound** page of Audio Configuration 3.0? Click **Reset to recommended** there, then **Apply**.
3. Open a terminal and run these commands. Press **Y** when it asks:

   ```bash
   sudo apt install ppa-purge
   sudo ppa-purge ppa:ubuntustudio-dev/ubuntustudio-installer
   ```

   {{< image src="audio3_ppa_purge.png" alt="Terminal with ubuntustudio-installer in the list of packages that will be downgraded" width=640 >}}

This installs the version from Ubuntu again and turns our PPA off. The apps that you added with Installer 3.0 stay on your computer.

## Tell us how it works

Write to us in the [testing topic on Ubuntu Discourse](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com). Tell us your version of Ubuntu, your desktop, and what works or does not work. "It works" helps too.
