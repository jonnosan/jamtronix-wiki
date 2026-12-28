# Fostex MR-8mkII / MR-8HD

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Fostex |
| I2 | Model(s) covered | MR-8mkII (CompactFlash) and MR-8HD (hard disk); the v1.05 image carries both product names |
| I3 | Firmware studied | v1.05 (`MR8MV105.MOT`, build `07/11/01 V1.05`, 1 Nov 2007). Addresses are for the image as loaded/run at `0x60000000` |
| I4 | Units examined | none — a firmware-only read of the public update image |
| I5 | Findings as of | 28 Dec 2026 (firmware read; the MIDI surface is traced, the service-mode entry is not — see below) |
| I6 | Study level | firmware read |
| I7 | Released | 2006 (reported: [Music Thing, 4 June 2006](https://musicthing.blogspot.com/2006/06/8-track-portable-recording-with.html), on the new model at $249 with phantom power) |
| I8 | Latest official firmware | MR-8mkII 1.05, MR-8HD 1.31 (documented: [Fostex, archived](http://web.archive.org/web/20240728010758/https://fostexinternational.com/docs/tech_support/multitracker_software_updates.shtml)) |
| I9 | Program storage | Flash, executed in place at `0x60000000` (code: [H2](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md#H2)); the chip is not identified ([Q2](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#Q2)) |
| I10 | Update path | A `.MOT` file on the card, which the unit writes to flash (code: [U1](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#U1)); its name must match `MR8M*.MOT`; one v1.05 image carries both model names ([G1](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#G1)) |
| I11 | Tools to start with | Ghidra ARM, little-endian, base `0x60000000` (code: [H1](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md#H1)); the update is a Motorola S-record file ([G1](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#G1)); no emulator is known |
| I12 | Hazards | Recovery from a failed card update is not determined (code: [U1](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#U1)); Card Format erases every song on the card ([K1](https://wiki.jamtronix.com/mr-8mk2/menu-map/index.md#K1), code), and Disk Format the hard disk ([S8](https://wiki.jamtronix.com/mr-8mk2/menu-map/index.md#S8)) |
| I13 | How a custom build gets in | a modified `.MOT` file on the card, by the update route (inferred); whether a bad one can be undone is not known ([Q3](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#Q3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: no maker chart; a sync-master port, as on the original MR-8 | [midi-documented.md](https://wiki.jamtronix.com/mr-8mk2/midi-documented/index.md) |
| S2 | Undocumented MIDI | the full transmit set, traced: transport, SPP, MTC, MIDI clock, MTC Full, MMC builder | [midi-undocumented.md](https://wiki.jamtronix.com/mr-8mk2/midi-undocumented/index.md) |
| S3 | Hardware and memory map | ARM core, MMU map and I/O read from the image; exact chips need the board | [hardware.md](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md) |
| S4 | Boot and firmware update | boot, MMU, the `DEBUGMODE` config enable and the card update path | [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | CompactFlash / ATA disk; tagged project files (not decoded) | [file-formats.md](https://wiki.jamtronix.com/mr-8mk2/file-formats/index.md) |
| S6 | Menu map | pages only; a script cannot navigate it | [menu-map.md](https://wiki.jamtronix.com/mr-8mk2/menu-map/index.md) |

## Main findings

- **A different platform from the original MR-8** — **ARM** (an application-class core with an MMU), where the red MR-8 is Hitachi SuperH. One v1.05 image serves both the mkII and the MR-8HD (code).
- **But the same codebase.** It is the original MR-8's firmware **ported to ARM and extended**, not a rewrite: 470 distinct strings are byte-identical between the two images — including UI text with identical padding — and the MMC SysEx builder is the same construction byte-for-byte (code). See [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#lineage).
- **An undocumented `DEBUGMODE` enable** read from a config file on the card: a boot routine reads a `DEBUGMODE` key and sets a debug flag when its value is ≥ 1 (code).
- **A full service/test suite** — Fader Test, LED Test, Display Test, Key-sw test, Bus Check, a `Service Mode` / `Service(1/1)` UI and a CSV card-access test. This is new in the mkII; the original MR-8 had only a red/green-LED + key-matrix test (code). The power-on entry is not yet traced.
- **USB Host *and* Device modes**, and an **ATA hard disk** (the HD variant), neither present on the original MR-8 (code).
- **MIDI**: the same sync-master surface as the original MR-8, now fully traced — transport, Song Position Pointer, MTC quarter-frame, **24-PPQN MIDI clock**, an MTC Full Message, and a MIDI Machine Control builder (byte-identical to the original's, but with no live caller on this build). `Midi Sync Out = On` is a MIDI-clock master; `= MTC` an MTC master. Out only, no receive path found (code). See [midi-undocumented.md](https://wiki.jamtronix.com/mr-8mk2/midi-undocumented/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/mr-8mk2/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
