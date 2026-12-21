# Behringer DSP2024P "Virtualizer Pro"

A 1U dual-engine multi-effects processor (1998), the predecessor of the Virtualizer 3D FX2000 and a close sibling
of the single-engine [DSP1000P](../dsp1000p/). This folder is a **firmware read of the DSP2024P's own program
EPROM** (version 1.01), done off line. Where a fact is read from that image it is tagged `code`; the chip
identities come from the board photos in the dump (`reported`); the **documented** MIDI and the **panel
navigation** are taken from the FX2000 sibling's user manual and tagged `documented` or `inferred`, because the
DSP2024P's own manual was not in hand. Nothing here was tried on a unit.

## The device

| ID | Item | Value | Tag |
|---|---|---|---|
| I1 | Maker / model | Behringer DSP2024P Virtualizer Pro | documented |
| I2 | Type | 1U dual-engine multi-effects (reverb, delay, modulation, pitch, dynamics, filters, lo-fi, combinations) | reported |
| I3 | Presets | 100 factory + 100 user, ~71 algorithms (the same count as the FX2000) | reported |
| I4 | Processor | an 8051-family MCU (8032-class) + a TI TMS57002 audio DSP | code (the MCU); reported (the DSP, from the dump's photo) |
| I5 | Program memory | a 128 KB EPROM (Holtek HT27C010), socketed, two 64 KB 8051 banks | code; reported |
| I6 | Findings as of | 18 December 2026 | |

## Status

| ID | Area | State |
|---|---|---|
| S1 | Firmware image | **read** — version 1.01, 128 KB, descrambled and disassembled (8051); 258 functions recovered in bank 0 |
| S2 | Documented MIDI | from the FX2000 sibling manual (the DSP2024P's own was not in hand); the family's SysEx frame confirmed in the DSP2024P image |
| S3 | Undocumented MIDI | the same undocumented SysEx set as the [DSP1000P](../dsp1000p/midi-undocumented.md), confirmed present in this image: `40` identify, `44`/`45` read, `4F` whole-unit dump |
| S4 | Panel / display | the 4-character alphanumeric display and its SETUP page labels are read from the ROM; the key-by-key navigation is from the sibling manual, not traced in this image |
| S5 | Hardware | MCU from the code, the DSP/RAM/EPROM from the dump's board photos |
| S6 | Tried on a unit | no — all off line |

## Main findings

1. **Same platform and the same data-line scramble as the DSP1000P.** The EPROM's data lines D3 and D4 are
   crossed on the board; swap them back and the image is plain 8051 code. The two units share their SysEx design
   almost exactly ([hardware.md](hardware.md)) — `code`.
2. **An undocumented SysEx command set the maker's chart does not list**, identical in shape to the DSP1000P's:
   frame `F0 00 20 32 dd 10 cc F7` (model `10`), with `40` identify, `44`/`45` read, and `4F` = dump the whole
   unit ([midi-undocumented.md](midi-undocumented.md)) — `code`.
3. **A readable 4-character alphanumeric display** driven from XDATA `0x3f0`, with the SETUP menu labels
   (`CHAN`, `OMNI`, `PRGM`, `CONT`, `STOR`, `DUMP`, `DREN`, `STER`/`MONO`, `EXTN`/`INTN`, `SER1`/`SER2`/`PARA`)
   present as plain text in the ROM — so the menu structure is code-read even though its navigation is not
   ([menu-map.md](menu-map.md)) — `code`.
4. **A DSP-ready gate at boot**: the MCU boots the TMS57002 and will not enter the main loop unless a ready flag
   is set, otherwise it stops ([boot-and-firmware.md](boot-and-firmware.md)) — `code`.
5. **No firmware-update path over MIDI.** The SysEx carries preset/settings data only; the program is in a
   socketed EPROM — `code`.
6. **The DSP2024P stands in for the FX2000, which could not be obtained.** No FX2000 image is published anywhere,
   and the FX2000 is not MIDI-loadable; the two are siblings but not proven identical — `inferred`.

## Files

- [midi-documented.md](midi-documented.md) — the documented MIDI, from the FX2000 sibling manual
- [midi-undocumented.md](midi-undocumented.md) — the undocumented SysEx set
- [hardware.md](hardware.md) — processor, DSP, memory, the data-line scramble
- [boot-and-firmware.md](boot-and-firmware.md) — the image, the boot sequence, custom firmware
- [file-formats.md](file-formats.md) — what it stores and the dump format
- [menu-map.md](menu-map.md) — the panel states and moves
- [sources.md](sources.md) — documents, the firmware build read, and tools

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).
