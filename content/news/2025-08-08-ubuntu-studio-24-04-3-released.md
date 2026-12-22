---
title: "Ubuntu Studio 24.04.3 LTS Released"
date: 2025-08-08
slug: "ubuntu-studio-24-04-3-released"
summary: "The Ubuntu Studio team is pleased to announce the release of Ubuntu Studio 24.04.3 LTS. This is a minor release which wraps-up the security and bug fixes into one .iso image..."
draft: false
---

<figure class="aligncenter"><img alt="Ubuntu Studio 24.04 LTS logo featuring the title 'Noble Numbat' with a stylized crown in the background." decoding="async" fetchpriority="high" height="297" sizes="(max-width: 800px) 100vw, 800px" src="../../../assets/archive/finalbanner-37cd954bb1.png" srcset="../../../assets/archive/finalbanner-37cd954bb1.png 800w, ../../../assets/archive/finalbanner-768x285-e81d86afe5.png 768w" width="800"/></figure>

The Ubuntu Studio team is pleased to announce the release of Ubuntu Studio 24.04.3 LTS. This is a minor release which wraps-up the security and bug fixes into one .iso image, available for download now.

The biggest change is the `lowlatency` kernel has been officially retired, replaced by the `generic` Ubuntu kernel. Those that have been using Ubuntu Studio 24.04 and upgraded may have already noticed this change.

With that said, much like Ubuntu Studio 24.10 and higher, the `generic` kernel includes kernel parameters added upon boot that allow the kernel to act in a `lowlatency` mode, so you now can enjoy the benefits of the `lowlatency` kernel while using the `generic` kernel.

We realize this may come as a shock, but when 24.04 was released, we knew this day would eventually come. However, there is no difference between the `lowlatency` kernel and the `generic` kernel with these boot parameters. They are:

- `preempt=full`: Makes the kernel fully preemptible
- `rcu_nocbs=all` Offloads Read-Copy Update (RCU) callbacks from all CPUs dedicated to kernel threads, improves real-time performance
- `threadirqs` Forces interrupt handlers to run in a threaded context, reducing buffer xruns

These kernel parameters can be found in the files in `/etc/defaults/grub.d`

## Please give financially to Ubuntu Studio!

Giving is down. We understand that some people may no longer be able to give financially to this project, and that’s OK. However, if you have never given to Ubuntu Studio for the hard work and dedication we put into this project, please consider a monetary contribution.

Additionally, we would love to see more monthly contributions to this project. You can do so via PayPal, Liberapay, or Patreon. We would love to see more contributions!

So don’t wait, and don’t wait for someone else to do it! Thank you in advance!

<table align="center" border="0" width="100%"><tr><td align="center" valign="center" width="33%">Donate using PayPal<br/>Donations are Monthly or One-Time</td><td align="center" valign="center" width="33%">Donate using Liberapay<br/><a href="https://liberapay.com/ubuntustudio/donate">Donate using Liberapay</a><br/>Donations are<br/>Weekly, Monthly, or Annually</td><td align="center" valign="center" width="33%">Donate using Patreon<br/><a href="https://www.patreon.com/bePatron?u=43532738">Become a Patron</a>Donations are<br/>Monthly</td></tr></table>
