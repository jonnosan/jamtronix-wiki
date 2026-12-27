# Roland SP-404 family (SP-404, SP-404SX, SP-404A, SP-404MKII)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | **SP-404MKII** (2021), the main subject of this folder; the earlier **SP-404** (2005, CompactFlash), **SP-404SX** (2009, SD card) and **SP-404A** (2017, the SX in an AIRA case; it runs the SX's firmware, though at least one unit shipped with a build 1.08 that Roland never published, reported by [jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/adr/0003-accept-downgrading-the-sp-404a-from-1.08.md)), for hardware facts and card formats. The Stones Throw edition of the MKII is a cosmetic variant and is not treated apart |
| I3 | Firmware studied | none read by us. Facts come from Roland's documents for MKII system programs up to **5.52**, SX system **1.07** and SP-404 system **1.04**, and from other people's published work on those builds |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | SP-404 2005, SP-404SX 2009 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_SP-404)); SP-404A 2017 (documented: [Roland press release](https://www.roland.com/us/company/press_releases/2017/ROLAND-INTRODUCES-SP-404A-LINEAR-WAVE-SAMPLER/)); SP-404MKII announced 13 Oct 2021 (documented: [Roland press release](https://www.roland.com/us/company/press_releases/2021/Roland-Announces-SP-404MKII-Creative-Sampler-and-E/)) |
| I8 | Latest official firmware | MKII: system program **5.52**, June 2026 (documented: [Roland](https://www.roland.com/global/support/by_product/sp-404mk2/updates_drivers/174cc2fc-ddb2-4128-87a0-848b882cdcea/)); SX: **1.07**, undated (documented: [Roland](https://www.roland.com/us/support/by_product/sp-404sx/updates_drivers/39ba2f11-6740-46d0-9286-0229f3c71bf7/)); SP-404A: Roland's [SP-404A page](https://www.roland.com/global/support/by_product/sp-404a/updates_drivers/) offers no system update; a factory build **1.08** that Roland never published is reported, and installing the SX's 1.07 over it erases it for good (reported: [jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/adr/0003-accept-downgrading-the-sp-404a-from-1.08.md)); SP-404: **1.04**, undated (documented: [Roland](https://www.roland.com/global/support/by_product/sp-404/updates_drivers/21b13e64-a247-438e-85bb-2589ce9fc656/)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the MKII (chart version 5, note map, effect numbers, MIDI settings) and the SX (chart 1.00); no SysEx is documented for any model | [midi-documented.md](https://wiki.jamtronix.com/sp-404/midi-documented/index.md) |
| S2 | Undocumented MIDI | reported by others: the MKII's USB serial link (files, pad parameters, pad preview, a Roland-headed SysEx file channel), a loop marker note on USB MIDI, and the Roland-format packets between the MKII's two processors. Nothing tried by us | [midi-undocumented.md](https://wiki.jamtronix.com/sp-404/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips of all three generations from service notes and others' board work; the MKII memory map as reported by [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab) | [hardware.md](https://wiki.jamtronix.com/sp-404/hardware/index.md) |
| S4 | Boot and firmware update | Roland's update procedure and version history for every model; the MKII loader and the files that can brick it, and the SX update container, as reported by others | [boot-and-firmware.md](https://wiki.jamtronix.com/sp-404/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | MKII project, sample and pattern files; SX pad table and patterns; card folders for all three generations | [file-formats.md](https://wiki.jamtronix.com/sp-404/file-formats/index.md) |
| S6 | Menu map | the MKII's main modes and utility pages from the reference manual; the SX's FUNC pages in outline; no script can navigate the panel, though the MKII's USB link can press EXIT and play pads | [menu-map.md](https://wiki.jamtronix.com/sp-404/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The MKII has a second, undocumented USB device: a CDC-ACM serial port** (`0582:02E7`) beside the audio and MIDI device (`0582:0281`), both behind an on-board hub. Roland's app uses it to move files, set every pad parameter, audition pads and switch projects; its file channel carries Roland-headed SysEx (`F0 41 7A …`) | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/00-findings.md), [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |
| F2 | **No SysEx on MIDI for any model**: Roland's charts mark it neither sent nor received (MKII chart version 5, SX chart 1.00) | documented |
| F3 | **The MKII's normal update never rewrites its loader**, but update files under other names (a "whole" image, a BMC image) and service console commands left in the system program can erase it | reported ([jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/docs/SAFETY.md)) |
| F4 | **Three generations, three processors**: NEC V850 (µPD703107) in the SP-404, Renesas SH7263 (SH-2A) in the SX and A, NXP i.MX RT1062 (Cortex-M7) with a Roland BMC DSP in the MKII | documented (SP-404 service notes, by part number; the V850 family inferred); reported for the SX and MKII ([jeromeboivin/404next](https://github.com/jeromeboivin/404next/blob/main/docs/hardware/soc.md), [jjjadeRRR/404Lab](https://github.com/jjjadeRRR/404Lab/blob/main/knowledge/notes/hardware.md)) |
| F5 | **Factory test modes**: the SP-404's is entered by holding PITCH, VINYL SIM and HOLD at power-on and erases user data; the SX firmware enters its own test pages from a key combination or a test file on the card | documented (SP-404 service notes); reported for the SX ([good-scoop-labs/sp-404sx-extrafirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware/blob/main/docs/DEV_NOTES.md)) |
| F6 | **Third-party firmware exists for both later generations**, all built by patching Roland's own update file: [EXTRAfirmware](https://github.com/good-scoop-labs/sp-404sx-extrafirmware) and [404Next](https://github.com/jeromeboivin/404next) for the SX and A; [DOOM OS](https://github.com/klangfeld-labs/doom-os), [SP-ETC](https://github.com/tracelistener/SP-ETC), [Side-Piece](https://freakierfirmware.com/sp-404mk2/) and [Tallfree](https://github.com/izzieg-byte/tallfree) for the MKII; and a full-machine emulator for each: [nickpetty/dm-404](https://github.com/nickpetty/dm-404) (MKII) and [jeromeboivin/404next](https://github.com/jeromeboivin/404next) (SX) | reported |
| F7 | **MKII samples are stored as `RFWV` files**: a 512-byte header with an MD5 of its own fields, then 48 kHz 16-bit big-endian PCM; the pad table `PADCONF.BIN` starts `RFPD` | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md)) |
| F8 | **The MKII reads SX and A projects**: since system 4.04 it imports an SP-404SX card's project and converts it | documented |
| F9 | The MKII sends a note on channel 13, note 48, on USB MIDI at the start of each pattern loop, which no chart lists | reported ([moahbeatlab/404tui](https://github.com/moahbeatlab/404tui/blob/main/docs/unit-messages.md)); untried by us |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/sp-404/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
