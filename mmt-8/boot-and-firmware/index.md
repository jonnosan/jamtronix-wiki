# Alesis MMT-8: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM U12, 27C256, 32 KB, Alesis part 2-19-0256 | main board; socketed by [altstrument](https://altstrument.org/devices/alesis-mmt-8/) (reported) | the history below; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) names 1.08, 1.09 and 1.11 | documented ([parts list](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=40)); builds reported |

No image is linked here; Alesis never published one. The 1.11 image is 32,768 bytes and [SLOP-8](https://github.com/ewanuno/SLOP-8)
gives its EPROM checksum as `91C7` so an owner can check a read of their own chip (reported). A full disassembly and
decompilation of 1.11 is public in [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) (reported).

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

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a comparator holds the 8031 in reset until the raw supply passes about 7 V and the +5 V rail is steady, and again at power-off | documented ([service manual](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html?page=8)) |
| B2 | a reset in the middle of writing a two-byte pointer can leave memory that locks the unit up until it is reinitialised (K1) | documented |
| B3 | from 1.10 the footswitch is read once at power-on to learn its polarity | documented |
| B4 | the 8031 sends a byte before its MIDI test, as some 8051 UARTs give bad data at power-up (1.03 on) | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **ERASE + PAGE UP + PAGE DOWN** held at power-on for about 3 s | clears memory and sets every variable to its starting value | yes: everything | documented ([owner's manual](https://www.manualslib.com/manual/207506/Alesis-Mmt-8.html?page=41)); found in the reset code by [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) (reported) |
| K2 | **LOOP + QUANT** held at power-on | factory self test: RAM, EPROM, an LED test, MIDI in/out and tape I/O, each shown on the display; it stops at a failure | not stated | reported ([audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), from the reset code and its simulator; [SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#if-something-goes-wrong), which removes it); the service manual says a self test exists and should follow every repair (documented) |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Change the EPROM at U12 for one with the new version; there is no loader | inferred (program in EPROM; no update procedure in the documents) |
| U2 | Save the memory to tape or SysEx first. A chip swap keeps the battery SRAM, but a new program may not read it the same way; the [SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#installing) warns memory may not survive | inferred; reported |
| U3 | Hardware updates for older boards (a MIDI Out pull-up on revision A, a MIDI In threshold resistor for false notes, the SRAM supply) are in the service manual's updates section | documented |
| U4 | Custom programs go in the same way: [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) and [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/) are built with SDCC into a 32 KB image; [SLOP-8](https://github.com/ewanuno/SLOP-8) is applied as a BPS patch to the owner's 1.11 image in a browser page or a script. Refitting the original chip undoes each | reported |
| U5 | [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) and the stock program don't read each other's dumps ([OpenMMT-8](https://github.com/uAdvanced/openmmt-8) uses its own header); [SLOP-8](https://github.com/ewanuno/SLOP-8)'s dumps are read both ways | reported ([OpenMMT-8](https://github.com/uAdvanced/openmmt-8), [SLOP-8](https://github.com/ewanuno/SLOP-8#what-it-adds)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the self test erases memory as the [HR-16](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#K1)'s does, and how it ends |
| Q2 | Whether 1.02–1.07 were also sold on a different EPROM part number |
