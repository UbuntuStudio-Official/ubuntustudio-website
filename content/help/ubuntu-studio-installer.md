---
title: "Ubuntu Studio Installer"
linkTitle: "Add Apps (Ubuntu Studio Installer)"
aliases:
  - /ubuntu-studio-installer/
  - /help/content/support/UbuntuStudio--UbuntuStudioInstaller/
  - /help/content/support/ubuntustudio-ubuntustudioinstaller/
topic: "Install and update"
weight: 20
summary: "Add Ubuntu Studio apps to Ubuntu or another flavor you already use."
---

**Ubuntu Studio Installer** is an app that adds creative apps to a computer that already has Ubuntu. It does not install or reinstall the system itself. To put Ubuntu Studio on a computer, see [Install Ubuntu Studio](/help/install/).

It can add Ubuntu Studio’s benefits to any installation of [**Ubuntu or its official flavors**](https://ubuntu.com/download/flavours)\* so that you can use whatever desktop environment you prefer and gives you a curated selection of packages to fit your workflow, whether you’re a graphic artist, audio engineer, musician, publisher, photographer, or video producer.

Note that this does not *convert* your installation into Ubuntu Studio, but simply adds its benefits onto your existing installation. For regular support you should still seek help from the help channels of the flavor you installed.

{{< note >}}
There is also a new version 3.0 with a search field, test versions of apps and a better way to remove apps. It is a test version for now. See [how to install the test version](/help/test-our-apps/).
{{< /note >}}

## Installing

First, make sure you are running [Ubuntu or an official Ubuntu flavor](https://ubuntu.com/download/flavours). You can install **Ubuntu Studio Installer** from your graphical app store (**Discover** or **App Center**), or from a terminal:

```
sudo apt install ubuntustudio-installer
```

---

## Using Ubuntu Studio Installer

To use, simply click on the icon for Ubuntu Studio Installer, or find it in your launcher/dash.

Once it is open, you will see a window like this:

{{< image-pair
  left="installer_qt_2704_window.png" left_label="Qt Desktops:"
  right="image-826430a96c.png" right_label="GTK Desktops:"
  alt="Ubuntu Studio Installer interface" >}}

Check or uncheck the package groups you want to add or remove, then click “Modify Installed Package Selection” (or “Install”).

If prompted to log out and log back in after installation finishes, do so. This applies real-time audio permissions to your user account. If you do not need real-time audio permissions, it will not affect your workflow.

---

*That’s it! You are ready to create. We’ve done all the heavy lifting, so you don’t have to.*

\*Note: unofficial Ubuntu derivatives (those NOT listed as official flavors) are not supported, nor is Ubuntu Server.

{{< next-bar
  label="Next step"
  title="Packages installed? Check your audio setup"
  text="Make sure low-latency PipeWire audio is tuned for your USB interface, or browse the apps you just added."
  heading="h3"
  primary_label="Audio Setup Guide" primary_url="help/audio-configuration/"
  secondary_label="Explore Apps" secondary_url="features/" >}}
