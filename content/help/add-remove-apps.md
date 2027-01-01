---
title: "Add or Remove Apps with Ubuntu Studio Installer 3.0"
linkTitle: "Add or Remove Apps (Installer 3.0)"
aliases:
  - /help/ubuntu-studio-installer-3/
topic: "Installer and Audio Configuration 3.0 (testing)"
weight: 20
summary: "Add and remove creative apps, try test versions from our Testing PPA and go back to the stable version."
---

**Ubuntu Studio Installer** is an app that adds creative apps to a computer that already has Ubuntu. It does not install or reinstall the system itself. To put Ubuntu Studio on a computer, see [Install Ubuntu Studio](/help/install/).

You can install a whole suite, for example everything for audio, or only the apps that you want. It works in Ubuntu Studio and in the other official Ubuntu flavors.

{{< note >}}
This page is about version 3.0, which is a test version for now. First [install the test version](/help/test-our-apps/). For the version that comes with Ubuntu, see [Ubuntu Studio Installer](/help/ubuntu-studio-installer/).
{{< /note >}}

## The window

{{< image src="installer3_main.png" alt="Ubuntu Studio Installer 3.0 with the Audio suite open" width=640 >}}

On the left, you choose a section:

- **Creative suites:** Audio, Graphics, Video, Photography and Publishing.
- **Extras:** Music education, Fonts and Desktop extras.
- **System:** System audio and Testing PPA.

On the right, you see the apps with a short description. A green **Installed** means that you have the app. With **All**, **Installed** and **Available**, you choose which apps you see.

Some apps are in more than one suite. Audacity, for example, is in Audio and in Video. You install it only once.

## Find an app

Type in the search field at the top. You do not need to know the name of the app. Type what you want to do, for example `guitar`, `podcast` or `logo`.

{{< image src="installer3_search.png" alt="Search for guitar with the apps Guitarix and Rakarrack" width=640 >}}

## Install apps

Nothing changes until you confirm it, so you can look around and click without fear.

1. Click **+** next to each app that you want. The app shows **Pending install**. To get everything in the section, click **Install suite** at the top.

   {{< image src="installer3_pending.png" alt="Music education with Minuet and Piano Booster marked for installation" width=640 >}}

2. Did you change your mind? Click the arrow next to the app to undo it, or **Reset** at the bottom to undo everything.
3. Click **Apply changes** at the bottom.
4. Check the list in the **Review changes** window. It shows the download size and how much disk space you need. Scroll down and click **Show packages** if you want to see every package. Then click **Apply changes**.

   {{< image src="installer3_review.png" alt="Review changes with two apps to install, 58 MB to download" width=520 >}}

5. Type your password. Wait until you see **Changes applied successfully** and click **Close**.

   {{< image src="installer3_done.png" alt="Window with the text Changes applied successfully" width=460 >}}

The new apps are in your application menu. If Installer asks you to log out or restart, do it. Some audio settings start to work only after that.

## Remove apps

1. Click **-** next to the app. It shows **Pending removal**.

   {{< image src="installer3_remove.png" alt="LMMS marked for removal in the Audio suite" width=640 >}}

2. Click **Apply changes**, check the list and confirm.

   {{< image src="installer3_remove_review.png" alt="Review changes with LMMS to remove" width=520 >}}

In our test, Installer removed only LMMS, and the rest of the Audio suite stayed. If a change would remove a part of your desktop, Installer stops and changes nothing.

**Remove suite** removes all apps of the section. Look at the list carefully before you confirm. Your own files and projects stay.

## Newer versions from Ubuntu Backports

On an LTS release, some apps get a newer version in [Ubuntu Backports](/help/backports/), the official place for it. When there is one, you see an extra button with the new version next to the app, for example **Update to 5.8**. Click it and apply the change in the same way as an installation.

## Testing PPA

Before we send a new version of an app to Ubuntu Backports, we put it in our **Testing PPA**. There you can try it early and tell us if it works. It is made for Ubuntu 26.04 LTS.

It is safe for the rest of your system. Installer gives the PPA a low priority, so your normal updates do not take any apps from it. You get a test version only when you choose it yourself.

{{< note >}}
Make a copy of your projects first. A new version can convert them, and then the old version may not open them.
{{< /note >}}

### Try a test version

1. Choose **Testing PPA** on the left and click **Enable PPA**.

   {{< image src="installer3_ppa_off.png" alt="Testing PPA page with the Enable PPA button" width=640 >}}

2. Wait until the list of apps shows up. It changes often, so you may see other apps than in our picture. **Update** means that you already have an older version of the app. **Install** means that you do not have it.

   {{< image src="installer3_ppa_on.png" alt="Testing PPA with test versions of Audacity, darktable, Krita, LSP Plugins and OBS Studio" width=640 >}}

3. Click **Update** or **Install** next to the app, then **Apply changes**. The review shows the old and the new version.

   {{< image src="installer3_ppa_review.png" alt="Review changes with darktable from 5.4.1 to 5.8.0" width=520 >}}

4. Confirm and wait until it is ready. The app now has the label **Testing build**.

   {{< image src="installer3_ppa_testing.png" alt="darktable with the label Testing build and the button Switch to stable" width=640 >}}

Open the app and work with a copy of a real project. Then [tell us how it works](/help/test-new-versions/#tell-us-how-it-works).

### Go back to the stable version

1. Open **Testing PPA** and click **Switch to stable** next to the app.
2. Click **Apply changes**. The review shows that you go back to the version from Ubuntu. Confirm it.

   {{< image src="installer3_ppa_revert.png" alt="Review changes with darktable back from 5.8.0 to 5.4.1" width=520 >}}

3. If you do not want to test more apps, click **Disable PPA** and then **Yes**.

Switch your apps back to stable **before** you disable the PPA. Without the PPA, you do not see the **Switch to stable** button.

You can also use the PPA without Installer. See [Latest Versions from Our Testing PPA](/help/test-new-versions/#way-2-using-the-terminal).

## System audio

These three packages prepare your computer for music. In Ubuntu Studio, you already have them. In another flavor, install them if you record or play live.

{{< image src="installer3_system_audio.png" alt="System audio with three packages for low-latency sound" width=640 >}}

- **Audio controls in the panel** adds a small window where you change the buffer size and the sample rate.
- **Faster audio response** gives you less delay when you record or play live. It can use more power. Restart the computer after the installation.
- **Priority for audio apps** helps against clicks and gaps.

For more settings, use [Audio Configuration 3.0](/help/audio-settings/).

## Problems

**Installer says that your system is installing updates.** Another app is using the package system. Wait a few minutes and try again.

**It could not download the apps.** Check your internet connection and try again. Your choices are still there.

**The Testing PPA list is empty.** There are no test versions for your release at the moment. The PPA is made for Ubuntu 26.04 LTS.

**Something else went wrong.** Open **Details** in the window with the progress, or **View log** at the end. Copy the text and send it to us. It helps us to find the reason.

## Go back to the old Installer

See [Go back to the normal version](/help/test-our-apps/#go-back-to-the-normal-version). Switch your test apps back to stable first.

## Need help?

Ask in the [testing topic on Ubuntu Discourse](https://discourse.ubuntu.com/t/call-for-testing-redesigned-ubuntu-studio-installer-and-audio-configuration-3-0/93714) or in our [Matrix room](https://matrix.to/#/#ubuntustudio:ubuntu.com).
