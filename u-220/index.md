# Roland U-220 and U-110

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the U-220 RS-PCM Sound Module (1U, six parts and rhythm, effects, two PCM card slots) and the U-110 PCM Sound Module before it (six parts, four card slots, no reverb). The U-20 keyboard is the U-220's sibling, noted where the sources compare them |
| I3 | Firmware studied | U-220 1.02 read here: a 128 KB image identical to MAME's `u220` 1.02 set ([R1](https://wiki.jamtronix.com/u-220/sources/index.md#R1)); U-110 2.00 and 2.03 not read here, disassembled by others ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md), [eliggett/emu110](https://github.com/eliggett/emu110)). Addresses in this folder are for U-220 1.02 unless marked |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | U-110 1988, U-220 1989 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)) |
| I8 | Latest official firmware | U-220 1.02, dated 16 Feb 1990; U-110 2.03 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp), [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| I9 | Program storage | One 128 KB EPROM or mask ROM (U-220 IC8); one 64 KB one on the U-110 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)); see [V1](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md#V1) |
| I10 | Update path | A chip swap (inferred); no loader is documented, and builds 1.01 and 1.02 came as an EPROM and a mask ROM ([V1](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md#V1), reported) |
| I11 | Tools to start with | Ghidra with its built-in `MCS96:LE:16` language (code: the 1.02 read, [Ghidra quick start](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md#ghidra-quick-start)), and the firmware running in emulators (reported); [Ostrich 220](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-220), [U220-Emulator](https://github.com/rjburrows/U220-Emulator), [U110-Emulator](https://github.com/rjburrows/U110-Emulator) |
| I12 | Hazards | The U-220's test mode does a soft reset and holds Memory Initialize (reported: [llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html)); a SysEx DT1 to a patch address overwrites it (documented) |
| I13 | How a custom build gets in | A new program EPROM in IC8 (U-220) or IC9 (U-110) (inferred); undone by refitting the old chip; custom sound cards need no firmware change ([u110-romhex-studio](https://github.com/yuyoi/u110-romhex-studio), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Roland's address-mapped SysEx (RQ1/DT1, model `2B` and `23`), restated with what editors found missing from Roland's U-110 pages | [midi-documented.md](https://wiki.jamtronix.com/u-220/midi-documented/index.md) |
| S2 | Undocumented MIDI | nothing beyond Roland's documented RQ1/DT1 set found in the 1.02 code (no handshake); the U-110 patch layout Roland left out, reverse-engineered by [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110); the U-220's patch effect bits from its emulator's authors ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) | [midi-undocumented.md](https://wiki.jamtronix.com/u-220/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the U-220's board and banked map from its firmware; the U-110's map from its service notes, as MAME carries it | [hardware.md](https://wiki.jamtronix.com/u-220/hardware/index.md) |
| S4 | Boot and firmware update | versions, the 1.02 start-up path and test-mode list from the code, the test modes' keys, chip updates, a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the PCM card format and its two address orders; bulk dump sizes | [file-formats.md](https://wiki.jamtronix.com/u-220/file-formats/index.md) |
| S6 | Menu map | the U-220's menus and test mode; U-110 test mode; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/u-220/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Both units' firmware runs in emulators** with the sound chips rebuilt from the hardware: [Ostrich 220](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-220) (with a MAME driver in [Helge666/mame](https://github.com/Helge666/mame/tree/u220)), [U220-Emulator](https://github.com/rjburrows/U220-Emulator), [Voltaire 110](https://github.com/eliggett/emu110) and [U110-Emulator](https://github.com/rjburrows/U110-Emulator); mainline [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp) has a skeleton | reported |
| F2 | **An Intel MCS-96 CPU at 12 MHz** (P8098 on the U-220, 8097BH on the U-110) and Roland's "LP" PCM chip pair MB87419/MB87420, as in the CM-32P and [R-8](https://wiki.jamtronix.com/r-8/index.md); the U-220 adds a Toshiba effects DSP (TC23SC140AF) whose 256-word program is loaded from the EPROM | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| F3 | **Hidden test modes**: on the U-110, DEC + INC at power-on (the ROM version first); on the U-220, MARK + JUMP + ENTER from ROM Play mode. Both reach a battery check; the U-220's also holds Memory Initialize (the U-110's factory reset is PART + EDIT at power-on, [K4](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md#K4)) | reported ([llamamusic](https://llamamusic.com/u20/u-20_battery_replacement.html); it takes the U-220's initialise steps from Roland's service notes) |
| F4 | **Roland's U-110 SysEx pages leave out the patch format**; [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110) worked it out: a patch is 128 bytes, nibbled into two DT1 messages, and single stored patches can't be requested, only all 64 at once | reported |
| F5 | **SN-U110 cards are plain ROM**: a header naming the card, then tone records and 8-bit delta-coded samples, with address and data lines scrambled by tables in the firmware. New cards are built from WAV files by [u110-romhex-studio](https://github.com/yuyoi/u110-romhex-studio) and tried on a U-110 | reported |
| F7 | **U-220 1.02's test mode has twelve items** in its text: 11 Memory Initialize and 12 Factory Data Load after these ten: LCD contrast and LED, RAM (read/write and battery voltage), PCM card, PCM ROM A–F, switches, MIDI loop-back, **DAC MSB adjust ("Adjust VR1", a calibration step)**, two sound tests and an effects test ([T1](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md#T1)); the keys that open it are as reported ([K2](https://wiki.jamtronix.com/u-220/boot-and-firmware/index.md#K2)), not traced in the code | code (screen text); reported (the keys) |
| F8 | **The 1.02 code builds SysEx as `F0 41 dd 2B 12 …` with Roland's checksum and checks no handshake bytes** (`43`, `45`, `4F` appear in no compare), matching Roland's RQ1/DT1-only set; the [D-110](https://wiki.jamtronix.com/d-110/index.md) carries the full handshake | code; documented (RQ1/DT1) |
| F9 | At start-up the 1.02 code loads the effects DSP's program from the EPROM at `0x1A000` (256 words of 24 bits) through the window, bank `94` | code |
| F6 | The U-220's front-panel MIDI lamp is not driven by the firmware; it very probably follows the MIDI input line itself | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md), traced in emulation) |

Listed in altstrument: [U-220](https://altstrument.org/devices/roland-u-220) and [U-110](https://altstrument.org/devices/roland-u-110)
(emulators and the card builder; no custom firmware for either unit). Not in the
[awesome-music-gear-firmware list](https://github.com/Lapin/awesome-music-gear-firmware#roland). Related: the
[R-8](https://wiki.jamtronix.com/r-8/index.md), whose sound cards use the same data format and wiring (reported:
[Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/README-ANALYSIS.md)), and
[yuyoi/D70-Rosetta-Os](https://github.com/yuyoi/D70-Rosetta-Os), a custom OS for the D-70, which reads the same cards.

## Sources

[sources.md](https://wiki.jamtronix.com/u-220/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
