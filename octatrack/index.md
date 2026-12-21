# Elektron Octatrack (DPS-1, MKI and MKII)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Elektron |
| I2 | Model(s) covered | the Octatrack DPS-1 (MKI, 2010) and the Octatrack MKII; both run OS 1.40. Where a source names one model, the rows say so |
| I3 | Firmware studied | **none read by us.** The deep work is other people's: [mxldyn/octamax](https://github.com/mxldyn/octamax) (where the modding started; MKII-focused), [nordseele/octalab](https://github.com/nordseele/octalab) (notes made on an MKI), [sambanks/octabam](https://github.com/sambanks/octabam) and [repeat98/modwerk](https://github.com/repeat98/modwerk). This folder restates Elektron's manual and points at that work |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 20 Dec 2026 |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the manual (OS 1.40A): channels, note maps, the CC map, program change, sync, the MIDI sequencer | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | not studied by us; Elektron publishes no SysEx specification | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | chips and a memory map as reported by others (from an MKII) | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | the startup menu (with a documented test mode), the OS file format as others decoded it, the mod scene | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | the card's sets, projects and audio pool; file formats decoded by others | [file-formats.md](file-formats.md) |
| S6 | Menu map | the main menus and the startup menu at page level, from the manual; no remote navigation | [menu-map.md](menu-map.md) |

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

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).
