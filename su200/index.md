# Yamaha SU200 (Sampling Unit)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | SU200 (1999–2000): a 24-pad loop and phrase sampler with a ribbon controller, SmartMedia storage and MIDI IN only |
| I3 | Firmware studied | **none read.** The firmware is inside the CPU's own flash, and no image or update is published anywhere we could find; this folder has no addresses |
| I4 | Units examined | one unit opened on 20 Dec 2026: both main boards photographed and the markings of the main chips read, including under the two Yamaha labels. Nothing sent to it over MIDI |
| I5 | Findings as of | 20 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1999-2000 (reported) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | The CPU's on-chip flash, an H8S/2357 F-ZTAT (measured 20 Dec 2026: the chips, inferred: that the code is there); no other program memory on the board ([W1](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#W1), [H2](https://wiki.jamtronix.com/su200/hardware/index.md#H2)) |
| I10 | Update path | none for owners: SysEx is ignored and no card update file is listed (documented: [U1](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#U2)); no update was ever found ([W2](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#W2)) |
| I11 | Tools to start with | the H8 module of [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare) for the H8S/2357 (measured 20 Dec 2026: markings); no image is published, so a read needs Hitachi's writer mode with the chip off the board ([U5](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#U5), inferred); no emulator is known |
| I12 | Hazards | The CPU's serial boot mode erases the whole flash before taking a program (inferred: [U4](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#U4)); BANK A + B + C at power-on initialises the internal memory ([B3](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#B3), documented); a power cut during a write damages the samples ([B2](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#B2)) |
| I13 | How a custom build gets in | the CPU's serial boot mode, which erases the stock firmware first (inferred: [U4](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md#U4)); with no image of it anywhere, it could not be put back (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the owner's manual's chart and MIDI pages, restated | [midi-documented.md](https://wiki.jamtronix.com/su200/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read. The receive-only hardware and the missing update path are explained there | [midi-undocumented.md](https://wiki.jamtronix.com/su200/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the boards and every large chip identified from a unit; no memory map | [hardware.md](https://wiki.jamtronix.com/su200/hardware/index.md) |
| S4 | Boot and firmware update | where the firmware lives and why it can't be updated or read from outside; power-on memory initialise | [boot-and-firmware.md](https://wiki.jamtronix.com/su200/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media described; no format decoded | [file-formats.md](https://wiki.jamtronix.com/su200/file-formats/index.md) |
| S6 | Menu map | complete at the level of pages, from the owner's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/su200/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The CPU is a **Hitachi HD64F2357F20** (H8S/2357 F-ZTAT: H8S/2600 core with on-chip flash, 20 MHz), under a Yamaha label reading `XY095E` | measured 20 Dec 2026 (marking read on a unit) |
| F2 | The firmware is **inside that CPU's flash**: there is no separate program ROM on the board | inferred (the board's other memories are a 1 MB data flash and a DRAM; see [hardware.md](https://wiki.jamtronix.com/su200/hardware/index.md)) |
| F3 | The other memories are an **Intel 28F800B5 (1 MB flash)**, under a Yamaha label reading `XY321C0`, and an **OKI MSM5118160D (2 MB DRAM)** | measured 20 Dec 2026 (markings) |
| F4 | The 1 MB flash most likely keeps the samples over power-off: the user wave memory is 896 KB, and 896 KB + 128 KB = 1 MB | inferred |
| F5 | **No firmware update over MIDI, or any other owner route.** The unit has no MIDI OUT and accepts no SysEx; the CPU's flash can only be rewritten by code already in the firmware or by the chip's serial boot mode, which wipes the flash first and needs a two-way serial link | documented (chart); inferred (the rest) |
| F6 | No firmware image, update or service note on updating has been published that we could find | inferred (searched 20 Dec 2026) |

## Sources

[sources.md](https://wiki.jamtronix.com/su200/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
