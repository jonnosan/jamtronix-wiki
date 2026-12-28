# Fostex MR-8

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Fostex |
| I2 | Model(s) covered | MR-8, the original red 8-track multitracker (not the MR-8mkII or the hard-disk MR-8HD) |
| I3 | Firmware studied | v1.21 (`mr08_mv1.21`, build `05/07/20 V1.21`, 20 Jul 2005). Addresses in this folder are for v1.21 as it runs, relocated to SDRAM at `0x8C400000` |
| I4 | Units examined | one. Its printed top-panel legends were read from a photo (measured 22 Dec 2026); it was powered up and its CompactFlash card read over USB (measured 24 Dec 2026). Nothing was sent to it over MIDI |
| I5 | Findings as of | 24 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2003 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Fostex)) |
| I8 | Latest official firmware | 1.21 (documented: [Fostex, archived](http://web.archive.org/web/20240728010758/https://fostexinternational.com/docs/tech_support/multitracker_software_updates.shtml)) |
| I9 | Program storage | Flash at `0x80000000`, copied to SDRAM and run from `0x8C400000` (code); the flash part is not identified ([C2](https://wiki.jamtronix.com/mr-8/hardware/index.md#C2)); a boot stub sits at the start of the flash ([B1](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#B1)) |
| I10 | Update path | An update file on the CompactFlash card, confirmed with RECORD + YES (code); the file matches `mr08_mv?.*`, and the unit erases and writes the flash ([U1](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#U1)); the file is Motorola S-records ([G1](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#G1)) |
| I11 | Tools to start with | Ghidra's SuperH setting, 32-bit little-endian (code, [H1](https://wiki.jamtronix.com/mr-8/hardware/index.md#H1)); the update's S-records decode with any S-record tool ([G1](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#G1)); the exact SuperH part is not known ([H2](https://wiki.jamtronix.com/mr-8/hardware/index.md#H2)); no emulator known |
| I12 | Hazards | A failed card update may not be recoverable (code, inferred); whether the boot stub is protected during an update was not established ([U2](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#U2)); there is no MIDI IN, so no message can reach it ([README](#main-findings), code) |
| I13 | How a custom build gets in | A built image on the CompactFlash card, through the stock updater (inferred); whether the image is checksummed or signed was not examined ([custom firmware](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#custom-firmware-feasibility-only)); Fostex's v1.21 file would undo it if the boot stub survives ([U2](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#U2), inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the maker publishes no MIDI implementation chart, only a one-line sync claim | [midi-documented.md](https://wiki.jamtronix.com/mr-8/midi-documented/index.md) |
| S2 | Undocumented MIDI | complete for transmit (the MR-8 is MIDI-out only); nothing is received | [midi-undocumented.md](https://wiki.jamtronix.com/mr-8/midi-undocumented/index.md) |
| S3 | Hardware and memory map | partial: code-derived; exact chips need the board | [hardware.md](https://wiki.jamtronix.com/mr-8/hardware/index.md) |
| S4 | Boot and firmware update | complete: boot stub, kernel, card update path | [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | partial: CompactFlash/FAT16, the card's song folders, WAV takes and text edit list | [file-formats.md](https://wiki.jamtronix.com/mr-8/file-formats/index.md) |
| S6 | Menu map | pages only; a script cannot navigate it | [menu-map.md](https://wiki.jamtronix.com/mr-8/menu-map/index.md) |

## Main findings

- **MIDI is out only.** There is one 5-pin DIN MIDI OUT and no MIDI IN; no inbound USB command surface was found either. Nothing can drive the MR-8 remotely (code).
- **It transmits more than the maker states.** The firmware sends transport (Start, Continue, Stop), Song Position Pointer, MTC quarter-frame, 24-PPQN MIDI clock, and **two Universal Real-Time SysEx messages** — MIDI Machine Control and an MTC Full Message. There is no proprietary Fostex SysEx (code).
- **The `Midi Sync Out` setting picks the mode.** `On` makes it a 24-PPQN **MIDI-clock master** (clock + transport + song position); `MTC` makes it an **MTC master** (quarter-frame + Full Message). The maker's "MTC / MIDI clock sync out" line is accurate (code).
- **A factory test mode is in the image but unreachable.** `KEY PCB TEST` (LED test, key-matrix scan, `OK`/`NG`), a `Test Mode 1` screen and a `Service` item are all present, but the test loop is orphaned in v1.21 — nothing in the image creates or branches to it (code; inferred). See [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md).
- **The image relocates itself.** Stored in flash at `0x80000000`, it is copied to SDRAM and runs at `0x8C400000` under a small multitasking kernel; every internal pointer is a `0x8C4xxxxx` address (code).
- **Owner-updatable from the card.** v1.21 installs from a CompactFlash card (`mr08_mv*`, confirmed with RECORD + YES), writing flash (code).
- **The MR-8mkII and MR-8HD are a different platform** — their shared v1.05 update is an **ARM** image, not SuperH, with the same feature surface (code). See [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#related-models).
- **Custom-firmware feasibility:** with MIDI clock already in the stock firmware, the remaining ideas a custom build could add are re-enabling the unreachable factory test mode (software only) and, with a MIDI-input hardware change, a remote panel or sync-slave (inferred). See [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#custom-firmware-feasibility-only).

## Sources

[sources.md](https://wiki.jamtronix.com/mr-8/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
