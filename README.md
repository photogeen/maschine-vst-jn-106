# JN-106 for Maschine+

**A six-voice Juno-60 and Juno-106 emulation for standalone Maschine+.** CreativeCave ported [sd88me’s JN-106 for MPC and Force](https://github.com/sd88me/mpc-vst-jn106) to Linux VST3 and arranged the controls across seven pages on the two Maschine+ displays.

The engine is [Ultramaster KR-106 by Karl LaRocca](https://github.com/kayrockscreenprinting/ultramaster_kr106). It models the IR3109 filter, BA662 amplifier and MN3009 bucket-brigade chorus. The 60 and 106 settings change how the envelope responds to the sliders. The 106 model also reproduces the discrete pitch updates of the original control electronics.

All **256 factory patches** are built in. Touch an encoder to browse the original bank and slot numbers, play a chord on the pads and use the panel buttons to move between oscillator, filter, envelope and chorus. No external ROMs are required.

CreativeCave v0.1.0 · NativeOS 2.4 · Maschine 3.7.3 · Linux x86-64 VST3

[All instruments](https://github.com/photogeen/creativecave-plugins) · [Download with source](https://github.com/photogeen/maschine-vst-jn-106/archive/refs/heads/main.zip) · [Licence](LICENSE)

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

Tested target **NativeOS 2.4.0 · Maschine 3.7.3 · standalone Maschine+**. Save your project and back up your SD card first.

1. Download this repository and the [CreativeCave installer](https://github.com/photogeen/creativecave-plugins/archive/refs/heads/main.zip). Unzip side by side and remove the `-main` suffix from both folder names.
2. On Maschine+, open **Settings → System → Advanced → Custom Resources → EXPORT**. Use the resulting Built-in folder on your computer. Run the following in the parent directory with Python 3.10 or later.

```sh
python3 creativecave-plugins/install.py "/path/to/Built-in/3.7.3" SD-ready maschine-vst-jn-106
```

3. Merge the contents of `SD-ready` into the SD card root. Preserve existing files. If you have other overlays or CreativeCave instruments, follow the [combined installation guide](https://github.com/photogeen/creativecave-plugins#installation) before copying.
4. Enable **Custom VSTs → RESCAN** and **Custom Resources → RELOAD**. In the first Sound slot select **Instrument → VST3 → CreativeCave → JN-106**. Press button 4 for **PANEL** and button 1 for **BACK**. Turn the encoder below a control to change it.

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
