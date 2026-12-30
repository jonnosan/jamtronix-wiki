# MFB Tanzbär 2

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MFB, Ingenieurbüro Manfred Fricke, Berlin. Manfred Fricke died in June 2021 (reported: [CDM, 29 Jun 2021](https://cdm.link/2021/06/rip-berlin-synth-drum-machine-legend-manfred-frickes-of-mfb/)); owners have since reported that MFB no longer answers and has ceased operating (reported: [Elektronauts, Tanzbär mk1 thread](https://www.elektronauts.com/t/mfb-tanzbar-mk1/586?page=4)), and the mfberlin.de domain now carries an unrelated site (reported, 31 Dec 2026) |
| I2 | Model(s) covered | the **Tanzbär 2** hybrid drum computer (2018): eight analogue instruments with an analogue bass synth, eight sample-based instruments with user-loadable sample slots, two MIDI tracks, an LCD, USB-MIDI. A different machine from the [Tanzbär](https://wiki.jamtronix.com/tanzbar/index.md) of 2013 |
| I3 | Firmware studied | none read. Both editions of the manual (Dec 2018) name OS 1.03; owners report 1.07 and a beta 1.08b in MFB's last tools package (reported) |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2018: announced at Superbooth in May 2018 (reported: [gearnews](https://www.gearnews.com/superbooth-2018-mfb-announce-tanzbar-2-hybrid-drum-machine)), in the shops from October 2018 (reported: [gearnews](https://www.gearnews.com/tanzbar-2-the-hybrid-drum-computer-from-mfb-is-ready-to-make-beats)) |
| I8 | Latest official firmware | 1.08b, a beta, with 1.07 the last release (reported: [Gearspace, Tanzbar 2 thread](https://gearspace.com/threads/tanzbar-2.1214164/page-14)); the manuals name 1.03 (documented) |
| I9 | Program storage | not known; the CPU is not identified ([hardware.md](https://wiki.jamtronix.com/tanzbar-2/hardware/index.md#H1)) |
| I10 | Update path | an OS `.syx` over DIN MIDI from MFB's Bootloader tool; the unit started in its update loader ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar-2/boot-and-firmware/index.md#U1)) (documented) |
| I11 | Tools to start with | not known; [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) holds the sample-transfer protocol in code (reported) |
| I12 | Hazards | an update loader on a power-on key pair, which the two manual editions give differently ([K1](https://wiki.jamtronix.com/tanzbar-2/boot-and-firmware/index.md#K1)) (documented); one unit reported stuck in it after an update by a generic SysEx tool ([U4](https://wiki.jamtronix.com/tanzbar-2/boot-and-firmware/index.md#U4)) (reported) |
| I13 | How a custom build gets in | through the update loader, as MFB's `.syx` does (inferred); the file format is not decoded, and nothing is known of how a stuck loader is left ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar-2/boot-and-firmware/index.md#open-questions)) |
| I14 | Memory | 99 pattern locations (the first 16 MFB's presets), 16 chains; sample memory for the eight sample instruments, at most 8 s a sample (documented) |
| I15 | Processor | not identified: no document, photo or teardown found names it (see [hardware.md](https://wiki.jamtronix.com/tanzbar-2/hardware/index.md#H1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the manual: the note and CC chart (p. 26–27), the MIDI setup functions, the pattern dump; the chart's two clashing note numbers flagged | [midi-documented.md](https://wiki.jamtronix.com/tanzbar-2/midi-documented/index.md) |
| S2 | Undocumented MIDI | the **sample-transfer SysEx** (`F0 00 21 0B 0A 00 …`), from the code of [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) (reported); the pattern dump and the OS file not decoded | [midi-undocumented.md](https://wiki.jamtronix.com/tanzbar-2/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the sockets, the voices and the panel from the manual; no chip identified | [hardware.md](https://wiki.jamtronix.com/tanzbar-2/hardware/index.md) |
| S4 | Boot and firmware update | the update loader and its **two conflicting key pairs**; versions 1.03, 1.07, 1.08b; the stuck-loader report | [boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar-2/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | pattern memory, the sample slots as the third-party app lays them out | [file-formats.md](https://wiki.jamtronix.com/tanzbar-2/file-formats/index.md) |
| S6 | Menu map | the modes and the sixteen shift functions with their sub-pages, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tanzbar-2/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The update loader's keys differ between the manual's editions:** the English edition says hold the DATA3 and DATA4 keys while switching on; the German edition says hold the DATA1 and DATA2 encoders pressed. Both editions were made the same day (Dec 2018) and both name OS 1.03. Which the unit obeys is not known to us | documented ([EN manual](https://www.allfordj.ru/upload/iblock/fc5/rukovodstvo_polzovatelya_mfb_tanzbar_2.pdf), p. 25; [DE manual](https://cdn.korn.eu/documents/product/265803_m.pdf), p. 25) |
| F2 | **Sample transfer is SysEx `F0 00 21 0B 0A 00 cmd …`:** `00 21 0B` is MFB's maker ID; command `02` opens a slot (a 7-bit CRC, the slot number, the block count), `04` carries 16 sixteen-bit samples in 48 bytes, `03` and `05` open and close each section of 128 blocks, `06` and `07` end it. Mono, 44.1 kHz | reported ([linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app)) |
| F3 | The same CRC routine is in MFB's own Tanzmaus sample tool ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)), and the Tanzmaus frames start `00 21 0B 04 00`: the byte after the maker ID likely names the model (`0A` Tanzbär 2, `04` Tanzmaus) | reported; the model byte inferred |
| F4 | Updates go over **DIN MIDI only** (the German edition says USB won't do), as a `.syx` sent by MFB's Bootloader tool; progress shows on the display and as red step lights filling left to right, then the display says done | documented (manual p. 25) |
| F5 | An owner who sent the update with a generic SysEx tool instead of MFB's Bootloader was left **stuck in bootloader mode**; owners report MFB no longer helps | reported ([Gearspace, Tanzbar 2 thread](https://gearspace.com/threads/tanzbar-2.1214164/page-14)) |
| F6 | The chart prints two clashes: note 53 for both Snare 2 and Tom/Conga 1's conga, note 49 for both Crash 1 and Ride; and Kick 1's attack on CC 0, which most senders use as bank select | documented (manual p. 26–27); the clash is our reading |
| F7 | **Power is 5 V on a micro-USB socket** (0.5 A printed on the panel drawing); USB-MIDI on a separate USB socket | documented (manual p. 8–9) |

Related: the [Tanzbär](https://wiki.jamtronix.com/tanzbar/index.md) (2013) and the [Tanzmaus](https://wiki.jamtronix.com/tanzmaus/index.md), MFB's other drum machines.

## Sources

[sources.md](https://wiki.jamtronix.com/tanzbar-2/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
