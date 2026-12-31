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

What is **added** on top: the ARM platform itself; the ATA hard disk (HD); USB Host mode; the expanded service/test suite below; and a built-in `DEBUGMODE` setting.

## Interesting strings

From v1.05, the program decoded from the S-records ([F2](https://wiki.jamtronix.com/mr-8mk2/sources/index.md#F2)); curated, not every string. Addresses are
the image's own as loaded and run at `0x60000000` (file offset + `0x60000000`). Menu item texts carry their menu path,
the parts separated by the byte `0x1C` (shown here as `>`).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x600A8C5C | date, version | 07/11/01 V1.05 | the build stamp, 1 Nov 2007 ([G1](#G1)) |
| W2 | 0x6005AC04, 0x600753C8 | version | FOSTEX, MR-8mk2, MR-8HD | the maker and both product names in the one image ([G1](#G1)) |
| W3 | 0x600AC089 | credit, version | T-Kernel Version 1.01.00 | the real-time kernel the firmware runs on, T-Kernel, and its version |
| W4 | 0x600ABED0 | parameters | TSysName T-Kernel, TMaxTskId 150, TMaxSemId 100 … TTimPeriod 1 … IrqStkSz 512, FiqStkSz 128 | the kernel's built-in configuration text: object limits, timer period and stack sizes |
| W5 | 0x600AC680 | debug | Register, Dump, DumpByte, DumpHalf, DumpWord, Help, /dev/vtty | commands of a debug monitor and its virtual terminal device (inferred; entry not found) |
| W6 | 0x60011838 | loader | Initial.., Beta Version! | the start-up splash and its beta-build banner, as on the [MR-8](https://wiki.jamtronix.com/mr-8/boot-and-firmware/index.md#B3) |
| W7 | 0x6002A7E8 | updater | MR8M*.MOT, Version up file, File loading..., Flash ROM Erasing..., Flash ROM Writing..., Verifying..., & Start reboot! | the card update ([U1](#U1)) |
| W8 | 0x6002B108 | errors | File load error!, Erase error!, Please retry, Wtite error! | the update's errors (`Wtite` is spelled so) |
| W9 | 0x600AA78A | test mode | M>Service(1/1)>Ver, Version Up, Card Info, Display Test, Bus Check; Service Mode (at `0x600AAC70`, among the `MENU(2/2)` texts) | the service menu's items ([B3](#B3), [menu-map S10](https://wiki.jamtronix.com/mr-8mk2/menu-map/index.md#S10)); how it is reached on a unit was not checked |
| W10 | 0x6002B5B4 | test mode | --- Fader Test ---, --- LED Test ---, All RED LED, All GREEN LED, Key sw test | the factory tests ([B3](#B3), [menu-map S11](https://wiki.jamtronix.com/mr-8mk2/menu-map/index.md#S11)) |
| W11 | 0x600304C0, 0x6003003C | test mode | Test Mode 1, a:\acc_test.csv | the test screen's title, as on the MR-8, and the card-access test's output file ([B3](#B3)) |
| W12 | 0x600AACF8 | status | Rev.A, Rev.B, Rev.C, Rev.D0, Rev.D1, Rev.E0, Rev.E1, Rev.E2, Rev.XX | revision names, very likely of the board or a chip (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | Boots execute-in-place from flash at `0x60000000`. The first instructions write `0xaa55` to `0x80940000` (a watchdog/unlock kick, inferred), then set up the ARM CP15 MMU and caches from a page table at physical `0x60004000` (a flat identity map; see [hardware.md](https://wiki.jamtronix.com/mr-8mk2/hardware/index.md)) and run the application | code |
| B2 | **`DEBUGMODE` — a built-in setting.** T-Kernel's system configuration, built into the image, holds `DEBUGMODE 1` (`0x600ABEC4`), read through T-Kernel's configuration reader (`0x60062F22`). The routine that would set a debug flag from it (`0x6004D1BE`, flag bit 0 at `0x10EED0`+`0x20`) has no caller, so it is not shown to be live. It is not read from the card, and has nothing to do with the card-file service tests ([B3](#B3)) | code |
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
| J5 | Where to start | T-Kernel's configuration reader `0x60062F22` and the uncalled `DEBUGMODE` routine `0x6004D1BE` ([B2](#B2)); the main screen routine `0x6002FF96` | code |
| J6 | Traps | the service and test texts near `0x6002B500` have no reference found, and that address is approximate: it is not a function. This is a different platform from the red [MR-8](https://wiki.jamtronix.com/mr-8/index.md) (SuperH), though the two share text tables | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The service-mode power-on entry, and what `DEBUGMODE` enables |
| Q2 | The exact ARM SoC and the flash/DRAM/disk chips (board photos) |
| Q3 | Update recovery |
