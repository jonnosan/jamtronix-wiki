# Roland JV-880

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the JV-880 multitimbral synthesizer module (1U rack), the JV-80 keyboard's sound engine. Its larger sibling has its own folder, [jv-1080](https://wiki.jamtronix.com/jv-1080/index.md), which also covers the JV-880 from the documents and has a read of the JV-1080's 1.02 program, on a different CPU (SH-1) |
| I3 | Firmware studied | **1.01** (92/12/14 in its test-mode banner): the CPU's internal 32 KB ROM (IC16) and the 256 KB program ROM (IC17), both read; addresses in this folder are CPU addresses for that build, with the two ROMs loaded together as in [J1](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#J1) |
| I4 | Units examined | none; nothing was sent to a unit |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1992 (documented: the owner's manual and its MIDI implementation are dated 1992; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| I8 | Latest official firmware | 1.01, the newer of the two IC17 builds [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) names (reported); Roland offers no update file |
| I9 | Program storage | Split: 32 KB mask ROM inside the H8/532 plus a 256 KB ROM in a 32-pin socket (documented); the internal part holds the vectors, kernel and MIDI engine, IC17 mostly data and a few routines (code) ([V1](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#V1), [V2](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#V2)) |
| I10 | Update path | Chip swap: Roland's service parts replace the CPU and IC17 together for a revision (documented); no loader over MIDI or card, and no download command in the 1.01 receive code (code) ([U1](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra with an H8/500 module, language `H8:BE:16:H8520Max` (code); [Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) and [giulioz/jv880_juce](https://github.com/giulioz/jv880_juce) run the firmware (reported); see [J1](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#J1)–[J6](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#J6) |
| I12 | Hazards | Test 10 and Factory Preset load the factory data over user memory (documented); DT1 SysEx writes any user memory at once (documented); the memory and RAM-card tests write to RAM and the card (code: the test menu text) |
| I13 | How a custom build gets in | Only by new chips, a replacement CPU among them (inferred); the core program is in the CPU's mask ROM, so a new IC17 alone can't replace it (inferred from [V1](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#V1) and [U2](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md#U2)); editing IC17's data alone would change sounds and text; untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Roland's address-mapped SysEx (RQ1, DT1, model `46`), GS scale tune (model `42`), the base addresses, bank select | [midi-documented.md](https://wiki.jamtronix.com/jv-880/midi-documented/index.md) |
| S2 | Undocumented MIDI | one branch in the 1.01 receive code that also takes model bytes `3F`–`41`, purpose unknown; no screen read or key press | [midi-undocumented.md](https://wiki.jamtronix.com/jv-880/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from the service notes; the memory map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) and [giulioz/jv880_juce](https://github.com/giulioz/jv880_juce), matching the code | [hardware.md](https://wiki.jamtronix.com/jv-880/hardware/index.md) |
| S4 | Boot and firmware update | the two ROMs, the boot path and kernel from the code, the test mode, a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | what each memory holds; the contents of IC17 by region | [file-formats.md](https://wiki.jamtronix.com/jv-880/file-formats/index.md) |
| S6 | Menu map | the modes and Utility functions from the owner's manual, the test mode from the service notes; a script can't navigate it | [menu-map.md](https://wiki.jamtronix.com/jv-880/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The core program is inside the CPU.** The internal 32 KB ROM holds the reset vector (`00 00 07 DA`), a small preemptive multitasking kernel reached by `TRAPA` calls, and the whole MIDI and SysEx engine; IC17 is mostly data (patches, performances, demo songs, parameter tables, screen text) plus a few routines IC16 calls, such as the DT1 buffer helper at `0x2E800` | code |
| F2 | **The SysEx engine matches Roland's documents**: the receive check takes `41`, the device ID (unit number − 1) and model `46`; the DT1 sender at `0x7111` builds `F0 41 dev 46 12 … sum F7` with the documented checksum | code; documented |
| F3 | **No remote panel**: the LCD is driven write-only and no message sends the screen back; the key matrix is scanned locally and no message writes it; the documented RQ1/DT1 map reaches every parameter instead | code |
| F4 | **A second model check**: after model `46`, a block gated by a RAM flag also takes `42`, which is the documented GS scale tune, and `3F`, `40`, `41`, whose purpose is unknown ([U1](https://wiki.jamtronix.com/jv-880/midi-undocumented/index.md#U1)) | code; documented (GS) |
| F5 | **Test mode**: EDIT + COMPARE held at power-on shows the version and eleven tests; its menu text is in IC17 | documented (service notes); code (the text) |
| F6 | **It runs in emulation on its own firmware**: [Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) with giulioz's JV-880 support, the plug-ins built on it, and an FPGA core, [gmcnaught/JV-880-MiSTer](https://github.com/gmcnaught/JV-880-MiSTer) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/jv-880/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
