# Fostex MR-8mkII / MR-8HD: boot and firmware

## Firmware images

| ID | Fact | Tag |
|---|---|---|
| G1 | v1.05 ships as one Motorola S-record file, `MR8MV105.MOT` (build `07/11/01 V1.05`, 1 Nov 2007), loading at `0x60000000`. **One image serves both the MR-8mkII and the MR-8HD** (both product names are in it; update glob `MR8M*.MOT`, card label `MR8MK2_CARD`). Fostex lists the MR-8HD's latest version separately, as 1.31; that file was not read, and installing v1.05 on an HD was not tried. Sizes and hashes in [sources.md](https://wiki.jamtronix.com/mr-8mk2/sources/index.md) | code |

## Lineage

The MR-8mkII/HD firmware is **the original MR-8's firmware ported to ARM and extended, not a rewrite.** The original
MR-8 (red) runs on a Hitachi SuperH; this runs on ARM — so the binary is necessarily recompiled — but the *source*
is clearly shared:

- **470 distinct strings (≥ 6 chars) are byte-identical** between the two images, including UI text with identical
  padding and spacing (`  -- Version Up --`, `    Can't Undo!    `, ` Midi Sync Out =     `, `BOUNCE 1-4~`,
  `Bar Offset`). Independent codebases do not produce byte-identical padded literals.
- The **MMC SysEx builder is the same construction byte-for-byte** (see [undocumented MIDI](https://wiki.jamtronix.com/mr-8mk2/midi-undocumented/index.md)).
- The feature set, menu structure and product behaviour match.

What is **added** on top: the ARM platform itself; the ATA hard disk (HD); USB Host mode; the expanded service/test suite below; and the `DEBUGMODE` enable.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Boots execute-in-place from flash at `0x60000000`. The first instructions write `0xaa55` to `0x80940000` (a watchdog/unlock kick, inferred), then set up the ARM CP15 MMU and caches from a page table at physical `0x60004000` (a flat identity map; see [hardware.md](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md)) and run the application | code |
| B2 | **`DEBUGMODE` — a config-file debug enable.** A boot routine reads a `DEBUGMODE` key through the image's config/CSV token reader and sets a debug flag when its value is ≥ 1. So a setting on the card switches on a debug mode. What the flag gates is not yet traced | code |
| B3 | **Service / test suite.** The image carries `Fader Test`, `LED Test`, `Display Test`, `Key sw test`, `Bus Check`, a `Service Mode` / `Service(1/1)` UI, and a CSV card-access test (`a:\acc_test.csv`). This is far richer than the original MR-8, which had only a red/green-LED + key-matrix test. The power-on entry is not yet found (its strings sit in disassembled code with no resolved caller — likely a key-combo check or RAM dispatch) | code |

## Firmware update

| ID | Fact | Tag |
|---|---|---|
| U1 | Updates install from the card: the unit looks for a file matching `MR8M*.MOT` and writes flash. Recovery behaviour not determined | code |

## Related models

The original **MR-8** (red) is a different platform — Hitachi SuperH — and is documented separately
([mr-8/](https://wiki.jamtronix.com/mr-8/index.md)). This page's firmware is that one's code ported to ARM (see Lineage above).

## Ghidra quick start

For your own session on your own copy of v1.05 ([F1, F2](https://wiki.jamtronix.com/mr-8mk2/sources/index.md)); we publish no image. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mr-8mk2/ghidra-labels.csv), a
first-pass file naming the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | decode the S-records of `MR8MV105.MOT` ([F1](https://wiki.jamtronix.com/mr-8mk2/sources/index.md)) into the program they load at `0x60000000`: 745,628 bytes, SHA-256 `2ccce0499147f31e07c9ccfb6ff612933949fff00fcbebbd8392195009c1c399` ([F2](https://wiki.jamtronix.com/mr-8mk2/sources/index.md)). One image serves the MR-8mkII and MR-8HD | code |
| J2 | Language | `ARM:LE:32:v5t`, Ghidra's own; the application is mostly Thumb | code |
| J3 | Memory blocks | flash `0x60000000` up, the image, run in place; RAM `0x00000000`, 32 MB; peripherals from `0x80000000` ([memory map](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md#memory-map)). The MMU maps every address to itself, so no remapping is needed | code |
| J4 | Entry points | reset at `0x60000000`: it writes `0xAA55` to `0x80940000` and sets up the MMU and caches ([B1](#B1)); the page table is at `0x60004000` | code |
| J5 | Where to start | the card config reader `0x60062F22` and the `DEBUGMODE` check `0x6004D1BE` ([B2](#B2)); the main screen routine `0x6002FF96` | code |
| J6 | Traps | the service and test texts near `0x6002B500` have no reference found, and that address is approximate: it is not a function. This is a different platform from the red [MR-8](https://wiki.jamtronix.com/mr-8/index.md) (SuperH), though the two share text tables | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The service-mode power-on entry, and what `DEBUGMODE` enables |
| Q2 | The exact ARM SoC and the flash/DRAM/disk chips (board photos) |
| Q3 | Update recovery |
