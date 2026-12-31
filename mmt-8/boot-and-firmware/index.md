# Alesis MMT-8: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM U12, 27C256, 32 KB, Alesis part 2-19-0256 | main board; socketed by [altstrument](https://altstrument.org/devices/alesis-mmt-8/) (reported) | the history below; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) names 1.08, 1.09 and 1.11 | documented ([parts list](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=40)); builds reported |

No image is linked here; Alesis never published one. The 1.11 image is 32,768 bytes and [SLOP-8](https://github.com/ewanuno/SLOP-8)
gives its EPROM checksum as `91C7` so an owner can check a read of their own chip (reported); the image read here, the one
published by [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), sums to `91C7` as well (code). The program's own check is different: the self test adds `01FE`
and the bytes `0000`–`7FFD` and compares the 16-bit result with the word at `7FFE`, high byte first (`9319` in 1.11; code,
[T2](#T2)). A full disassembly and decompilation of 1.11 is public in [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) (reported).

### Software history

From the service manual's software history ([pages 1](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=11),
[2](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=12), [3](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=13));
all documented. Each version's fixes are listed under its own date line; the rows summarise them.

All rows: documented (the service manual's software history).

| ID | Version | Date | Changes |
|---|---|---|---|
| H1 | 1.02 | 1 Nov 1987 | first production |
| H2 | 1.03 | 1 Dec 1987 | tape sync no longer drops a clock at a loop; sustain (CC 64) off sent on each channel at stop; an extra byte before the MIDI test for 8051 UARTs; **never released** |
| H3 | 1.04 | 8 Dec 1987 | step-edit display and sub-beat fixes |
| H4 | 1.05 | 16 Dec 1987 | cassette output could write far too much data |
| H5 | 1.06 | 30 Dec 1987 | cassette load of part 99 alone corrupted data |
| H6 | 1.07 | 4 Jan 1988 | cassette load or verify erased part 99 |
| H7 | 1.08 | 26 May 1988 | display and editing fixes; longer LCD delays for production |
| H8 | 1.09 | 8 Mar 1989 | sync fixes after stop/continue; SysEx playback on tracks with a channel set; **locate to a beat by holding FF or REW and typing it** |
| H9 | 1.10 | 22 Jul 1989 | **footswitch polarity sensed at power-on** (open assumed with none); quantize and step-edit crashes fixed |
| H10 | 1.11 | 31 Oct 1990 (the page's date) | empty parts can't be edited; length and note-duration fixes |

## Interesting strings

From 1.11 ([R1](https://wiki.jamtronix.com/mmt-8/sources/index.md#R1)); offsets in the 32 KB image. Curated, not every string.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x2289 | banner | * ALESIS MMT-8 ** VERSION 1.11 * | the start-up screen and version |
| W2 | 0x230B | credit | HARDWARE BY KEITH BARR | a credit screen ([F13](https://wiki.jamtronix.com/mmt-8/index.md#F13)) |
| W3 | 0x24E1 | credit | SOFTWARE BY MARCUS RYLE | a credit screen |
| W4 | 0x25AB | credit | SOFTWARE BY FASTFORWARD DESIGNS | a credit screen |
| W5 | 0x6015 | menu | CONTRLER PRG CHNG AF TOUCH PCH BEND SYS EXCL | the event types the filters and editor name |
| W6 | 0x7C68 | test | MMT8 DIAGNOSTICS, TESTING RAM..., ALL RAM OK, ERROR IN RAM, TESTING EPROM..., EPROM OK, LED TEST, TAPE IN/OUT TEST, MIDI IN/OUT TEST | the factory self test's screens ([S35](https://wiki.jamtronix.com/mmt-8/menu-map/index.md#S35)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a comparator holds the 8031 in reset until the raw supply passes about 7 V and the +5 V rail is steady, and again at power-off | documented ([service manual](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=8)) |
| B2 | a reset in the middle of writing a two-byte pointer can leave memory that locks the unit up until it is reinitialised (K1) | documented |
| B3 | from 1.10 the footswitch is read once at power-on to learn its polarity | documented |
| B4 | the 8031 sends a byte before its MIDI test, as some 8051 UARTs give bad data at power-up (1.03 on) | documented; in 1.11 the self test sends `00` before its test byte (code, [T4](#T4)) |
| B5 | the start-up at `00FB` sets the stack to `2F`, the timers (TMOD `21`, TCON `51`), the serial port (SCON `70`, TH1 and TL1 `FF`: 31250 baud at 12 MHz) and clears internal RAM `02`–`7F` | code |
| B6 | it writes `01` to `FF00`, then sets up the LCD at `FF08`: `38` four times with pauses, then `06`, `0E`, `01` | code |
| B7 | it scans the keys once, a column at a time through `FF06` with the rows on port 1: a three-key pattern (one key in the first column, two in the third) clears memory ([K1](#K1)); two keys in the sixth column start the self test at `7B13` ([K2](#K2)) | code; which keys they are, from the names in [K1](#K1) and [K2](#K2) |
| B8 | with no keys, it checks for the signature `27 B5` at data `02FE`–`02FF`: if it is missing, or after the clearing keys, memory is initialised and the signature written | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ERASE + PAGE UP + PAGE DOWN** held at power-on for about 3 s | clears memory and sets every variable to its starting value | yes: everything | documented ([owner's manual](https://www.manualslib.com/manual/207506/Alesis-Mmt-8.html?page=41)); found in the reset code by [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) (reported); the 1.11 reset code tests a three-key pattern first (code, [B7](#B7)) |
| K2 | **LOOP + QUANT** held at power-on | factory self test: RAM, EPROM, an LED test, MIDI in/out and tape I/O, each shown on the display ([Self test](#self-test)); it stops at a failure, and after a pass the unit starts as usual | **yes: everything** (code: the RAM test writes over all of memory, [B8](#B8)) | keys reported ([audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), from the reset code and its simulator; [SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#if-something-goes-wrong), which removes it); a two-key combination in the reset code (code, [B7](#B7)); the steps code (1.11); the service manual says a self test exists and should follow every repair (documented) |

### Self test

What the 1.11 self test does, in order; each step shows MMT8 DIAGNOSTICS or its own title on the display. A failure
shows its error line and stops there until power-off.

All rows: code (our reading of the 1.11 image).

| ID | Step | What it does | Needs |
|---|---|---|---|
| T1 | RAM | writes a pattern (each byte 3 more than the last) over data `0000`–`FEFF`, then reads it back; ERROR IN RAM on a mismatch | nothing |
| T2 | EPROM | adds `01FE` and the bytes `0000`–`7FFD` in 16 bits and compares with the word at `7FFE`; ERROR IN EPROM on a mismatch | nothing |
| T3 | LED TEST | all lights on, then one light at a time along the seven mode lights (`FF04`) and the eight track lights (`FF02`) | eyes |
| T4 | MIDI IN/OUT TEST | sends `00`, then `55`, and passes when `55` comes back on MIDI In | a cable from MIDI Out to MIDI In |
| T5 | TAPE IN/OUT TEST | switches tape out (port 3 bit 4) and waits for an edge on tape in (external interrupt 0) | a cable from tape out to tape in |
| T6 | end | jumps back to the start-up at `00FB`; the signature check there finds memory overwritten and initialises it ([B8](#B8)) | |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change the EPROM at U12 for one with the new version; there is no loader | inferred (program in EPROM; no update procedure in the documents) |
| U2 | Save the memory to tape or SysEx first. A chip swap keeps the battery SRAM, but a new program may not read it the same way; the [SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#installing) warns memory may not survive | inferred; reported |
| U3 | Hardware updates for older boards (a MIDI Out pull-up on revision A, a MIDI In threshold resistor for false notes, the SRAM supply) are in the service manual's updates section | documented |
| U4 | Custom programs go in the same way: [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) and [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/) are built with SDCC into a 32 KB image; [SLOP-8](https://github.com/ewanuno/SLOP-8) is applied as a BPS patch to the owner's 1.11 image in a browser page or a script. Refitting the original chip undoes each | reported |
| U5 | [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) and the stock program don't read each other's dumps ([OpenMMT-8](https://github.com/uAdvanced/openmmt-8) uses its own header); [SLOP-8](https://github.com/ewanuno/SLOP-8)'s dumps are read both ways | reported ([OpenMMT-8](https://github.com/uAdvanced/openmmt-8), [SLOP-8](https://github.com/ewanuno/SLOP-8#what-it-adds)) |

## Ghidra quick start

All rows: code (our reading of the 1.11 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 1.11, 32,768 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/mmt-8/sources/index.md#R1); the raw file loads as it is: no address scramble, unlike the [HR-16](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#V3)'s |
| J2 | Language | `8051:BE:16:default` (built into Ghidra), raw binary, base `0000` |
| J3 | Memory blocks | CODE `0000`–`7FFF` = the file; EXTMEM `0000`–`FEFF` the battery RAM (the dump's image starts at `0400`), `FF00`–`FF09` the panel ([A11](https://wiki.jamtronix.com/mmt-8/hardware/index.md#A11) to [A8](https://wiki.jamtronix.com/mmt-8/hardware/index.md#A8)); writes to the other `FFxx` addresses are read back as variables ([A13](https://wiki.jamtronix.com/mmt-8/hardware/index.md#A13)) |
| J4 | Entry points | reset `0000` (jumps to `00FB`); external interrupt 0 `0003` (tape sync tick); timer 0 `000B` (tempo tick); external interrupt 1 `0013` (returns at once); timer 1 `001B` (jumps to `76B2`); serial `0023` (MIDI in and out rings) |
| J5 | Where to start | the MIDI parser at `0B26` and its jump tables at `0B47` (status) and `0DBB` (system messages); the dump receiver at `0DE6` and sender at `748B`; the reset key scan at `014A`; the self test at `7B13` and its screens at `7C68`; the screen text from `2289`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/mmt-8/ghidra-labels.csv) (RAM and the panel as `EXTMEM::`, internal RAM as `INTMEM::`) |
| J6 | Traps | about two thirds of the image is text and tables, which Ghidra's 8051 output can show as code, with made-up port and SysEx meanings: check each claim against the bytes. Much of the RAM is reached with `MOVX @R0` or `@R1`, whose high address byte is whatever was last put in port 2, so set it by hand when you follow one. The screen-text helper at `7C4F` shows the 16 bytes *after* the address it is given. A read of an `FFxx` address returns RAM, not the latch (inferred from the decoder, which acts on writes: [H5](https://wiki.jamtronix.com/mmt-8/hardware/index.md#H5)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Which keys, at which moment, bring up the three credit screens chosen at `0634` |
| Q2 | Whether 1.02–1.07 were also sold on a different EPROM part number |
