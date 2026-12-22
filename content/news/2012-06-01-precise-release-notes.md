---
title: "Ubuntu Studio 12.04 Precise Pangolin Release Notes"
date: 2012-06-01
slug: "precise-release-notes"
summary: "New Features in Ubuntu Studio 12.04 LTS Ubuntu Studio is the Ubuntu flavour designed for content creation. It’s produced as a DVD image that can also be converted to an USB stick..."
draft: false
---

## New Features in Ubuntu Studio 12.04 LTS {#New_Features_in_Ubuntu_Studio_12.04_LTS}

Ubuntu Studio is the Ubuntu flavour designed for content creation.

It’s produced as a DVD image that can also be converted to an USB stick and includes support for most languages by default.

Ubuntu Studio 12.04 LTS is a 3 year Long Term Support release and will be supported until April 2015.

Due to overwhelming improvements during this development cycle, the The Ubuntu Studio Team is very proud and excited to have users experience Ubuntu Studio 12.04 LTS and provide feedback. We look forward to hearing from you.

New features include:

- Live-DVD
- GUI-based installation
- lowlatency kernel installed by default
- i386 images use the lowlatency-pae kernel
- XFCE is default desktop environment
- Pulse Audio \<-\> JACK bridging enabled by default
- New theme, icons, and default font
- New LightDM and Desktop background/backdrop images
- Documented work flows/new application choices provide better user support
- Menu restructured for better work flow support
- ARandR included for improved multi-monitor functionality
- mudita24 replaces envycontrol24 for ice1712 chip audio interfaces
- Long Term Support release (3 years)

Lastly, the Ubuntu Studio website is currently under complete development and is expected to be release within weeks. Please bear with our current website until then.

## Ubuntu Studio Applications {#Ubuntu_Studio_Applications}

This cycle we focused on developing [work flows](https://wiki.ubuntu.com/UbuntuStudio/Workflows) based on user tasks. This should give a more complete, functional, and robust application tool chain for users to create content. *Please note that not all work flows listed in the wiki are directly supported in a default installation.*

Notable applications for audio/video/graphic/photography work flows include:

- JACK – lowlatency and flexible routing sound server
- Ardour – multitrack digital audio workstation
- qtractor – multitrack audio recorder and sequencer
- LADSPA/LV2 – audio plugins
- OpenShot
- Blender – 3D modeler and incredible video editor/compositor
- GIMP – powerful pixel-based image editor
- Inkscape – scalable vector graphics editor/creator
- Darktable – RAW digital photograph editor

Common desktop applications saw changes as well:

- gedit – text editor
- Ristretto – image viewer
- Firefox – internet browser
- Transmission – bittorrent client
- XChat – IRC client
- Audacious – audio player
- Totem – movie player
- Brasero – disc burner

## Common Infrastructure {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure.Common_Infrastructure}

- Up until Ubuntu 11.10, administrator access using the sudo tool was granted via the “admin” Unix group. In Ubuntu 12.04, administrator access will be granted via the “sudo” group. This makes Ubuntu more consistent with the upstream implementation and Debian. For compatibility purposes, the “admin” group will continue to provide sudo/administrator access in 12.04.
- Hibernate (suspend to disk) has been disabled by default, as it was found to be unreliable, very slow and confusing to have two suspend modes. See bug [812394](https://bugs.launchpad.net/bugs/812394 "Bug") for details. If you want to re-enable it, please [follow this recipe](https://help.ubuntu.com/12.04/ubuntu-help/power-hibernate.html).
- pm-utils now has two new scripts to power down USB and various PCI devices in battery mode. A number of desktop packages were fixed to wake up less often. Both of these reduce power consumption and thus improve battery lifetime.
- resolvconf is now used to manage /etc/resolv.conf on all Ubuntu systems. You can learn more [here](http://www.stgraber.org/2012/02/24/dns-in-ubuntu-12-04/)
- Backports are now more easily accessible — to enable users to more easily receive new versions of software, the Ubuntu Backports repository is now enabled by default. Packages from backports will not be installed by default — they must explicitly be selected in package management software. However, once installed, packages from backports will automatically be upgraded to newer versions.
- DVD Images — the DVD images have been cleaned up significantly reducing their size to around 1.5GB to ease consumption. The remaining software remains available via download.

### Linux v3.2.14 Kernel {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure.Linux_v3.2.14_Kernel}

Ubuntu 12.04 LTS ships with an updated kernel moving from the mainline v3.0 series to the mainline v3.2 series. At release we are shipping with the Ubuntu 3.2.0-23.36 kernel which is based on the [v3.2.14 upstream stable Linux kernel](http://git.kernel.org/?p=linux/kernel/git/stable/linux-stable.git;a=commit;h=23d8c3f8f494c8516c9b4c05529e118e6a485956). The mainline v3.0 to v3.2 stable series update brings a number of new features. Some highlights include:

- ext4 gains support for larger base block sizes
- btrfs has more work addressing data integrity issues
- device mapper gains thin provisioning and recursive snapshots
- more work to improve performance under high writeback load
- networking improvements for congested networks
- ext3 moves to using filesystem barriers
- memory allocator improvements
- VFS scalability improvements
- a new iSCSI implementation
- software wait gains bad block management

Key changes in the Ubuntu kernel since the 3.0.0-12.20 Ubuntu kernel as shipped in the 11.10 Ubuntu release include:

- Rebase to [upstream stable Linux kernel v3.2.14](http://git.kernel.org/?p=linux/kernel/git/stable/linux-stable.git;a=commit;h=23d8c3f8f494c8516c9b4c05529e118e6a485956).
- The [amd64 -generic and -server kernel flavors have been merged](https://lists.ubuntu.com/archives/kernel-team/2011-October/017471.html) into a single -generic kernel flavor for Ubuntu 12.04. Given the few differences that existed between the two flavors, it only made sense to merge the two and reduce the overall maintenance burden over the life of this LTS release.
- Support for a new armhf kernel flavor has been introduced.
- The [non-smp PowerPC kernel flavor has been removed](https://lists.ubuntu.com/archives/ubuntu-devel/2012-March/034969.html). All hardware currently supported by the non-smp PowerPC kernel flavor should also be supported by the smp PowerPC kernel flavor.
- [RC6 is enabled by default for Sandy Bridge systems](https://wiki.ubuntu.com/Kernel/PowerManagementRC6). RC6 is a technology which allows the GPU to go into a very low power consumption state when the GPU is idle (down to 0W). It results in considerable power savings when this stage is activated. When comparing under idle loads with machine state where RC6 is disabled, improved power usage of around 40-60% has been witnessed.
- An improved set of [jack detection patches](https://lists.ubuntu.com/archives/kernel-team/2012-January/018514.html) has been backported from the upstream v3.3 Linux kernel.
- An updated [AppArmor](https://wiki.ubuntu.com/AppArmor) patch set has been included to better align with what is landing upstream.
- Applied and enabled the [seccomp filters feature](http://www.outflux.net/blog/archives/2012/03/22/seccomp-filter-now-in-ubuntu/) which uses the packet filtering machinery (BPF) to restrict access to system calls.
- A set of [kexec fixes for arm from v3.3-rc1](https://lists.ubuntu.com/archives/kernel-team/2012-January/018520.html) has also been backported.
- We’ve also conducted an [extensive review of Ubuntu kernel configs](https://wiki.ubuntu.com/KernelTeam/Specs/PreciseKernelConfigReviewPreciseRally) and made numerous config changes as a result.

### Upstart 1.5 {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure.Upstart_1.5}

Upstart has been updated to version 1.5. More details are available in the [Upstart Technical Overview](https://wiki.ubuntu.com/PrecisePangolin/ReleaseNotes/TechnicalOverviewUpstart).

### GNU Toolchain {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure.GNU_Toolchain}

Ubuntu 12.04 is distributed with a default toolchain that includes: [GCC](http://www.gnu.org/software/gcc/) 4.6.3 (and changes from Linaro GCC 4.6-2012.02), binutils 2.22, eglibc 2.15, and [Linaro gdb](https://launchpad.net/gdb-linaro) 7.4-2012.04.

Compared to the 11.10 release the toolchain did see only incremental changes and bug fixes; comparing to the 10.04 LTS release, GCC updates include

- Updated frontends for better standards support (Ada 2012, Objective-C 2.0, improved experimental support for the upcoming C++0x ISO C++ standard, Fortran 2003 and 2008 improvements, new Go frontend)
- Improved optimizations, including better inter-procedural optimizations, and link time optimization (LTO).

Further information can be found upstream ([GCC-4.6](http://gcc.gnu.org/gcc-4.6/changes.html), [GCC-4.5](http://gcc.gnu.org/gcc-4.6/changes.html), [binutils](http://sourceware.org/cgi-bin/cvsweb.cgi/%7Echeckout%7E/src/binutils/NEWS?rev=1.104&content-type=text/plain&cvsroot=src&only_with_tag=binutils-binutils-2_22), [gas](http://sourceware.org/cgi-bin/cvsweb.cgi/%7Echeckout%7E/src/gas/NEWS?rev=1.119&content-type=text/plain&cvsroot=src&only_with_tag=binutils-binutils-2_22), [ld](http://sourceware.org/cgi-bin/cvsweb.cgi/%7Echeckout%7E/src/ld/NEWS?rev=1.121&content-type=text/plain&cvsroot=src&only_with_tag=binutils-binutils-2_22), [gdb](http://sourceware.org/gdb/download/ANNOUNCEMENT)).

### Python Toolchain {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure.Python_Toolchain}

- Ubuntu 12.04 includes [Python](http://python.org) 2.7.3 and [Python](http://python.org) 3.2.3 Python 2.6 is no longer available for install.
- There is expanded support for Python 3 in this release, with Python 3 ports of python-dbus, python-feedparser, germinate, lazr.ui, wadllib, python-defer, python-keyring, and python-qt4 now included, among others.

### Java Toolchain {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure.Java_Toolchain}

The default run time for Java is [OpenJDK](https://wiki.ubuntu.com/PrecisePangolin/ReleaseNotes/CommonInfrastructure) 6b24 ([IcedTea](https://wiki.ubuntu.com/IcedTea) 1.11.1). OpenJDK 7u3 ([IcedTea](https://wiki.ubuntu.com/IcedTea) 2.1) is available in the archive as well.

## Installation {#Installation}

## Overview {#Overview}

Preparing your computer for Ubuntu Studio is now much simpler, with a wider range of disk setup options. Each of these are detailed at length to provide you with a clear understanding of the actions that will take place with your selection.

You can now reinstall or upgrade an existing copy of Ubuntu Studio with the Ubuntu Studio DVD installer, provided that your computer is connected to the Internet.

## Download {#Download}

Ubuntu Studio 12.04 images can be downloaded from:

- <http://cdimage.ubuntu.com/ubuntustudio/releases/precise/> ([UbuntuStudio](https://wiki.ubuntu.com/UbuntuStudio))

## System Requirements {#System_Requirements}

The minimum memory requirement for Ubuntu Studio 12.04 is 512 MB of memory. It is highly recommended that you have 2GB or more memory though so that the system will perform much better. More information about other recommended hardware on the new Ubuntu Studio website when it is released.

## Upgrading {#Upgrading}

## Upgrading from Ubuntu Studio 11.10 {#Upgrading_from_Ubuntu_Studio_11.10}

To upgrade from Ubuntu Studio 11.10, press Alt+F2 and type in “update-manager” (without the quotes) into the command box. Update Manager should open up and display following message: “New distribution release ‘12.04’ is available. Click Upgrade and follow the on-screen instructions”.

## Upgrading from Ubuntu Studio 10.04 LTS to Ubuntu Studio 12.04 LTS {#Upgrading_from_Ubuntu_Studio_10.04_LTS_to_Ubuntu_Studio_12.04_LTS}

It is recommended that users perform a complete instal rather than upgrade from Ubuntu Studio 10.04 LTS due to extent of the changes, including desktop environments.

## Upgrading from Other Releases {#Upgrading_from_Other_Releases}

Users of other Ubuntu Studio releases need to upgrade first to 11.10, and then to 12.04.

For further information on upgrading to 11.10, please see the [Ubuntu Oneiric upgrade instructions](https://help.ubuntu.com/community/OneiricUpgrades).

## Known Issues {#Known_Issues}

## Graphics and Display {#Graphics_and_Display}

## Applications {#Applications}

## Boot, Installation and Post-Installation {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure-1.Boot.2C_Installation_and_Post-Installation}

<ul>
<li>[Dell Studio XPS 1340,Alienware m17x] Kernel panic and hang on boot due to the ite-cir driver. A patch has been sent upstream and a test kernel is referenced in the bug report. The fix will be immediately available as a kernel update from the precise-updates pocket following 12.04’s release. (<a href="https://bugs.launchpad.net/bugs/984387" title="Bug">984387</a>)</li>
<li>When closing the lid on a Unibody Macbook, the screen interacts with the touchpad. This can cause spurious gestures and clicks, and potentially lead to corrupted input driver state if the laptop suspends. To work around the issue, remove and reload the kernel module after resume by running:
<pre>$ sudo rmmod bcm5974
$ sudo modprobe bcm5974</pre>
<p>Note that this may disable some touchpad options, for example horizontal scrolling. These options can be re-enabled by visiting the Mouse and Touchpad settings. This is planned to be fixed in a post-release update (<a href="https://bugs.launchpad.net/bugs/968845" title="Bug">968845</a>).</p></li>
<li>Importing of existing Windows user accounts fails in some cases. (<a href="https://bugs.launchpad.net/bugs/987902" title="Bug">987902</a>)</li>
</ul>

- Wubi (the Ubuntu installer for Windows) is not available as an option on the Ubuntu Desktop/DVD any more. Instead, it is now a separate download.

## Upgrades {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure-1.Upgrades}

- Aptitude does not work on 64-bit systems without disabling multiarch in /etc/dpkg/dpkg.cfg.d/multiarch . ([831768](https://bugs.launchpad.net/bugs/831768 "Bug"))
- If you have i386 packages installed on an amd64 system in Ubuntu 11.10, it is strongly recommended that you install the versions of apt and dpkg from oneiric-updates before upgrading. A number of multiarch-affecting upgrade issues have been fixed in those versions. ([850264](https://bugs.launchpad.net/bugs/850264 "Bug"), [902603](https://bugs.launchpad.net/bugs/902603 "Bug"))
- In some cases update-manager might appear to hang indefinitely. In that case, open the expander at the bottom and check if there is a debconf question which needs to be answered. ([979661](https://bugs.launchpad.net/bugs/979661 "Bug"))
- Upgrades from Ubuntu 10.04 LTS to 12.04 LTS do not work using the alternate CD or the server CD as a package repository. It is recommended that users running Ubuntu 10.04 LTS wait for the 12.04.1 LTS point release, scheduled for July, before upgrading. ([988941](https://bugs.launchpad.net/bugs/988941 "Bug"))

## Kernel {#PrecisePangolin.2BAC8-ReleaseNotes.2BAC8-CommonInfrastructure-1.Kernel}

- On ARM omap images, the networking support for the Beagle XM board is broken ([838200](https://bugs.launchpad.net/bugs/838200 "Bug"))
- \[Dell Studio XPS 1340,Alienware m17x\] Kernel panic and hang on boot due to the ite-cir driver. A patch has been sent upstream and a test kernel is referenced in the bug report. The fix will be immediately available as a kernel update from the precise-updates pocket following 12.04’s release. ([984387](https://bugs.launchpad.net/bugs/984387 "Bug"))
- Missing support for Sentelic touchpad in Asus K53U notebook. Patches have been backported and will be immediately available as a kernel update from the precise-updates pocket following 12.04’s release. ([969334](https://bugs.launchpad.net/bugs/969334 "Bug"))
- Missing support for BCM20702A0 Broadcom bluetooth device \[0489:e042\]. A patch has been sent upstream. The fix will be immediately available as a kernel update from the precise-updates pocket following 12.04’s release. ([980965](https://bugs.launchpad.net/bugs/980965 "Bug"))
- Buffer overflows in comedi driver. Patches have been backported from upstream and a test kernel is referenced in the bug report. The fix will be immediately available as a kernel update from the precise-updates pocket following 12.04’s release. ([981234](https://bugs.launchpad.net/bugs/981234 "Bug"))
- Intel gma 4500mhd external monitor suffers from a scrambled picture. A patches has been backported from upstream. The fix will be immediately available as a kernel update from the precise-updates pocket following 12.04’s release. ([796030](https://bugs.launchpad.net/bugs/796030 "Bug"))
- Kernel Oops – BUG: unable to handle kernel paging request; RIP: nfs_have_delegation+0x9/0x40 \[nfs\]. Some users attempting to run NFS clients on 12.04 appear to be affected. A test kernel is referenced from the bug report. Patches have been backported from upstream and will be immediately available in a kernel update from the precise-updates pocket following 12.04’s release. ([974664](https://bugs.launchpad.net/bugs/974664 "Bug"))
- Patches from upstream stable v3.2.15 and v3.2.16 will undergo a baking period in the precise-proposed pocket during the first kernel SRU cycle. They will then be released as a kernel update from the precise-updates pocket approximately 3 weeks after 12.04 releases. ([981162](https://bugs.launchpad.net/bugs/981162 "Bug"), [987337](https://bugs.launchpad.net/bugs/987337 "Bug"))
- hid-logitech-dj driver missing from the installer. It has been added to the d-i input-modules udeb and will be included in the 12.04.1 point release. ([975198](https://bugs.launchpad.net/bugs/975198 "Bug"))
- rtl8187 driver missing from the installer. It has been added to the d-i nic-usb-modules udeb and will be included in the 12.04.1 point release. ([971719](https://bugs.launchpad.net/bugs/971719 "Bug"))
- eGalaxis Touchscreen Driver does not work. Patches have been backported from upstream and will be immediately available in a kernel update from the precise-updates pocket following 12.04’s release. ([913164](https://bugs.launchpad.net/bugs/913164 "Bug"))
- ATI/radeon framebuffers on PowerPC only enabled as modules and not built in. This results in issues such as booting to a command prompt, loss of tty consoles, and loss of suspend. A patch to build these in have been applied and will be immediately available in a kernel update from the precise-updates pocket following 12.04’s release. ([949288](https://bugs.launchpad.net/bugs/949288 "Bug"))
- On systems with an ATI Radeon 9200 graphics card the system will boot to a black screen. As a work around edit the kernel command line in the boot loader and add “nomodeset”. ([725580](https://bugs.launchpad.net/bugs/725580 "Bug"))
- Fujitsu Siemens Amilo M 7400 and Maxdata 7000DX wireless RF kill handling triggers a kernel panic preventing wireless from operating correctly. This may be worked around by editing your kernel command line and adding “noexec=off”. ([979253](https://bugs.launchpad.net/bugs/979253 "Bug"))
- Beagle XM systems which are capable of running at 1GHZ will be initialised at 800MHZ leading to slower than optimal performance. ([771537](https://bugs.launchpad.net/bugs/771537 "Bug"))
- Some EFI systems fail to boot in EFI mode, BIOS mode is advised in these situations. ([721576](https://bugs.launchpad.net/bugs/721576 "Bug"))

## Support {#Support}

- Ubuntu Studio 12.04 LTS is a Long Term Support release with 3 year support
- Security and bugfix updates for Ubuntu Studio are provided by the Ubuntu Studio Team and Community
- “Point releases” will also be provided at the same time as Ubuntu’s, offering refreshed installation medias
- Support via email can be found at the [Ubuntu Studio Users Mailing List](https://lists.ubuntu.com/mailman/listinfo/ubuntu-studio-users).
- Support via IRC can be found in the \#ubuntustudio channel on the freenode network
