# Alesis D4 and DM5: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | D4 program | one 27C512 EPROM at U5, in a 28-pin socket | 1.00 (pre-production), 1.01 to 1.04 | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=16)) |
| V2 | DM5 program | the software EPROM at U15; the parts list has one 28-pin DIP socket, its position not given | 1.01 | documented |

Alesis published no image or update file. The D4's 1.04 was read here ([R1](https://wiki.jamtronix.com/d4/sources/index.md#R1)): it is not address-scrambled, unlike the [HR-16](https://wiki.jamtronix.com/hr-16/index.md)'s, and its start-up and serial-interrupt vectors are plain 8051 jumps (code). The version digits on the screen are filled in at run time, not stored as text, so the image is named 1.04 from its file, not from a string in it (inferred).

### Software history

| ID | Version | Date | What changed | Tag |
|---|---|---|---|---|
| H1 | D4 1.01 | 15 Sep 1991 | first production release; drumset names changed from 1.00 | documented |
| H2 | D4 1.02 | 13 Dec 1991 | flam and roll trigger fix; trigger TYPE replaced by crosstalk, decay and noise floor on a new page, with a velocity curve; non-destructive RAM test; lower self-test trigger threshold; trigger 9 note on most presets; better voice stealing; real-time bytes inside SysEx ignored; new trigger dump `05`; System Info request no longer sends the whole memory; Display Message `04` fixed | documented |
| H3 | D4 1.03 | 2 Jan 1992 | voice allocation dropout fixed; note selection on triggers 3, 7, 11 fixed | documented |
| H4 | D4 1.04 | 19 Mar 1992 | crash on a flurry of notes with SINGLE or GROUP voices fixed; SysEx timeout 250 ms (from 80 ms); MIDI BUFFER OVERFLOW shown correctly; lower self-test trigger threshold | documented |
| H5 | DM5 1.01 | 22 Sep 1995 | first production release | documented |

## Interesting strings

From the D4's 1.04 image ([R1](https://wiki.jamtronix.com/d4/sources/index.md#R1)); curated, not every string. Addresses are the image's own (8051 code
space from `0x0000`, [J3](#J3)). The display has two lines of 16 characters and the screens are stored both lines
back to back, padded with spaces; a / here marks the line break. Run-time fields are held as letters (`v.rr`, `xx`,
`nn`). The sound names are 8-character fields, each after two other bytes.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0004, 0x0015, 0x001E | credit | Alesis, MILLER, DAVID | three words in the unused gaps of the 8051 interrupt vectors, very probably the maker's and the programmer's names as a signature (inferred) |
| W2 | 0x3C62 | credit | (C) 1991 ALESIS / CORPORATION | the copyright screen ([J5](#J5)) |
| W3 | 0x3C82 | version | SOFTWARE VERSION / NUMBER: v.rr | the version screen ([B5](#B5)); the digits are filled at run time ([V1](#V1)) |
| W4 | 0x4574 | status | ALESIS D4, DRUM, MODULE | very probably the start-up screen, with custom characters near it (inferred) |
| W5 | 0x3CA3 | errors | SOFTWARE ERROR / NUMBER: xx, MIDI BUFFER / OVERFLOW! | a software fault, and the overflow message fixed in 1.04 ([H4](#H4)) |
| W6 | 0x3FE3 | status | SYSEX BACKUP:, RECEIVING SYSEX / DATA FROM MIDI.., SYSEX DATA / ERROR!, SENDING SYSEX / DATA OUT MIDI.. | the SysEx backup screens ([U2](#U2)) |
| W7 | 0x0D00 | menu | SYSTEM (ALL), EDIT BUFFER, TRIGGER SETUP, PROGRAM TABLE | what a SysEx backup can send ([U2](#U2)) |
| W8 | 0x3D82, 0x3DE3 | menu | RECALL ALL 21 / ALESIS DRUMSETS; PLAYING ALESIS / DEMO SONG | the factory recall ([menu-map S20](https://wiki.jamtronix.com/d4/menu-map/index.md#S20)) and the demo ([menu-map S22](https://wiki.jamtronix.com/d4/menu-map/index.md#S22)) |
| W9 | 0x558F | test mode | D4 DIAGNOSTICS, TESTING RAM..., ERROR IN RAM, ALL RAM OK, TESTING EPROM..., ERROR IN EPROM, EPROM OK | the self test's first steps ([K1](#K1)) |
| W10 | 0x5603 | test mode | LED TEST, MIDI IN/OUT TEST, MIDI I/O ERROR, MIDI IN/OUT OK, DAC OFFSET CAL, CHECK LEVELS, TESTING TRIG x, ERROR IN TRIG x, TEST MAIN LEFT … TEST AUX RIGHT | the rest of the self test ([K1](#K1)) |
| W11 | 0x56BF | voices | Standard Stuff, Articulation, Classic Hex, The Ballad Set, Scratch/House … Tribal Stuff, Chromatic #2, Demo Set 1 to 3 | the factory drum set names, 14 characters each ([H1](#H1)) |
| W12 | 0x8002 | voices | Big "O", Stomp!, Industry, Spiked, Spike RM, Spike HL, Pillow … | the sound names, kick drums first (inferred from the names) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the reset circuit holds the CPU and shuts the SRAM's chip enable until the raw supply is steady (and again when it falls below about 7.2 V) | documented |
| B2 | the quiet power-up circuit keeps the outputs off until reset ends | documented |
| B3 | the unit sends its Universal identity reply (version and revision) on MIDI OUT | documented |
| B4 | the DM5 comes up in the last drum set and page used | documented |
| B5 | the software version shows in DRUM SET mode with both cursor buttons pressed together | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **MIDI + DRUMSET** (D4) | self test: RAM, ROM checksum, LEDs, MIDI loop-back (needs a cable OUT to IN), output levels, triggers, buttons, DAC trim; MIDI steps on | the RAM test was destructive before 1.02 | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=12)) |
| K2 | **OUTPUT + VOICE** (D4 and DM5; release at once on the DM5) | clears memory and reinitialises: drum sets, MIDI and trigger settings to defaults, the edit buffer | yes | documented |
| K3 | **DRUMSET + GROUP** (DM5) | Individual Test mode: the VALUE dial picks a test, STORE runs it, MIX + OUTPUT leaves | not stated | documented |
| K4 | **DRUMSET + MIDI** (DM5) | All Test mode: every test in turn | not stated | documented |

In the D4's 1.04 image the self-test screens sit together at `0x5590`: TESTING RAM, TESTING EPROM, LED TEST, MIDI IN/OUT TEST, DAC OFFSET CAL, CHECK LEVELS, TESTING TRIG (one trigger at a time), and TEST MAIN LEFT, MAIN RIGHT, AUX LEFT, AUX RIGHT (code). How K1's keys lead to them in the code is not traced ([Q4](#Q4)).

The DM5's tests, in order: ROM, RAM, each LED, all LCD pixels, switches and encoder (end with both cursors), MIDI
loop-back, the four outputs (OUTPUT steps), the 12 trigger inputs one at a time with a cable from MAIN LEFT (never all
at once) (documented). Not at power-on: DRUM SET held with PREVIEW plays the demo, any button stops it (documented).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update path is documented: no loader, no update SysEx, no card. A newer version is a new EPROM at U5 {U15} | inferred |
| U2 | back up first: the System (All) dump (MIDI page 5 on the DM5) or a request for each structure ([X10](https://wiki.jamtronix.com/d4/midi-documented/index.md#X10)) | documented |
| U3 | after a new EPROM, reinitialise (K2) if the unit misbehaves; this clears memory, so reload the backup | inferred |

## Ghidra quick start

All rows: code (our reading of the D4's 1.04 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | D4 1.04, 65,536 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/d4/sources/index.md#R1); load it as it is (no scramble) |
| J2 | Language | `8051:BE:16:default` (built into Ghidra) |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF` = the image; EXTMEM (MOVX) for the data space: writes below `0x8000` go to the latches chosen by A12–A14 ([A2](https://wiki.jamtronix.com/d4/hardware/index.md#A2)), and the code's variables sit at `0x99xx`–`0x9Dxx` |
| J4 | Entry points | reset `0x0000` (long jump to `0x0075`); serial interrupt `0x0023` (MIDI) |
| J5 | Where to start | the serial interrupt; the screen text: copyright and version template at `0x3C62`, SysEx backup messages at `0x3FE3`, self-test screens at `0x5590`, PROGRAM TABLE at `0x0D31`. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/d4/ghidra-labels.csv) |
| J6 | Traps | MOVX addresses go in EXTMEM, not CODE; much of the data space is reached by `MOVX @R0`/`@R1`, whose high byte is whatever P2 holds (often `0x9C`), so an 8-bit address alone says little; no MAME driver to check a map against |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the DM5's EPROM is socketed on every board, and its size |
| Q2 | DM5 versions after 1.01 |
| Q3 | Whether a D4 EPROM runs on a DM5 board or the reverse (the D56IFT changes the memory map, so unlikely) |
| Q4 | Where the 1.04 code checks K1's keys at power-on and enters the test screens |
| Q5 | Which latch drives what: the code writes most often to `0x5000`, also to `0x1000`–`0x6000`; which one is the LCD, the trigger select and the ROM address bits is not pinned |
