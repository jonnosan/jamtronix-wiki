# Fostex MR-8mkII / MR-8HD

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Fostex |
| I2 | Model(s) covered | MR-8mkII (CompactFlash) and MR-8HD (hard disk); the v1.05 image carries both product names |
| I3 | Firmware studied | v1.05 (`MR8MV105.MOT`, build `07/11/01 V1.05`, 1 Nov 2007). Addresses are for the image as loaded/run at `0x60000000` |
| I4 | Units examined | none — a firmware-only read of the public update image |
| I5 | Findings as of | 22 Dec 2026 (firmware read; the MIDI surface is traced, the service-mode entry is not — see below) |
| I6 | Study level | firmware read |
| I7 | Released | not found |
| I8 | Latest official firmware | MR-8mkII 1.05, MR-8HD 1.31 (documented: [Fostex, archived](http://web.archive.org/web/20240728010758/https://fostexinternational.com/docs/tech_support/multitracker_software_updates.shtml)) |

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
