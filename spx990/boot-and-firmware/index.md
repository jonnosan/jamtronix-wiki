# Yamaha SPX990: boot and firmware

## Firmware images

| ID | Build | Where it lives | Image | Tag |
|---|---|---|---|---|
| V1 | XM249, 1 Mbit EPROM at IC3 | the program, paged by the gate array | the service manual's parts list gives XM249A00 and its board drawing XM249B00 | documented |
| V2 | an earlier revision, letter not readable | IC3 | `Yam_spx990_xm249_B.BIN`, 131,072 bytes, in `Yamaha SPX990.zip` (31,172 bytes, SHA-1 `3e146b0fec11ae3aed297fa3b278cdfc0ef7a9ed`) in the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection), filed as revision B. **A partial dump**: `0x10000`–`0x1FFFF` is all `FF`, so the kernel, the vectors, the SysEx receiver, the DSP loader and every name and version string are missing; the low 64 KB, the data and effect bank, differs from F's in about 12 % of its bytes | reported (the file); code (its content) |
| V3 | revision F, 1.4 of 25 Feb 1994 | IC3, an HN27C301AG (DIP-32) labelled XM249 [F] SPX99 | `yamaha_spx990_mx249f.bin`, 131,072 bytes, in `yamaha_spx990.zip` (385,255 bytes, SHA-1 `15bc02e2c6a16e3e9df2c5113a1f1769f2e80006`), with a chip photo and a note, in the same collection; **complete**, and the image these pages read ([B2](https://wiki.jamtronix.com/spx990/sources/index.md#firmware-builds-read)) | reported (the file); code (complete) |

## Interesting strings

From revision F, 1.4 ([B2](https://wiki.jamtronix.com/spx990/sources/index.md#B2)); curated, not every string. Addresses are file offsets in the 128 KB
image; the kernel (`0x18000`–`0x1FFFF`) runs at `$8000`–`$FFFF` ([J3](#J3)), so a kernel row also gives its CPU
address, and the rest is seen through the `$6000` window one page at a time. Labels sit in fixed-width fields: LCD
lines are 24 characters, effect names 7, controller names 6, program names 16.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x1B989 (`$B989`) | version, date, credit | YAMAHA Version 1.4 SPX990 94.02.25 Copyright 1993,1994 YAMAHA | the start-up screen: version 1.4 of 25 February 1994 ([V3](#V3)) |
| W2 | 0x1B9E9 (`$B9E9`) | status, errors | USER MEMORY INITIALIZED, MEMORY NO., MEMORY DATA ERROR | after a RAM initialise, and the lost-memory messages ([K2](#K2), [B3](#B3)) |
| W3 | 0x1C582 (`$C582`) | errors | ** NO DATA **, ** DATA ERROR **, Read Only Memory !, User Protected !, No Memory Card !, Card Protected !, Wrong ID Card ! | memory and card messages |
| W4 | 0x2036 | menu | Page1 Effect Parameter PreFx MainFx PostFx, Page2 … Naming Assign, Page3 MIDI Function PGMtbl ExCTRL Bulk, Page4 Memory Card Format Save Load, Page5 System Input FootSw Protect | the five edit pages and their items |
| W5 | 0x41F4 | algorithms | Reverb, FiltRev, St.Rev, TmpEch, 4Ech, Room, ThinER, FatER … Freeze, AutoPan, TrigPan … Cho&Rev, Sym&Rev … TmpEch2 | the main-effect names |
| W6 | 0xC000 | voices | AMBIENCE, STEREO HALL, DRUM CHAMBER, PLATE HALL … ROGER ON THE 12 … FOREVERVERB, SILVERHEART | the preset programs' names, each at the head of its program record ([hardware K1](https://wiki.jamtronix.com/spx990/hardware/index.md#K1)) |
| W7 | 0x1D7FE (`$D7FE`) | parameters | MOD WH, BREATH, FOOT C, PORT T, DATA E, VOLUME, SUST S, PORT S, SUST P, SOFT P | the MIDI controller names (shortened) |
| W8 | 0x1D8CD (`$D8CD`) | menu | ** Bulk Out All, ** Bulk Out System, ** Bulk Out Memory, ** Bulk Out Bank, ** Bulk Out Scale | the bulk dump choices |
| W9 | 0xF3DE | test mode | TEST PAGE, TEST ACIA, TEST BATTERY | the service test's automatic checks: ROM paging, the ACIA, the battery ([K1](#K1)) |
| W10 | 0xFC06 | test mode | DIAG. V1.0, TEST INITIAL, TEST LCD, TEST LED, TEST SWITCH … TEST D-RAM, TEST PORT, TEST POWER | the service test's name table, PORT and POWER after the 15 documented tests ([K1](#K1)) |
| W11 | 0xF561 | test mode | S1 S2 S3 S4 S5 S6 INC DEC MEM STO EDT BYP TG BP | the key names of the key test (inferred) ([K1](#K1)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the CPU starts at `$B743` (the reset vector at `$FFFE`); a self-test runs at every power-on: internal RAM, external RAM, ROM paging, then the ACIA and DSP link; a fault shows E1, E2, E3 or E4 on the program-number display | documented; code (the order, the vector) |
| B2 | the SRAM is checked at every normal power-on; a weak or missing battery shows BATTERY ERROR | documented |
| B3 | if power was cut while a card was in use and the card is gone, NO RAM CARD is shown; with a low battery the internal data may be lost, shown as MEMORY DATA ERROR or MEMORY NO. ERROR | documented |
| B4 | the last program and parameter state are recalled; the unit starts in memory mode | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | PAGE ▲ + MEMORY + EDIT | the service test program: "DIAG. V1.0", an automatic check of the ACIA and LSI control, ROM paging and battery, then tests 1–15 chosen with the page keys and started with the first function key; test 9 returns to normal once 1–8 are done, test 99 at any time. In the code, boot reads the panel port `$0400` and sets a flag (`$155B` bit 0) that sends it to the test program at `$BE00` | test 8 erases the user memory | documented (service manual); code (the gate) |
| K2 | PAGE ▼ + STORE + BYPASS | RAM initialise: the user memory returns to the factory settings | user programs, tables, setup | documented |

The tests: 1 LCD, 2 LEDs, 3 keys in order, 4 rear foot switches, 5 RAM card (needs an MCD32 with write protect
off), 6 encoder, 7 MIDI loop (Out to In by cable, the switch on Out), 8 user RAM initialise (STORE to confirm),
9 return, 10 pre DEQ, 11 post DEQ, 12 DSP2, 13 DSP2 trigger, 14 DRAM (names the failing chip), 15 AD board, for the
factory only (documented). The test program's name table also lists **PORT** and **POWER** after those 15; what they do was not traced (code). Of all the tests only 8 writes to memory; the EQ, DSP, DRAM and AD tests read or measure (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no loader in the image, and the SysEx receiver takes no download or write command; Yamaha's revisions are new XM249 parts (A, B, F), so an update is a chip change | code; documented (the parts) |
| U2 | a custom build would go in as a 1 Mbit EPROM at IC3; the start-up check of ROM paging (E3) and the DSP (E4) must pass | inferred |
| U3 | back up first: bulk out of All (Edit page 3), or user programs to a card | documented |

## Ghidra quick start

For your own session on your own copy of revision F ([B2](https://wiki.jamtronix.com/spx990/sources/index.md#firmware-builds-read)); we publish no image.
The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/spx990/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). This read was made with a stand-alone
6303 disassembler, not in Ghidra; the labels are CPU addresses and fit any 6800-family disassembler.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | `yamaha_spx990_mx249f.bin`, 131,072 bytes, SHA-256 `4c4438393b8b619a7aa8170f5f8ccf26fcfb0b57444811689f23e0c0db33b678` ([B2](https://wiki.jamtronix.com/spx990/sources/index.md#firmware-builds-read)). Not the B image: its kernel half is blank ([V2](#V2)) | code |
| J2 | Language | Ghidra has no HD6303 of its own. The [GhidraMC6800](https://github.com/sigurasg/GhidraMC6800) extension's `HD6301:BE:16:default`, as used for the [TR-707](https://wiki.jamtronix.com/tr-707/boot-and-firmware/index.md#ghidra-quick-start), should fit: the 6303Y runs the 6301 instruction set. Not tried here; MAME's `unidasm` also disassembles the 6301 | inferred |
| J3 | Memory blocks | load image `0x18000`–`0x1FFFF` at `$8000`–`$FFFF`, the fixed kernel; on-chip registers `$00`–`$1F` (port `$17` selects the ROM or card page), internal RAM `$40`–`$13F`; panel in `$0400`, LED strobe `$0500`, the ACIA at `$0700`/`$0701`, external SRAM `$0800`–about `$1FFF`; the 8 KB paged window `$6000`–`$7FFF`, one overlay block per page of the rest of the image as needed (page table at `$90B9`) | code; inferred (the window's size) |
| J4 | Entry points | reset `$B743` (vector `$FFFE`), NMI `$BB2F`, IRQ1 `$BB3F`, the serial interrupt `$BB5A`; the stack is near `$1E9B` | code |
| J5 | Where to start | the SysEx parser `$F6CB`, its header match `$F78D` and data-name dispatch `$F7AB`, the program handler `$F7EA`; the DSP command `$9C16` and read-back `$9C6C`, the effect loader `$9ACB`; the test program `$BE00` and its name table at file offset `0xFC06` (a paged part of the image) | code |
| J6 | Traps | much of the code and data sits in pages that only appear in the `$6000` window, so a jump into it shows as a jump to nowhere until the right page is mapped; the effect blocks streamed to the DSP are YM6007 data, not 6303 code | code; inferred (the second) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether IC3 is socketed |
| Q3 | What changed from A to B to F; the B image's missing half leaves only its data bank to compare |
| Q4 | The DSP2's and DEQ2's instruction formats, which no public tool covers; whether each effect's 1 KB block is program only or program and coefficients |
| Q5 | What the PORT and POWER tests do |
