# Korg DSM-1: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Where the program lives | three EPROMs, IC45, IC44 and IC9 ([H4](https://wiki.jamtronix.com/dsm-1/hardware/index.md#H4) to [H6](https://wiki.jamtronix.com/dsm-1/hardware/index.md#H6)); the unit starts and offers Get System before any disk is read, so the program is not loaded from disk | code (the images); documented (start-up) |
| V2 | Version | Version 13: IC45 names itself in its TEST banner, `'87. 8.21 ver.13 : TEST` (`0xDBF3`). The images' file names carry the dates 13 May (IC45), 13 Jun (IC44) and 13 Aug 1987 (IC9). No Korg document names a version, and the owner's manual has no version page; resale listings also name upgrade EPROMs labelled version 13 | code (the banner); reported (the file-name dates; the resale listings, unchecked) |
| V5 | Image layout | IC45, 64 KB: the two 32 KB halves differ; the low half is the resident code, the upper half the TEST overlay. IC44, 64 KB: 32 KB of content, written twice. IC9, 32 KB: content only at `0x4000`–`0x78FF`, the rest erased (`0xFF`), holding two display character tables and serial and interrupt code | code; inferred (IC9's role) |
| V4 | Speed | Korg called the system faster than the DSS-1's: a DSM-1 system loads in under half the DSS-1 time, a full 1 M-word disk in under a minute | reported ([Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |
| V3 | Relative | the DSS-1 runs from ROM too; MAME lists DSS-1 program versions 31, 34 and 36 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp), [Wikipedia](https://en.wikipedia.org/wiki/Korg_DSS-1)) |

No image is published or linked: Korg never issued one for download. The build read is listed with its sizes and hashes in [sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read).

## Interesting strings

From Version 13 ([R1, R2](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)); curated, not every string. Addresses are file offsets in
the named chip's image (base 0), as elsewhere in this folder. Most texts end with a zero byte; a few lead with a
display control byte, left out here.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | IC45 0xDBF3 | version, date | '87. 8.21 ver.13 : TEST | the TEST overlay's banner: version 13, 21 August 1987 ([V2](#V2)) |
| W2 | IC44 0x10D3, 0x10EC, 0x13B5 | status | `**  DIGITAL SAMPLING  **`, `**` … `DSM-1     **`, `** SYNTHESIZER MODULE **` | banner lines; the DSM-1 line has four user-defined characters before the name, a logo (inferred); likely the power-on banner ([B1](#B1), inferred) |
| W3 | IC44 0x181 to 0x3A3 | menu | SINGLE, SPLIT-2, LAYER-2, SPLIT-4, LAYER-4, SP-LAYER, MULTI, TESTMODE | the mode table's names, one per `0x4E`-byte record; TESTMODE is the factory test menu ([K1](#K1)) |
| W4 | IC44 0x3C54, 0x6640 | menu | F2 Save SYSTEM, F3 Get DSS-1 SYSTEM:A, DSS-1 Format Disk | System mode's functions, with the DSS-1 disk reader ([menu-map T2](https://wiki.jamtronix.com/dsm-1/menu-map/index.md#T2)) |
| W5 | IC44 0x636C | errors | Disk Type Error, Protect Tab Set, Protected Disk, Too Many Files, Duplicate Name, Disk Data Error, Disk Not Ready | the disk error messages |
| W6 | IC45 0xCE81 | status | Ready to Sample, Sample Start[Force/Trig], Now Sampling..., Sampling Aborted | the sampling screens: a forced start or an audio trigger |
| W7 | IC45 0xD57F | test mode | Panel Sw & LED Test, Foot Switch Test, Data Entry Test, Input Level Test, Output Jack Test, MIDI Test, HSI Test, FDD 2HD Test(Single), WAVE RAM Test, TRIGGER LEVEL TEST | the TEST menu's screens ([T1](#T1) to [T10](#T10)) |
| W8 | IC45 0xD9AD | test mode | VCF CUTOFF ADJUST VR1, VCA LEVEL ADJUST VR2, OFFSET--ADJUST VR3, NOW ALL VOICES ON | the trim-pot adjustment screens ([T11](#T11)) |
| W9 | IC45 0xB8CC | test mode | Recover Memory | the TEST menu's last item ([T13](#T13)) |
| W10 | IC45 0xB121 | debug | View&Edit … DATA … ADDR=000000 DATA= | an address-and-data view and edit screen; what it reaches, and its entry, not found (inferred) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B4 | reset: `DI; JP 0x1000` in the resident area of IC45 | code |
| B5 | the MMU is set (IC45 `0x10F6`–`0x1105`): CBR = `0x00`, BBR = `0x00`, CBAR = `0x81`, ICR = `0x1F`; the latches at `0x8400`–`0x8403` and `0x8800`–`0x8803` are written | code |
| B6 | work RAM `0xA000`–`0xFFB3` is cleared and the stack set at `0xFFE0`; the panel is read at `0x8800` | code |
| B7 | the main program in IC44 is entered by bank `0x10`, at logical `0x1003` (a jump table); its main loop is at IC44 `0x142B` | code |
| B1 | power on: the display shows the KORG DSM-1 banner | documented |
| B2 | after a few seconds: System mode, function 1 (Get System), asking for a Performance disk and ENTER | documented |
| B3 | ENTER loads the system (programs, combinations, multisounds, samples) into wave memory; nothing is kept over power-off | documented |

The order of B4 to B7 is the code's; how they line up with the banner of B1 was not traced.

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | a panel key held at power-on, read through the latch at `0x8800`–`0x8803`; which key or keys was not pinned from the code | the factory TEST menu ([T1](#T1)): mode 7, TESTMODE, of the main program's mode table | code |

## Test menu

The items are listed by their names in the image. The factory TEST menu is the 8th record (index 7, TESTMODE) of the mode table in IC44 at `0x3A3`: 8 records of `0x4E` bytes, SINGLE = 0 to MULTI = 6, TESTMODE = 7. Its code and the banner are in IC45's upper half; a table of 18 handler pointers (`0x54xx`–`0x5Axx`) is at IC45 `0xDB28`, and the order the items come in, `01` to `12` then `FF`, at `0xDB4A` (code).

| ID | Item | Notes | Tag |
|---|---|---|---|
| T1 | Panel Sw & LED | — | code |
| T2 | Foot Switch | — | code |
| T3 | Data Entry | — | code |
| T4 | Input Level | — | code |
| T5 | Output Jack | — | code |
| T6 | MIDI | asks for MIDI OUT to be connected to IN, then loops a byte through the serial port | code |
| T7 | HSI | asks for the HSI to be connected | code |
| T8 | FDD 2HD (Single) | — | code |
| T9 | WAVE RAM | — | code |
| T10 | TRIGGER LEVEL | — | code |
| T11 | VR1, VR2, VR3 adjust | — | code |
| T12 | NOISE LEVEL | — | code |
| T13 | Recover Memory | what it does was not traced | code |

Which items write to wave memory or the disk was not determined. Wave memory is lost at power-off anyway ([B3](#B3)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no owner update route found; a change of program would mean changing chips | inferred |
| U2 | a third-party upgrade (new board, faster CPU, more memory, SCSI) was offered for a short time | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| U4 | for the DSS-1, MAME documents a Korg / Sound Logic "Memory/SCSI Retrofit": a µPD70208 (V40) board with an NCR 53C80 SCSI controller and its own 64 KB ROM, the original 2764 replaced by RAM; whether it, or the upgrade credited to Tom Virostek, was offered for the DSM-1 is not known | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp), [polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| U3 | Korg announced a SCSI hard-disk upgrade that would not add memory | reported ([Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |

## Ghidra quick start

For your own session on your own copies of Version 13 ([R1, R2](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)). There are two
programs, one per EPROM, each with its labels file: [ghidra-labels-ic45.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsm-1/ghidra-labels-ic45.csv) (9 entries:
the resident code, the SysEx checks and the overlay's parser) and [ghidra-labels-ic44.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsm-1/ghidra-labels-ic44.csv)
(6 entries: the main program's entry), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py)
([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Both also name the CPU's latches, work RAM and on-chip I/O; IC9 has no labels file.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Images | IC45 ([R1](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)) and IC44 ([R2](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)), 65,536 bytes each, raw EPROM reads, no container; IC9 ([R3](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)) holds display tables and serial and interrupt code at `0x4000`–`0x78FF` | code |
| J2 | Language | Ghidra's built-in `z180:LE:16:default` (HD64180 / Z180), raw binary loader; the base `z80` language rejects the extended opcodes (`IN0`, `OUT0`, `MLT`, `TST`) | code |
| J3 | Memory blocks | **IC45**: its low half, file `0x0000`–`0x7FFF`, at `0x0000` (with BBR = `0x00` the logical and file addresses agree); its upper half, the TEST overlay, as an overlay block named `TEST` at `0x8000` (file offsets: its run address was not traced). **IC44**: file `0x0000`–`0x7FFF` at `0x0000` (the upper half repeats it); under BBR = `0x10` its `0x1000`–`0x7FFF` is the logical bank window. **Both**: uninitialised blocks for the latches `0x8000`–`0x9FFF` and work RAM `0xA000`–`0xFFFF`, and in the `io` space `0x00`–`0x3F` for the on-chip registers ([CPU logical map](https://wiki.jamtronix.com/dsm-1/hardware/index.md#cpu-logical-map)) | code |
| J4 | Entry points | IC45: reset `0x0000` (`DI; JP 0x1000`), the MMU set-up at `0x10F6`–`0x1105`, the RST far-call thunks in the resident area (RST 18, 20, 28, 30 set BBR `0x20`, `0x00`, `0x10`, `0x40`). IC44: entered by bank `0x10` at `0x1003`, a jump table; its main loop `0x142B` | code |
| J5 | Where to start | IC45: the SysEx header checks `0x5E0A`, `0x5E27`, `0x6B29`; the transmit path `0x776B` and the reply at `0x12CC`; the parameter definitions `0x5EB4`; in the overlay, the channel-message parser `0xECC0`, the record table `0xED31`, the TEST banner `0xDBF3` and its handler table `0xDB28`. IC44: the mode table `0x3A3` (8 records of `0x4E` bytes) and `MIDI REMOTE EDIT` at `0x193A` | code |
| J6 | Traps | the program is banked: a far call goes through an RST thunk that sets BBR, so a call's target is in another image; CBAR is rewritten while running (IC45 `0x7D3D`, `0xFCD7`), so the window's size changes too; IC45's two halves differ while IC44's repeat, so load only one copy of IC44 | code |

## Open questions

| ID | Question |
|---|---|
| Q2 | Which keys held at power-on open the TEST menu: no DSM-1 service manual is public (searched 30 Dec 2026), so a unit watched for the `ver.13 : TEST` banner would settle it |
| Q3 | Whether Korg's SCSI upgrade was ever delivered |
| Q4 | Whether any build later than Version 13 shipped |
| Q5 | Which TEST items write to wave memory or a disk, and what Recover Memory does |
