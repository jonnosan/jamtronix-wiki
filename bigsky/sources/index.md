# Strymon BigSky: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | BigSky user manual | Rev D, May 2019 | [strymon.net](https://www.strymon.net/manuals/BigSky_UserManual_RevD.pdf), linked from the [BigSky support page](https://www.strymon.net/support/bigsky/) | controls, Globals, power-on keys, MIDI specification, specifications |
| D2 | BigSky factory preset settings | March 2014 | [strymon.net](https://www.strymon.net/documents/BIGSKY_Factory_Presets.pdf) | the factory set (not reproduced here) |
| D3 | BigSky firmware revision release notes | page as of 20 Dec 2026 | [strymon.net](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/) | builds, dates, changes, the test mode's level test |
| D4 | Firmware Update Procedure (TimeLine, Mobius, BigSky) | 2014, inside the 1.49 update zip | [bigsky_firmware_1v49.zip](https://www.strymon.net/downloads/bigsky/bigsky_firmware_1v49.zip) | the update route |
| D5 | How to perform a factory reset on BigSky, TimeLine and Mobius | support FAQ | [strymon.net](https://www.strymon.net/faq/how-to-perform-a-factory-reset-on-timeline-and-mobius/) | the Globals reset (TYPE at power-on) |
| D6 | Using MIDI to control your Strymon pedals | blog article | [strymon.net](https://www.strymon.net/using-midi-control-pedals-2/) | default channel; the `MIDIST` item on sibling pedals |
| D7 | BigSky product page; "DSP anyway" | web pages | [product page](https://www.strymon.net/product/bigsky/), [DSP anyway](https://www.strymon.net/dsp-anyway/) | the SHARC and its clock |
| D8 | Strymon Update | 2.0.4.8 (June 2026) | [Strymon Update support page](https://www.strymon.net/support/strymon-update-2/) | the current updater; its bundled BigSky file |

## Firmware builds read

All issued by Strymon. Read for their message framing only. The file-store links are Strymon's own public bucket
(`https://strymon.s3.amazonaws.com/pkgs/`), which its updaters use.

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| W1 | 1.11 | 372,554 | `0d03c42860a50f37c2471e5478cb47cfaf1cdc55bb1f32a12166967818ab4c9b` | [1203_0111_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0111_fw.syx) |
| W2 | 1.15 | 376,159 | `965f3dc0bccedc18342bc9adb4d4497cf437a6caaa950e94856d9eb17837168f` | [1203_0115_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0115_fw.syx) |
| W3 | 1.19 | 376,159 | `03b8f043d25806fca8e66745d826b82b312ad1fff62a320d00cb3d48cfe455f4` | [1203_0119_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0119_fw.syx) |
| W4 | 1.23 | 377,371 | `5f1f767c86d4211c6881b5c581c981e8bfd04fdea430200f70e8d71d3a797bcf` | [1203_0123_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0123_fw.syx) |
| W5 | 1.44 | 390,298 | `7c6387cb83e8ad658715c99b2ee05013ba0101ea91c2360995277f56101f5431` | [1203_0144_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0144_fw.syx); also [bigsky_firmware_1v44.syx](https://strymon.s3.amazonaws.com/human_fw/bigsky_firmware_1v44.syx) (same file) |
| W6 | 1.49 | 391,662 | `964584b9075d76cac9e3725beb1319c54c6baffd62b9e45a485620a29a36377b` | [1203_0149_fw.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0149_fw.syx); the same file is `BIGSKY 1v49.syx` in the [1.49 zip](https://www.strymon.net/downloads/bigsky/bigsky_firmware_1v49.zip) and `1203_0149_fwu.syx` inside Strymon Update 2.0.4.8 |
| W7 | factory presets (with 1.11) | 65,000 | `c78d9fbe9f4d8b64c0baff206f842255d026341de3fb1786e0305e97885ae205` | [1203_0111_fp.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0111_fp.syx); also in the 1.49 zip. Read for its framing and checksums only |
| W8 | user presets (with 1.11) | 195,000 | `43e56e8ee2542add07d590af90bc69f6f628b11d4a78592a008c6eed8a749175` | [1203_0111_up.syx](https://strymon.s3.amazonaws.com/pkgs/1203_0111_up.syx); also in the 1.49 zip. Read for its framing and checksums only |

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [strymon/spl](https://github.com/strymon/spl), Strymon Librarian 0.9.4.x (Qt, Apache 2.0 headers) | the source of every SysEx opcode on these pages |
| T2 | Strymon Nixie 1.0.0.3 and Strymon Librarian 0.9.4.44 installers, from Strymon's file store | checked for bundled firmware: none |
| T3 | [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) SHARC module, built from [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc) (ADSP-214xx, with a loader for Analog Devices boot streams) | ready for the image; not yet used |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [strymon/spl](https://github.com/strymon/spl) | Strymon's own librarian for TimeLine, Mobius and BigSky, open source: identity, preset read and write, private commands, the boot loader and updater |
| A2 | [keithlively1979/Strymon-SysEx-decoder](https://github.com/keithlively1979/Strymon-SysEx-decoder) | a browser decoder of TimeLine, Mobius and BigSky preset dumps, with a byte-by-byte layout of every machine |
| A3 | [gollumsluvslave/StrymonEditors](https://github.com/gollumsluvslave/StrymonEditors) | a Windows editor (C#, 2014) for the three pedals: preset fetch and push, a per-machine BigSky parameter map |
| A4 | [willdaly/BigSky](https://github.com/willdaly/BigSky) | a `.midnam` file of the factory preset names for sequencers |
| A5 | [LeeAllenAF/cygnusX2 TimeLine notes](https://github.com/LeeAllenAF/cygnusX2/blob/main/docs/hardware/devices/strymon-timeline.md) | a TimeLine time-set SysEx from Strymon support and a request list quoted from a BigSky forum thread |
| A6 | [levinelson/bigskymx-mcp](https://github.com/levinelson/bigskymx-mcp) | the **BigSky MX**'s USB SysEx protocol and preset format: a different platform, listed for comparison |
| A7 | [gravestench/pd-bigsky-reverb](https://github.com/gravestench/pd-bigsky-reverb) | a Pure Data reverb modelled on the BigSky's sound: not about the firmware |
| A8 | [FW//RADAR: Strymon BigSky](https://fwradar.com/p/strymon-bigsky) | a firmware tracker's page: the releases 1.15 (Feb 2014) to 1.49 (Mar 2019) with dates, and Strymon's notes for 1.49 |

No teardown, board photo, service document or ROM dump of the BigSky was found (searched 20 Dec 2026, including
[DBWBP's EPROM dumps](https://dbwbp.com/index.php/9-misc/37-synth-eprom-dumps) and
[The Synth Dump](https://thesynthdump.com/)).
