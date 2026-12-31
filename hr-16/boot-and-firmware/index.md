# Alesis HR-16 and HR-16B: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM U11, 32 KB | main board | see the history below; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) names builds 1.06, 1.07, 1.09 and 2.00 for the HR-16 and 2.00 for the HR-16B | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=9)); builds reported |
| V2 | Sample mask ROMs | main board | one set per model | documented; part numbers in [hardware.md](https://wiki.jamtronix.com/hr-16/hardware/index.md#chips) |

| V3 | Address scramble | the EPROM's low eight address lines are wired in reverse order, so a raw read has each 256-byte page's bytes in bit-reversed order; see [The address scramble](#the-address-scramble) | code (1.07); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) `init_hr16` does the same (reported) |

No image is linked here; Alesis never published one.

### The address scramble

All rows: code (our reading of the 1.07 image), unless a row says otherwise.

| ID | Point | Detail |
|---|---|---|
| X1 | What | for a raw file offset `i`, the byte belongs at `(i & 0xFF00) + reverse8(i & 0xFF)`, where `reverse8` reverses the order of the eight bits (bit 0 becomes bit 7, and so on); the mapping is its own inverse |
| X2 | Undo it | in Python: `out = bytearray(len(raw))`, then for each `i`: `out[(i & 0xFF00) + int(f"{i & 0xFF:08b}"[::-1], 2)] = raw[i]` |
| X3 | Check it | the raw 1.07 read has no readable text; descrambled, it shows "* ALESIS HR-16 ** VERSION 1.07 *" at `0x1987`, the MIDI/UTIL list and the test screens |
| X4 | Burning | an image of your own must be scrambled the same way before it goes on the chip (the same mapping); inferred from the wiring |

### Software history

From the service manual's software history ([pages 1](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=26), [2](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=27), [3](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=28)); all documented.

All rows: documented (the service manual's software history), unless a row says otherwise.

| ID | Version | Date | Models | Changes |
|---|---|---|---|---|
| H1 | 1.01 | 1 Nov 1987 | HR-16 | first production |
| H2 | 1.02 | 1 Dec 1987 | HR-16 | steady tape sync pulse width with more than four drums on a beat; an extra byte before the MIDI test for 8051 UARTs |
| H3 | 1.03 | 14 Dec 1987 | HR-16 | song position fix after a tempo in the first song step; the test display reads HR-16 instead of MMT-8 |
| H4 | 1.04 | 16 Dec 1987 | HR-16 | cassette output fix |
| H5 | 1.05 | 30 Dec 1987 | HR-16 | cassette load fixes (pattern 99, voice settings) |
| H6 | 1.06 | 4 Jan 1988 | HR-16 | cassette load erased pattern 99 |
| H7 | 1.07 | 15 Jun 1988 | HR-16 | program change picks the next pattern while playing; song select in song mode when stopped; the DAC test reached with PATT + VOICE when stopped; display timing for production |
| H8 | 1.08 | — | — | not released |
| H9 | 1.09 | 25 Aug 1988 | HR-16 | song position after tempo-change steps; spot erase in record with quantize off; finer shuffle steps |
| H10 | 2.00 | 1989, day not given | HR-16, HR-16B | many fixes and features, not listed |
| H11 | 2.01 | 1990, day not given | HR-16B | JAM BLOCK renamed BLOCK |
| H12 | 2.02 | 3 Jul 1990 | both | swing in single step at 1/16; a copyright notice at power-on |
| H13 | 2.03 | 10 Mar 1992 | both | silence at the start of a pattern shortened from the top; SysEx loads garbled by real-time bytes; developers' names removed |

The version can be read from a dump: five ASCII bytes at offset `0E7`, the first a space (HR-16) or `B` (HR-16B), then
the number, such as `2.00` (documented: [service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=30)).

## Interesting strings

From 1.07, descrambled ([R1](https://wiki.jamtronix.com/hr-16/sources/index.md#R1), [X2](#X2)); curated, not every string. Addresses are CODE addresses in
the descrambled image (the folder's convention, [J3](#J3)); the raw chip read has no readable text. Screens are
32-byte records, two 16-character lines of the LCD; lists are fixed-width fields padded with spaces.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x1987 | version | * ALESIS HR-16 ** VERSION 1.07 * | the version screen, first of the screen text ([X3](#X3), [J5](#J5)) |
| W2 | 0x21E7 | credit | SOFTWARE BY MARCUS RYLE | a credit screen ([Q2](#Q2)) |
| W3 | 0x2327 | credit | HARDWARE BY KEITH BARR | a credit screen ([Q2](#Q2)) |
| W4 | 0x2367 | credit | SAMPLES BY ALLEN WALD; SOFTWARE BY FASTFORWARD DESIGNS | two more credit screens; 2.03 took the names out ([H13](#H13)) |
| W5 | 0x23A7 | errors | SOFTWARE ERROR NUMBER:, BUMMER, DUDE! | an internal-error screen and its second line or a companion screen (inferred); how it is reached is not traced |
| W6 | 0x1EC7 | menu | 1 SET MIDI CHANNEL, 2 RECEIVE MIDI DRUM NOTES, 3 TRANSMIT MIDI DRUM NOTES … 13 PAD DYNAMICS, 14 SONG LOOP ENABLE | the MIDI/UTIL pages ([J5](#J5)) |
| W7 | 0x1DC7 | menu | SAVE ALL PATTS & SONGS TO TAPE, CHECK TAPE DATA FOR ERRORS, LOAD ONE PATT FROM TAPE … SEND ALL PATTS & SONGS OUT MIDI | the tape and dump pages |
| W8 | 0x2147 | errors | CAN'T READ THIS VERSION TAPE, THIS IS NOT AN HR-16 TAPE, TAPE SPEED IS TOO SLOW, TAPE SPEED IS TOO FAST | tape load errors |
| W9 | 0x5025 | test mode | HR16 DIAGNOSTICS, TESTING RAM..., ERROR IN EPROM, LED TEST, TAPE IN/OUT TEST, MIDI I/O ERROR, DAC OFFSET CAL | the self test's screens ([K1](#K1), [K3](#K3), [Q3](#Q3)) |
| W10 | 0x438A | voices | 24" POWER KICK, 22" DEEP KICK … 8x14" WOOD SNARE … TAMBOURINE, HAND CLAPS, FINGER SNAP, DRUM STICKS | the 49 sound names, 16-character fields |
| W11 | 0x538B | parameters | MIDI & INTERNAL, INTERNAL ONLY, TAPE SYNC IN; SOFT RESPONSE … FIXED VOLUME 8 (0x5414) | the clock-source and pad-dynamics choices, 16-character fields |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a reset circuit compares the raw +10 V with the regulated +5 V and holds the 8031 in reset until the supply is steady, and again at power-off so the SRAM is not corrupted | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=9)) |
| B2 | from 2.02 a copyright notice shows at power-on | documented |
| B3 | 1.07 starts at the reset vector `0x0000` with a long jump to `0x015D` | code |

### Power-on keys

From the service manual's hidden-key list ([page](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=14)); all documented.

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **QUANT + MIDI/UTIL** held at power-on | self test: ROM, RAM, MIDI loop-back, tape loop-back, LEDs, then the DAC adjust. Needs a MIDI cable Out to In and a 1/8" cable tape out to tape in | yes: all user memory | documented |
| K2 | **ERASE + DELETE + RECORD** held at power-on | clears memory and reinitialises | yes | documented |
| K3 | **PATT + VOICE**, held, when stopped (1.07 on) | DAC adjust: a tom plays quietly once a second while R90 is trimmed for least noise; STOP leaves | no | documented |

The self test does not test the address bus; Alesis suggests filling memory by copying patterns for that (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change the EPROM U11 for one with the new version; there is no loader | inferred from the service manual (program in EPROM, no update procedure) |
| U2 | Save the memory to tape or SysEx first: an update by chip keeps the battery SRAM, but a reinitialise (K2) or self test (K1) clears it | inferred; K1, K2 documented |
| U3 | Hardware updates in the service manual: a new SRAM supply circuit (needed with a 58257 SRAM) and metal zener diodes in place of glass ones on revision A and CA boards | documented ([service manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=15)) |

## Ghidra quick start

All rows: code (our reading of the 1.07 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 1.07, 32,768 bytes, SHA-256 of the raw read in [sources.md](https://wiki.jamtronix.com/hr-16/sources/index.md#R1); **undo the address scramble first** ([X2](#X2)); the descrambled file is what Ghidra loads, and its SHA-256 is in [sources.md](https://wiki.jamtronix.com/hr-16/sources/index.md#R1) too |
| J2 | Language | `8051:BE:16:default` (built into Ghidra) |
| J3 | Memory blocks | CODE `0x0000`–`0x7FFF` = the descrambled file (the chip is mirrored at `0x8000`); EXTMEM (MOVX) `0x0000` keypad read, `0x0002` DM3AG, `0x0004` LEDs, `0x0006`–`0x0007` LCD, `0x0008` keypad row, `0x8000`–`0xFFFF` battery RAM (from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), reported) |
| J4 | Entry points | reset `0x0000` (jumps to `0x015D`); external interrupt 0 `0x0003`, timer 0 `0x000B`, external interrupt 1 `0x0013`, timer 1 `0x001B`, serial `0x0023` (MIDI) |
| J5 | Where to start | the serial interrupt (MIDI ring), the screen text from `0x1987` (version, menus, the MIDI/UTIL list at `0x1EC7`, tape messages), the test screens at `0x5025`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/hr-16/ghidra-labels.csv) |
| J6 | Traps | a raw read loads as nonsense: descramble it; the code switches 8051 register banks inside the interrupt; MOVX addresses go in EXTMEM, not CODE |

## Open questions

| ID | Question |
|---|---|
| Q1 | What 2.00 added; the history says only "many" |
| Q2 | How 1.07 shows its credit screens ("SOFTWARE BY MARCUS RYLE", "HARDWARE BY KEITH BARR", "SAMPLES BY ALLEN WALD", "SOFTWARE BY FASTFORWARD DESIGNS" are in its text, code); 2.03 took the names out (documented, H13) |
| Q3 | Whether the self test has more steps than the six listed, or a way to skip the memory erase. 1.07's test screens are RAM, EPROM, LED, tape in/out, MIDI in/out and DAC offset (code); the order they run in is not traced |
