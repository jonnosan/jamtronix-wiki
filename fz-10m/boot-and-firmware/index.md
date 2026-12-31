# Casio FZ-10M: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Where the program lives | two 32 KB EPROMs (low and high byte), 64 KB, on the main board | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| V2 | FZ-1, FZ-10M | ROM version B; the two models have different images (FZ-1 "FZ1S/FZ2S", FZ-10M "MZ1B/MZ2B" by their dump names) | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| V3 | FZ-20M | ROM version C, labelled for the hard disk | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |
| V4 | Program files | a disk file of type 5 is loaded at 6000h and run; Casio's optional software (diagnostics, the FZ-20M's HDD Operator) is delivered this way | documented (programmer's reference, service manual); reported ([Sound On Sound, August 1989](https://www.muzines.co.uk/articles/casio-fz20m-sampler/5621)) |
| V5 | FZ-1 program | the two EPROMs interleave even and odd bytes; the reset vector jumps to `F000:0650`; one routine resets the sound engine at power-on and at every mode change; LOAD and SAVE share one path for floppy, the external port and SysEx, so a voice has the same bytes on disk as in a dump | reported ([filib.io](https://filib.io/posts/2026-05-31-notes-on-a-1987-samplers-firmware.html)), for the FZ-1's image |
| V6 | FZ-10M program, read here | ROM version B: two 32 KB EPROMs, even and odd bytes, interleaved into one 64 KB image (the MAME `fz10m` set); it shows `- ROM ver.[B] -` and `FULL-DATA-FZ`, and an eight-letter ASCII signature follows the reset jump | code; the interleave also reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)) |

No image is linked: Casio never issued one for download. A full disassembly of the FZ-1 OS (about 1 MB of source) and a help file on its ROM routines have been shared on an owners' site; they were not read for this page, and are not linked because they are made from the ROM image (reported).

## Interesting strings

From ROM version B, the two EPROMs interleaved ([R1](https://wiki.jamtronix.com/fz-10m/sources/index.md#R1)); curated, not every string. Addresses are the
linear addresses with the image loaded at `F000:0000` ([J3](#J3)), so `0xF0000` is the image's first byte. Menu
items are 22-byte records: 16 characters of text, then 6 bytes of menu links (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0xFFFF5 | credit | HIROYUKI | the eight-letter signature right after the reset jump ([V6](#V6), [B3](#B3)); a given name, very likely a programmer's (inferred) |
| W2 | 0xFBD02 | version | CASIO, DIGITAL SAMPLING, SYNTHESIZER | the banner at power-on ([B2](#B2)) |
| W3 | 0xFDC99 | version | - ROM ver.[B] - | the version line among the System Tools items ([K1](#K1)) |
| W4 | 0xFDC41 | test mode | [OPT  SOFTWARE], [SYSTEM  TOOLS], [FLOPPY  CHECK], [LCD     CHECK] | the main-menu items for loaded programs ([U2](#U2)) and the power-on System Tools ([K1](#K1)) |
| W5 | 0xFF776 | test mode | [READ SEC=****], [WRIT SEC=****], FDC READ ERROR, FDC WRITE ERROR | FLOPPY CHECK's read and write of one sector ([K1](#K1)) |
| W6 | 0xFD2F9 | menu | MAIN MENU, [SOURCE SELECT], [SAMPLING], [WAVE SYNTH], [VOICE EDIT], [BANK EDIT], [EFFECT/MIDI], [DATA DUMP] … | the main menu and its sub-items (spacing inside the brackets shortened here) |
| W7 | 0xFA89F | menu | -- PORT DUMP --, -- MIDI DUMP --, -- DISK DUMP --, DUMP DEV = ****, DISKPORTMIDI, [ REMOTE MODE ] | the dump device choice (4-letter fields: DISK, PORT, MIDI) and the remote mode screen ([J5](#J5)) |
| W8 | 0xFA814 | status | FULL-DATA-FZ | the name given to a full dump ([V6](#V6)) |
| W9 | 0xF4CE7 | errors | DISK ERROR, FILE NAME EXIST, NO DISK SPACE, FILE NOT FOUND, DISK PROTECTED … BANK No. ERROR, ERROR OPERATION | the disk and dump errors, 16-character fields |
| W10 | 0xF71A8 | parameters | SIN, SAW UP, SAW DOWN, TRIANGLE, SQUARE, RANDOM | the LFO waveforms, 8-character fields |
| W11 | 0xF95D7 | parameters | SAW-TOOTH, SQUARE, PULSE, DOUBLE SIN, SAW-PULSE, RANDOM | the preset waves for wave synthesis, 10-character fields |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the system ROM and RAM are checked; a fault is reported on the LCD | documented (FZ-1 service manual) |
| B2 | the Casio banner, then the main menu | documented (FZ-1 service manual) |
| B3 | reset at `FFFF:0000` is a far jump to `F000:0650`; that code disables interrupts and sets the V50's peripheral control registers at I/O `FFF0`–`FFFF` (serial, timer, interrupt and DMA units) before the rest of the start-up | code; the same jump reported for the FZ-1 ([filib.io](https://filib.io/posts/2026-05-31-notes-on-a-1987-samplers-firmware.html)) |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | DISPLAY held while switching on | the main menu gains SYSTEM TOOLS: FLOPPY CHECK (read or write a chosen logical sector, head cleaning, alignment), LCD CHECK; the ROM version is shown there | documented (FZ-1 service manual; FZ-20M service manual, page 10, for the rack model); the FLOPPY CHECK and LCD CHECK items and the version text are in the FZ-10M program (code), the key test that opens them was not traced in code; untried on an FZ-10M, that it works there inferred |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROMs; there is no loader for the ROM program | inferred |
| U2 | Casio's diagnostic floppy: from the main menu's OPT SOFTWARE item, it adds checks for wave RAM, switches, keys and controllers, MIDI (with a loop cable), the external port (with a second FZ) and a floppy read/write test | documented (FZ-1 service manual) |
| U3 | third-party upgrades: 4 MB with SIMMs, an IDE interface, a 1 MB board for the FZ-1, an OLED display | reported ([Rainer Buchty](http://www.buchty.net/casio/fz1-simm.html), [Rainer Buchty](http://www.buchty.net/casio/fz1-ide.html), [Deftaudio/Casio-FZ-1](https://github.com/Deftaudio/Casio-FZ-1), [Dreambrother7/FZ1oledlc](https://github.com/Dreambrother7/FZ1oledlc)) |

## Ghidra quick start

All rows: code (our reading of the FZ-10M's ROM version B image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | FZ-10M ROM version B, 65,536 bytes, made by interleaving the two 32 KB EPROMs (`mz1b` even bytes, `mz2b` odd bytes, as MAME's `ROM_LOAD16_BYTE`); hashes in [sources.md](https://wiki.jamtronix.com/fz-10m/sources/index.md#R1) |
| J2 | Language | `x86:LE:16:Real Mode` (built into Ghidra); the V50 runs the 8086 instruction set plus a few NEC additions |
| J3 | Memory blocks | ROM: the image at `0xF0000`–`0xFFFFF` (segment `F000`), the top mirror of the ROM region at `0x80000` ([A3](https://wiki.jamtronix.com/fz-10m/hardware/index.md#A3)); RAM `0x00000`–`0x0FFFF`; the banked wave-RAM window `0x10000`–`0x1FFFF` ([A2](https://wiki.jamtronix.com/fz-10m/hardware/index.md#A2)) |
| J4 | Entry points | reset `FFFF:0000` (`0xFFFF0`), a far jump to `F000:0650` (`0xF0650`), the boot code |
| J5 | Where to start | the boot code at `F000:0650` (the V50 peripheral set-up); the SysEx receiver at `0xFEB54`; the screen text (banner, menu items, dump-device and REMOTE MODE text). Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/fz-10m/ghidra-labels.csv) |
| J6 | Traps | loading at `0x80000`, where MAME maps the ROM, leaves the reset vector and the far jumps outside the block: load at `F000:0000`; the V50's own units are reached by `IN`/`OUT` to ports set at boot (the `FFF0`–`FFFF` registers), not by memory addresses; much of the I/O traffic in the `C0`–`E2` range is the V50's serial unit (MIDI), so read it before naming those ports; the FZ-1's program is a different build ([V2](#V2)), so don't assume its addresses match this one (inferred) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether holding DISPLAY at power-on adds System Tools on the FZ-10M too: documented for the FZ-1 and FZ-20M, and the menu items are in the FZ-10M program, but untried |
| Q2 | A list of ROM versions with dates |
| Q3 | Whether the diagnostic floppy's write test (U2) erases the disk; the service manual warns that the floppy check destroys the disk's contents |
| Q4 | Where in the program the power-on key test for System Tools sits (not traced) |
