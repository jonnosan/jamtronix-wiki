# Elektron Octatrack (DPS-1, MKI and MKII)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Elektron |
| I2 | Model(s) covered | the Octatrack DPS-1 (MKI, 2010) and the Octatrack MKII; both run OS 1.40. Where a source names one model, the rows say so |
| I3 | Firmware studied | **none read by us.** The deep work is other people's: [mxldyn/octamax](https://github.com/mxldyn/octamax) (where the modding started; MKII-focused), [nordseele/octalab](https://github.com/nordseele/octalab) (notes made on an MKI), [sambanks/octabam](https://github.com/sambanks/octabam) and [repeat98/modwerk](https://github.com/repeat98/modwerk). This folder restates Elektron's manual and points at that work |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | MKI 2010, MKII 2017 (reported: [Synthtopia](https://www.synthtopia.com/content/2017/10/06/elektron-octatrack-mkii-now-shipping/)) |
| I8 | Latest official firmware | OS 1.40C (27 March 2025) (documented: [elektron.se](https://elektron.se/support-downloads/octatrack-mkii)) |
| I9 | Program storage | the OS image runs at `0x40000400`, below a boot loader that updates leave alone (reported: [B4](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#B4), [K3](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#K3)); which chip holds it is not known; patterns and parts in battery-backed RAM, projects on Compact Flash (documented: [H6](https://wiki.jamtronix.com/octatrack/hardware/index.md#H6)) |
| I10 | Update path | an OS `.bin` from the card, or `.syx` over DIN MIDI from the startup menu (documented: [U1](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#U2)); unit to unit with SEND UPGRADE (documented: [U3](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#U3)); Elektron publishes both files (documented: [B1](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#B1)) |
| I11 | Tools to start with | [OCTAMAX](https://github.com/mxldyn/octamax) decodes and rebuilds the OS file (reported: [AF2](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#AF2)); a ColdFire disassembler, likely MCF5445x, big-endian (reported: [H1](https://wiki.jamtronix.com/octatrack/hardware/index.md#H1)); [octemu](https://github.com/markandrus/octemu) and [octa-panel](https://github.com/timhastie/octa-panel) emulate the unit for testing mods (reported: [AF7](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#AF7), [AF8](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#AF8)); [octalab](https://github.com/nordseele/octalab) maps memory caves on the MKI (reported: [AF4](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#AF4)) |
| I12 | Hazards | the OS may rewrite the boot loader after an upgrade: don't switch off (reported, documented: [K2](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#K2)); wait until it has started; EMPTY RESET clears the battery-backed RAM (documented: [K1](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#K1)); an MKI may refuse an MKII image (reported: [B5](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#B5)) |
| I13 | How a custom build gets in | a patched stock OS 1.40C file, installed like Elektron's, as about 35 mods do (reported: [F1](#F1), [AF1](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#AF1)); the file is not signed (reported: [B2](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#B2)); undone with MIDI UPGRADE and a stock OS, since the mods never touch the boot loader (reported: [K3](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md#K3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the manual (OS 1.40A): channels, note maps, the CC map, program change, sync, the MIDI sequencer | [midi-documented.md](https://wiki.jamtronix.com/octatrack/midi-documented/index.md) |
| S2 | Undocumented MIDI | not studied by us; Elektron publishes no SysEx specification | [midi-undocumented.md](https://wiki.jamtronix.com/octatrack/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and a memory map as reported by others (from an MKII) | [hardware.md](https://wiki.jamtronix.com/octatrack/hardware/index.md) |
| S4 | Boot and firmware update | the startup menu (with a documented test mode), the OS file format as others decoded it, the mod scene | [boot-and-firmware.md](https://wiki.jamtronix.com/octatrack/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the card's sets, projects and audio pool; file formats decoded by others | [file-formats.md](https://wiki.jamtronix.com/octatrack/file-formats/index.md) |
| S6 | Menu map | the main menus and the startup menu at page level, from the manual; no remote navigation | [menu-map.md](https://wiki.jamtronix.com/octatrack/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **One of the most modded instruments there is**: about 35 firmware mods and tools on [altstrument](https://altstrument.org/devices/elektron-octatrack), nearly all patching a stock OS 1.40C the owner supplies, never the boot loader | reported |
| F2 | **The OS file is not signed**: an `ELUP` header and seed, XOR-feedback obfuscation over an aPLib-compressed `ELEK` image, and an additive checksum; [mxldyn/octamax](https://github.com/mxldyn/octamax) rebuilds Elektron's own file byte for byte | reported |
| F3 | CPU a **Freescale ColdFire** (likely MCF5445x), audio DSP a **Motorola DSP56xxx** whose program the boot loader uploads | reported ([mxldyn/octamax](https://github.com/mxldyn/octamax), MKII) |
| F4 | **FUNC held at power-on opens a startup menu with a TEST MODE**, an empty reset, and OS receive and **send** over MIDI | documented |
| F5 | Elektron documents CCs, note maps and program change in full, but **no SysEx** beyond the OS transfer | documented |
| F6 | Whether MKI and MKII take the same OS image is unsettled: [nordseele/octalab](https://github.com/nordseele/octalab) says yes; [mxldyn/octamax](https://github.com/mxldyn/octamax) lists an updater error for MKI | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/octatrack/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
