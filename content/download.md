---
title: "Download"
url: "/download/"
nav_active: ""
summary: "Download Ubuntu Studio for free. Choose the LTS release with long support or the newest one with the latest apps."
head_title: "Download Ubuntu Studio"
---

{{< choice "Which version should I choose?" >}}
**{{< release "lts" "label" >}} (Recommended):** Best for daily creative work. Supported for {{< release "lts" "support_length" >}} (until {{< release "lts" "supported_until" >}}).\
**{{< release "interim" "label" >}}:** Interim release with newer software and hardware support. Supported for {{< release "interim" "support_length" >}} (until {{< release "interim" "supported_until" >}}).
{{< /choice >}}

{{< downloads >}}

{{< note >}}
**Already using Ubuntu or another official flavor?** You do not need to reinstall. Keep your current desktop environment and add Ubuntu Studio packages with [**Ubuntu Studio Installer**](/help/ubuntu-studio-installer/).
{{< /note >}}

### Try before Installing (3 Steps)

{{< steps >}}
{{< step "Download the ISO" >}}
Download the 64-bit (amd64) ISO above. It works on both Intel and AMD computers.
{{< /step >}}
{{< step "Write to an 8 GB+ USB stick" >}}
Follow the [Ubuntu USB creation guide](https://ubuntu.com/tutorials/install-ubuntu-desktop#3-create-a-bootable-usb-stick). The image is about 7 GB.
{{< /step >}}
{{< step "Boot and test live" >}}
Start your PC from the USB stick to try all included creative apps without touching your hard drive.
{{< /step >}}
{{< /steps >}}

### System Requirements {#requirements}

| Component | Minimum | Recommended |
|---|---|---|
| **CPU** | Intel Core 2 Duo equivalent (64-bit Intel or AMD) | Intel Core i5 equivalent or better |
| **RAM** | 4 GB | 16 GB |
| **Drive Space** | 32 GB | 64 GB or more for audio/video projects |

### Verify ISO Checksum (Optional)

To confirm your download is not corrupted, compare its SHA256 checksum against the `SHA256SUMS` file under *Checksums & Mirrors* using `sha256sum`. See [how to verify Ubuntu downloads](https://ubuntu.com/tutorials/how-to-verify-ubuntu).

{{< next-bar
  label="Next step"
  title="Downloaded the ISO? Follow the 5-step Getting Started guide"
  text="Create a bootable USB stick, try Ubuntu Studio live without touching your drive, and check your audio setup."
  heading="h3"
  primary_label="Getting Started (5 steps)" primary_url="help/getting-started/"
  secondary_label="Need help?" secondary_url="help/" >}}
