# Linn 9000: boot and firmware

## Firmware images

| ID | Version | Text in it | Size | Tag |
|---|---|---|---|---|
| V1 | 5.17 | Linn Electronics, 1985 | 5 × 16,384 bytes | code |
| V2 | 6.62 | Linn Electronics, 1986; names Forat Electronic as contact, and asks for Forat's SMPTE card and a memory upgrade | 5 × 16,384 bytes | code |
| V3 | 3.19 | not seen | — | reported ([Music Technologies Group](http://www.musictechnologiesgroup.com/mtg_eproms.htm)) |

The program is said to be mostly Forth, with machine code where speed mattered (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)). Hashes are in [sources.md](https://wiki.jamtronix.com/linn-9000/sources/index.md).

## Interesting strings

From 6.62, chip B ([R6](https://wiki.jamtronix.com/linn-9000/sources/index.md#R6)); curated, not every string. Addresses are the 8088's, chip B being mapped at
`0xEC000` ([memory map A1](https://wiki.jamtronix.com/linn-9000/hardware/index.md#A1)). Each string ends on a character with its top bit set; a leading `}` begins
a new screen (inferred) and byte `0x10` starts the display's second line, shown here as ` / `. 5.17's chip B
([R1](https://wiki.jamtronix.com/linn-9000/sources/index.md#R1)) has most of the same texts.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xEC000 | version, credit | Linn 9000 / rev 6.62, Copyright (c) 1986 Linn Electronics, Inc. | the start-up screen ([B2](#B2)); 5.17 has "rev 5.17" and 1985 in the same place ([V1](#V1)) |
| W2 | 0xEC044 | version | Version requires / Seq. RAM Upgrade; Contact: Forat / Electronics; Requires Forat / SMPTE/Sync Card | what 6.62 asks of the unit and whom to ask ([V2](#V2)); not in 5.17 |
| W3 | 0xEC1D2 | voices | Pad?, TM1 … TM4, CG1, CG2, SNR, STK, BAS, RD1, RD2, CR1, CR2, TAM, CSA, CLP, CBL, HAT | the drums' short names, four-character fields: toms, congas, snare, side stick, bass drum, rides, crashes, tambourine, cabasa, clap, cowbell, hi-hat (inferred) |
| W4 | 0xED0FF | menu | DSQ, DSX, MSQ, MSX, ALL, ALX, ALM, SND, KIT, PGM, ENV | the disk's file types ([file types](https://wiki.jamtronix.com/linn-9000/file-formats/index.md#file-types)) |
| W5 | 0xED0B9 | test mode | 1  Memory Test / 2  Beep On/Off | a menu with the memory test; its help text at `0xEDBF6` reads "1 tests memory / 2 beeping on&off" ([service functions](https://wiki.jamtronix.com/linn-9000/midi-undocumented/index.md)) |
| W6 | 0xED29D | test mode | 1 Mstat  2 Mtest / 3 Command List | memory status, memory test and the command lists ([service functions](https://wiki.jamtronix.com/linn-9000/midi-undocumented/index.md)); "Testing . . ." at `0xEC8CA` |
| W7 | 0xECA69 | errors | Error ZR, Error SC, Error TN, Error TB, Error CE, Error /0, Please document. | two-letter error codes, the last ones followed by a request to write the error down; "/0" is probably a division by zero (inferred) |
| W8 | 0xEC4B8 | loader | Not a Sound Tape, Incorrect / Software Version, Tape Data / Error, Tape Leader / Not Found | the cassette load's complaints; a tape from another software version is refused |
| W9 | 0xEC6D2 | status | A-D Converter / Not Installed, Trigger Boards / Not Installed, Disk Drive / not installed | options the program checks for before using them |
| W10 | 0xED060 | status | *SMPTE*  Bar / Frm --:--:--:--, Generating SMPTE, 1 Tone  2 MIDI / 3 SMPTE (4 Prnt) | the SMPTE screens 6.62 adds ([hardware](https://wiki.jamtronix.com/linn-9000/hardware/index.md)); 5.17 only offers "1  Tone or / 2  SMPTE" |
| W11 | 0xEDC8A | menu | Sorry, help not /  available. | the HELP! key's answer where it has no text ([C8](https://wiki.jamtronix.com/linn-9000/menu-map/index.md#C8)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | reset at `0xFFFF0` jumps to the start of EPROM C, which jumps to the set-up code | code (5.17) |
| B2 | the version and copyright are shown, then the Select Sequence screen | code (the text); documented |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | RECORD and ERASE held while switching on, after ten seconds off | **clears all memory**; also the maker's cure for a frozen unit | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROMs; there is no loader | documented; code |

The disk format has a file type for programs ([list](https://wiki.jamtronix.com/linn-9000/file-formats/index.md#file-types)), but nothing found suggests the operating system can be loaded from disk.

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels files, one a version, are
[ghidra-labels-517.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/linn-9000/ghidra-labels-517.csv) (5 addresses) and [ghidra-labels-662.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/linn-9000/ghidra-labels-662.csv) (15 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | chips B to F joined in that order, 81,920 bytes: 5.17 ([R1](https://wiki.jamtronix.com/linn-9000/sources/index.md#R1) to [R5](https://wiki.jamtronix.com/linn-9000/sources/index.md#R5)) or 6.62 ([R6](https://wiki.jamtronix.com/linn-9000/sources/index.md#R6) to [R10](https://wiki.jamtronix.com/linn-9000/sources/index.md#R10)), one Ghidra program each | code |
| J2 | Language | Ghidra's built-in `x86:LE:16:Real Mode`, raw binary (the CPU is an 8088) | code |
| J3 | Memory blocks | the joined image at `0xEC000`–`0xFFFFF`; RAM and ports not needed for these labels ([memory map](https://wiki.jamtronix.com/linn-9000/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0xFFFF0`, a far jump to `0xF0000`, which jumps on to the set-up code | code |
| J5 | Where to start | MIDI receive, 5.17 `0xFAB37` and 6.62 `0xF6A88`; the drum note map, `0xF033C` and `0xF0374` | code |
| J6 | Traps | give the start address as a segment and offset (`EC00:0000`); code is in the segment `F000`; each text ends on a character with its top bit set, so Ghidra's string search misses the last letter | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the disk's program files are for |
| Q2 | Whether 6.62 runs on a unit without Forat's cards |
