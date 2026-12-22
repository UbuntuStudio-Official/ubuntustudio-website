---
title: "Help & Support"
url: "/support/"
nav_active: "Help"
---

{{< intro >}}
Everything you need to install Ubuntu Studio, configure audio, upgrade safely, or get help from the community - organized by topic.
{{< /intro >}}

{{< tabs label="Help sections" title="Help Topics" >}}

{{< tab id="community" title="Community" subtitle="Discourse & Matrix" >}}

{{< cards >}}
{{< card tag="Preferred" title="Ubuntu Discourse" button="Ask on Ubuntu Discourse" url="https://discourse.ubuntu.com/t/welcome-to-support-and-help/49951" >}}
The best place to ask questions and troubleshoot issues. Monitored by Ubuntu and Ubuntu Studio contributors, and answers stay searchable for everyone.
{{< /card >}}
{{< card tag="Real-time chat" title="Matrix Chat" button="Join Matrix Chat" url="https://matrix.to/#/#ubuntustudio:ubuntu.com" style="secondary" >}}
Open-source community chat room (`#ubuntustudio:ubuntu.com`). Good for quick questions, though volunteers may take a few hours to reply.
{{< /card >}}
{{< /cards >}}

## External Resources

Upstream application forums, workflow communities, and regional resources maintained outside Ubuntu Studio:

{{< links >}}
- [Linux Musicians](https://linuxmusicians.com/) - Linux audio production forum
- [Ardour Forums](https://community.ardour.org/forums)
- [PIXLS.US](https://discuss.pixls.us/) - open-source photography and graphics community forum
- [Krita Artists](https://krita-artists.org/) - Krita community forum
- [Open Source Design](https://discourse.opensourcedesign.net/) - open-source design community
- [Blender Manual](https://www.blender.org/manual/)
- [Krita Documentation](https://docs.krita.org)
- [GIMP Tutorials](https://www.gimp.org/tutorials/)
- [Inkscape Forums](https://inkscape.org/forums/)
- [LMMS Forums](https://lmms.io/forum/)
- [Scribus Wiki](https://wiki.scribus.net/canvas/Scribus)
- [LinuxDAW](https://linuxdaw.org/) (third-party Linux audio plugins, not endorsed by Ubuntu Studio)
- [Ubuntu Studio CN (中文)](https://ubuntustudio.cn/) - community-maintained Chinese wiki and guide (unofficial)
{{< /links >}}

{{< /tab >}}

{{< tab id="docs" title="Documentation" subtitle="Audio, Upgrades & FAQ" >}}

{{< cards >}}
{{< card tag="Most requested" title="Audio Setup & Crackling Fix" button="Open Audio Guide" url="audio-configuration/" >}}
How PipeWire works, which USB audio interfaces work plug-and-play, and how to fix clicks, pops, or latency using Ubuntu Studio Audio Configuration.
{{< /card >}}
{{< card tag="Archive" title="Community Wiki" button="Open Community Wiki" url="https://wiki.ubuntu.com/Ubuntu_Studio" style="secondary" >}}
Older reference documentation, historical guides, and contributor development pages on the Ubuntu Wiki.
{{< /card >}}
{{< /cards >}}

{{< box title="Upgrading from an older release" id="upgrading" >}}
1. Back up your projects and check the target Release Notes under the **Releases** tab.
2. Open the built-in Software Updater (or run `do-release-upgrade`) to upgrade from **{{< release "previous_lts" "series_label" >}} to {{< release "lts" "series_label" >}}**, or **{{< release "lts" "series_label" >}} to {{< release "interim" "series_label" >}}**.
3. On an End-of-Life release ({{< release "end_of_life" "version" >}} or older)? Back up your files and do a fresh install of [{{< release "lts" "label" >}}](/download/#lts).
{{< /box >}}

## About Virtual Machines {#vms}

Ubuntu Studio is not supported inside virtual machines for production work. Low-latency audio is not possible in VMs, audio will crackle or drop out, and video rendering is much slower.

{{< callout >}}
**Scope of LTS Support Plan:** Support covers the Ubuntu Studio package set (updates and bugfixes for included multimedia packages and our own utilities such as Ubuntu Studio Installer and Audio Configuration), plus assisting Kubuntu with KDE Plasma bugfixes. Most packages come from Debian, with selected updates in backports.
{{< /callout >}}

{{< /tab >}}

{{< tab id="start" title="Getting Started" subtitle="Install & First Steps" >}}

{{< cards >}}
{{< card tag="Fresh install" title="Getting Started (5 Steps)" button="Open 5-Step Guide" url="getting-started/" >}}
Step-by-step path from downloading the ISO to creating a bootable USB stick, testing live without touching your drive, checking audio, and opening your first project.
{{< /card >}}
{{< card tag="Already on Ubuntu?" title="Ubuntu Studio Installer" button="Open Installer Guide" url="ubuntu-studio-installer/" style="secondary" >}}
Keep your existing Ubuntu, Kubuntu, or Xubuntu desktop and add Ubuntu Studio creative suites and low-latency audio without reinstalling.
{{< /card >}}
{{< /cards >}}

{{< links "Useful links before installing:" >}}
- [Download Ubuntu Studio {{< release "lts" "label" >}}](/download/#lts)
- [System Requirements](/download/#requirements) (CPU, RAM, disk space)
- [Features & App Tour](/tour/) (see all included creative apps)
- [How to create a bootable USB stick](https://ubuntu.com/tutorials/install-ubuntu-desktop#3-create-a-bootable-usb-stick)
{{< /links >}}

{{< /tab >}}

{{< tab id="releases" title="Releases" subtitle="Support Dates & Notes" >}}

## Currently Supported Releases

Always read the release notes for your version first to check for known issues and workarounds.

{{< release-table >}}

{{< /tab >}}

{{< /tabs >}}
