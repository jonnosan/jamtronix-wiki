# Behringer DSP2024P "Virtualizer Pro"

A 1U dual-engine multi-effects processor, the predecessor of the Virtualizer 3D FX2000 and a close sibling
of the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md), which is dual-engine too. This folder is a **firmware read of the DSP2024P's own program
EPROM** (version 1.01), done off line. Where a fact is read from that image it is tagged `code`; the chip
identities come from the board photos in the dump (`reported`); the **documented** MIDI and the **panel
navigation** are taken from the FX2000 sibling's user manual and tagged `documented` or `inferred`, because the
DSP2024P's own manual was not in hand. Nothing here was tried on a unit.

## The device

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (documented) |
| I2 | Model(s) covered | the DSP2024P Virtualizer Pro, a 1U dual-engine multi-effects processor (reverb, delay, modulation, pitch, dynamics, filters, lo-fi, combinations) (reported) |
| I3 | Firmware studied | the program EPROM **version 1.01** (128 KB, two 8051 banks), read off line. Addresses in this folder are for that build (code) |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 30 December 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2002 (inferred from the December 2002 review; reported: [Sound On Sound reviewed the Virtualizer Pro in December 2002](https://www.soundonsound.com/reviews/behringer-virtualizer-pro); that this is the DSP2024P is inferred from the review's four-character display and two independent channels) |
| I8 | Latest official firmware | none issued (inferred) |
| I9 | Program storage | A socketed 128 KB EPROM (HT27C010) with data lines D3 and D4 crossed (code, reported: the part); two 64 KB 8051 banks, code in bank 0 and data in bank 1 ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#H3), [the data-line scramble](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#the-data-line-scramble)); presets and settings in a 1 KB I²C EEPROM ([H6](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#H6)) |
| I10 | Update path | None: no flash, no loader and no update file (code, inferred); Behringer issued no firmware for it, and the SysEx carries presets and settings only ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | An 8051 disassembler, after swapping D3 and D4 back, one 64 KB bank at a time (code); our [quick start](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsp2024p/ghidra-labels.csv); no emulator known; the 28 TMS57002 programs in bank 1 are listed in [hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#dsp-programs) (code) |
| I12 | Hazards | PRESET + STORE at power-on rewrites all 100 user presets and the settings at once (code, inferred: the key names); a whole-unit SysEx dump with dump receive on overwrites them too ([menu-map.md](https://wiki.jamtronix.com/dsp2024p/menu-map/index.md#TC1), documented), and is written without a checksum check, then the unit restarts (code); a failed DSP memory test stops the unit at `ERR9` ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#boot-sequence), code) |
| I13 | How a custom build gets in | A replacement EPROM, re-scrambled (D3 and D4 swapped) before burning (code, inferred); no checksum gates the image; a larger EPROM can carry the stock and a modified image on a switch, so it can be undone ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#U3)) |
| I14 | Presets | 100 factory + 100 user, 71 algorithms (code: the labels in the image; reported: the same count as the FX2000) |
| I15 | Processor | an 8051-family MCU (8032-class) + a TI TMS57002 audio DSP (code: the MCU; reported: the DSP, from the dump's photo) |

## Status

| ID | Area | State |
|---|---|---|
| S1 | Firmware image | **read** — version 1.01, 128 KB, descrambled and disassembled: the 8051 code in bank 0, the 28 DSP programs and the preset tables in bank 1; compared with the DSP1000P's in [the comparison with the DSP1000P](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md) |
| S2 | Documented MIDI | from the FX2000 sibling manual (the DSP2024P's own was not in hand); the controllers, program change and SysEx frame confirmed in the DSP2024P image |
| S3 | Undocumented MIDI | the same undocumented SysEx set as the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md), confirmed present in this image: `40` identify, `44`/`45` read, `4F` whole-unit dump |
| S4 | Panel / display | the 4-character alphanumeric display and its SETUP page labels, their order and the power-on keys are read from the ROM; the rest of the navigation is from the sibling manual |
| S5 | Hardware | MCU from the code, the DSP/RAM/EPROM from the dump's board photos |
| S6 | Tried on a unit | no — all off line |

## Main findings

1. **Same platform and the same data-line scramble as the DSP1000P.** The EPROM's data lines D3 and D4 are
   crossed on the board; swap them back and the image is plain 8051 code. The two units share their SysEx design
   almost exactly ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)) — `code`.
2. **An undocumented SysEx command set the maker's chart does not list**, identical in shape to the DSP1000P's:
   frame `F0 00 20 32 dd 10 cc F7` (model `10`), with `40` identify, `44`/`45` read, and `4F` = dump the whole
   unit ([midi-undocumented.md](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md)) — `code`.
3. **Two power-on key combinations**: PRESET + STORE is a factory reset, STORE + COMPARE shows the version, `V 1.0`
   ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md#power-on-key-combinations)) — `code`; the key names `inferred`.
4. **The second EPROM bank holds data only**: 28 DSP programs (25 of them effects), their coefficients, and two sets of
   100 presets ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#dsp-programs)) — `code`.
5. **No firmware-update path over MIDI.** The SysEx carries preset/settings data only; the program is in a
   socketed EPROM — `code`.
6. **71 effects, two of whose DSP programs are reworked from the DSP1000P's**, on a bottom layer of 8051 code taken over
   from it: [the comparison with the DSP1000P](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md) — `code`.
7. **The FX2000 is the successor, not a copy.** An opened FX2000 has an STM32F10x controller and a DSP56300-family
   DSP ([its page](https://wiki.jamtronix.com/fx2000/index.md)), a different design from this 8051 and TMS57002 unit; only the FX2000's manual is borrowed
   here, for the documented MIDI and panel navigation — `measured` (the FX2000's chips); `inferred` (what the manual
   says carries over).

## Files

- [midi-documented.md](https://wiki.jamtronix.com/dsp2024p/midi-documented/index.md) — the documented MIDI, from the FX2000 sibling manual
- [midi-undocumented.md](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md) — the undocumented SysEx set
- [hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md) — processor, DSP, memory, the data-line scramble
- [boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md) — the image, the boot sequence, custom firmware
- [file-formats.md](https://wiki.jamtronix.com/dsp2024p/file-formats/index.md) — what it stores and the dump format
- [menu-map.md](https://wiki.jamtronix.com/dsp2024p/menu-map/index.md) — the panel states and moves
- [sources.md](https://wiki.jamtronix.com/dsp2024p/sources/index.md) — documents, the firmware build read, and tools

## Sources

[sources.md](https://wiki.jamtronix.com/dsp2024p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
