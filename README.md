# JN-106 for Maschine+

**A six-voice Juno-60 and Juno-106 emulation for standalone Maschine+.** CreativeCave ported [sd88me’s JN-106 for MPC and Force](https://github.com/sd88me/mpc-vst-jn106) to Linux VST3 and arranged the controls across seven pages on the two Maschine+ displays.

The engine is [Ultramaster KR-106 by Karl LaRocca](https://github.com/kayrockscreenprinting/ultramaster_kr106). It models the IR3109 filter, BA662 amplifier and MN3009 bucket-brigade chorus. The 60 and 106 settings change how the envelope responds to the sliders. The 106 model also reproduces the discrete pitch updates of the original control electronics.

All **256 factory patches** are built in. Touch an encoder to browse the original bank and slot numbers, play a chord on the pads and use the panel buttons to move between oscillator, filter, envelope and chorus. No external ROMs are required.

CreativeCave v0.1.0 · NativeOS 2.4 · Maschine 3.7.3 · Linux x86-64 VST3

[All instruments](https://github.com/photogeen/creativecave-plugins) · [**Download SD ZIP**](https://github.com/photogeen/maschine-vst-jn-106/releases/download/v0.1.0/JN-106-0.1.0-MaschinePlus.zip) · [Releases](https://github.com/photogeen/maschine-vst-jn-106/releases) · [Licence](LICENSE)

## Screens

![JN-106 on both Maschine+ displays](screens/preview-1.png)

<details>
<summary>Explore the other panel views</summary>

**DCO**

![JN-106 DCO](screens/preview-2.png)

**FILTER**

![JN-106 FILTER](screens/preview-3.png)

**LFO**

![JN-106 LFO](screens/preview-5.png)

**ARP**

![JN-106 ARP](screens/preview-6.png)

**SYSTEM**

![JN-106 SYSTEM](screens/preview-7.png)

**Plug-in browser**

![JN-106 browser](screens/overview.png)

</details>

Rendered from the Maschine+ panel artwork. The host adds the top button row and live value text.

## Factory banks and patch selection

![JN-106 bank and patch browser on Maschine+](screens/preview-picker.png)

Touch encoder 1 on **PLAY** to choose a bank and encoder 2 to browse its 64 patches. Turn to scroll and hold **SHIFT** for finer selection. The two digits identify a group and a slot, each numbered 1–8.

| Banks | Sounds | Model recalled |
| --- | ---: | --- |
| 60 A and 60 B | 128 | J60 |
| 106 A and 106 B | 128 | J106 |

Switching banks keeps the slot number. Loading a patch recalls its model and sound settings while preserving volume, tuning, arpeggiator and performance controls. To compare the two models with the same patch settings, change **Model** on SYSTEM.

## What to listen for

Start with **60 A · 11 Strings 1**. Hold a chord, open FILTER and turn encoder 2 down until the top end softens. On ENV, compare Chorus Off, I and II with the last three encoders. The chorus uses two modulated delay lines moving in opposite directions, which gives sustained chords their stereo movement.

![JN-106 envelope, VCA mode and three chorus controls](screens/preview-4.png)

For a rhythmic patch, turn on Hold on PLAY and switch to ARP. Choose a direction and range, then select Sync and a division to follow the project tempo. With Sync disabled, Rate sets the speed directly.

## Panel guide

| Button | Page | Controls |
| --- | --- | --- |
| 2 | PLAY | Bank, patch, volume, tuning, mode, portamento, hold and pitch bend |
| 3 | DCO | Range, pulse, saw, sub, noise and PWM |
| 4 | FILTER | High-pass, cutoff, resonance, polarity, modulation and VCA level |
| 5 | ENV | ADSR, VCA mode and chorus |
| 6 | LFO | Rate, delay, mode, DCO modulation, bend depth and mod wheel |
| 7 | ARP | Direction, range, rate, sync, division, key limit and transpose |
| 8 | SYSTEM | Model, oversampling, oscillator type, velocity response and mono retrigger |

## Performance

The KR-106 engine uses six voices at the host sample rate. Try 1× VCF oversampling on SYSTEM if a busy project struggles at 2×. ARP SYNC depends on tempo and musical position from the host. The VST3 exposes 53 parameters.

## Install

1. Download the **MaschinePlus.zip** asset from Releases and unzip it on your computer. Save your project and back up your SD card.
2. Merge the included **Native Instruments** folder into the SD card root. On macOS, use **Merge** or copy the contents into the matching folders. Never replace the entire existing folder.
3. On Maschine+, enable **Settings → System → Advanced → Custom VSTs → RESCAN**. In the first Sound slot choose **Instrument → VST3 → CreativeCave → JN-106**.

### Interactive PANEL · once for all three instruments

If your current CreativeCave panel already works, skip this step. The VST3 works with standard Maschine controls without a resource export.

1. Choose **Custom Resources → EXPORT** and open the included `Setup.html` on your computer. It works offline in a current desktop browser. No terminal or Python is required.
2. Select the SD card’s `Native Instruments/Maschine Resources/Built-in/3.7.3` folder. For MINI-JV, also select your own ROMs or your existing `catalog.tsv` to preserve the patch list.
3. Click **Prepare SD files → Save ZIP**. Unpack the private ZIP, merge its **Native Instruments** folder onto the card and enable **Custom Resources → RELOAD**. Button 4 opens **PANEL**. Button 1 returns.

Setup uses your local copy of five NI host files to add the PANEL button and browser graphics. The [NI example licence](https://github.com/photogeen/creativecave-plugins/blob/main/panel/LICENSE.txt) excludes host files from the MIT grant. Keep generated files private. If another custom overlay changes these files, back it up and merge the changes manually.

## Build from source

The Linux bundle in [SD/Native Instruments/VST](SD/Native%20Instruments/VST) ships with its source. Use Rust 1.100.1, the `x86_64-unknown-linux-gnu` target, Zig 0.14.1 and Python 3. The Rust dependencies are vendored. From this directory run

```sh
rustup target add x86_64-unknown-linux-gnu
chmod +x zigcc
sh build.sh
```

The build writes the bundle under `SD`. The installer verifies the original bundle and panel PNGs against `SHA256SUMS`. For a modified build, review the changes and update the corresponding hashes before packaging. The test host in [examples](examples) loads the Linux module directly. The shared [panel code](https://github.com/photogeen/creativecave-plugins/tree/main/panel) uses your local NI export.

## Licence and credits

**[GPL-3.0-only](LICENSE)**. CreativeCave adapted the VST3 wrapper, parameter layout, state handling and panel for Maschine+ on 17 December 2026.

Thank you to **[sd88me](https://github.com/sd88me/mpc-vst-jn106/tree/57f511de4b540507accee449ae894ac799c2b687)** for the original port and for publishing the sources. Thank you to [Karl LaRocca and the Ultramaster KR-106 contributors](https://github.com/kayrockscreenprinting/ultramaster_kr106) for the synth engine and presets. See [authors](upstream/UPSTREAM-AUTHORS) and [DSP changes](upstream/src/VENDORED.md). The Maschine port connects the engine to a new VST3 host interface and redraws its controls across both displays.

The VST3 wrapper builds on [vst3-rs](https://github.com/coupler-rs/vst3-rs) and its gain example. See [VST3-RS-LICENSE](VST3-RS-LICENSE), [vendored licences](vendor), [runtime notices](licenses) and the [NI Lab panel licence](https://github.com/photogeen/creativecave-plugins/blob/main/panel/LICENSE.txt). The browser instrument illustration is AI-generated. Product names belong to their respective owners. This independent community port has no manufacturer affiliation.
