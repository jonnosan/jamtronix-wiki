# Alesis SR-16: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program ROM, 64 KB | main board; socketed on early units by a seller's claim (unverified) | 1.00 (the manual's example); 1.04 (its sign-on reads `VERSION 1.04`, at `0xC688`) | documented (1.00); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)); code (1.04) |
| V2 | Sample ROMs | main board, two of 512 KB | one set | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

No list of versions or dates from Alesis was found. Alesis never published an image.

## Interesting strings

From 1.04 ([R1](https://wiki.jamtronix.com/sr-16/sources/index.md#R1)); curated, not every string. Addresses are the image's own (CODE from 0, [J3](#J3)).
The display has two lines of 8 characters ([hardware P6](https://wiki.jamtronix.com/sr-16/hardware/index.md#P6)), so most texts are 8-character fields
run together (`STEP xx PATTyy` is two); sound names are 8 characters, some with an extra byte before them that is
not decoded.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x0003 | credit | *ALESIS* … (C)1990 | a maker's mark and copyright year near the start of the code |
| W2 | 0xC66C | version, credit | Alesis  SR-16 (C)199O AlesisVERSION 1.04 | the sign-on and version ([B1](#B1), [V1](#V1)); the year is written with a letter O |
| W3 | 0x5757 | test mode | TESTING RAM... ALL RAM OK, ERROR IN RAM, TESTING EPROM … LCD TEST, TAPE I/O TEST.., MIDI I/O TEST … OFFSET DAC | the factory self-test's messages ([K2](#K2)) |
| W4 | 0xEA11 | test mode | TestTone | the last sound name, very likely the self-test's test tone (inferred) ([K2](#K2)) |
| W5 | 0x377A | loader | UPDATE  EPROM, LOADING:PATT--, NOT SR16, TAPE TOOSLOW, TAPE TOOFAST, DATA MAYBE BAD | tape and dump load messages, among them "UPDATE EPROM", whose use is not traced ([U2](#U2), [J5](#J5)) |
| W6 | 0x3571 | status | STEP xx PATTyy, CANT REC, COPY TO PATTyy, LOADING MIDI.., SEND OUT MIDI? … MEMORY xx% … TAPE OUT CANCEL | the pattern, song and backup messages; `xx`, `yy`, `zz` and `aaa` are filled in |
| W7 | 0x5C7B | parameters | SOFT, MEDIUM, LOUD, FIXED1 … FIXED8 | 6-character choices: very likely the pads' dynamics settings (inferred) |
| W8 | 0x7FDD | parameters | MULTI, SINGLE, GROUP1, GROUP2 | 8-character choices; what they set is not traced |
| W9 | 0x8E05 | patterns | Rock 1 … Rock 7, HardRck1 … Techno 3, Reggae 1 … Polka, Latin 1 … Ballad 5 | the preset patterns' names; each is stored twice, after a byte that counts up from `@` |
| W10 | 0xCD20 | voices | HonstKik, Honst Rm, Stab Kik … TrshySnr … Backwrdz … HiCannon … FireCrkr, Impact | the drum sound names ([hardware K1](https://wiki.jamtronix.com/sr-16/hardware/index.md#K1)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a sign-on message; then the pattern and song selected at power-off come back | documented |
| B2 | the Start/Stop footswitch is read once to learn whether it is normally open or closed, so it must be plugged in and not pressed | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **PLAY + ERASE**, held for at least three seconds after switching on | clears memory and reinitialises every parameter; also the cure Alesis gives for a locked-up unit | yes: patterns, songs, drum sets | documented ([reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf)); reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/alesis-re-initialization-routines/)) |

| K2 | two panel keys (which two is not decoded) | a factory self-test, in order: RAM (each byte written and put back, so memory is kept), EPROM checksum, LCD, tape in and out, MIDI in and out (bytes sent and read back, so a cable from MIDI OUT to IN), DAC offset, test tone. Its messages start at `0x5757` | not by the RAM test | code; the keys and when they are read open ([Q2](#Q2)) |

Not at power-on but related: FILL in the Backup menu shows the version, and PATTERN/SONG + PLAY plays the demo (documented).
No test mode is documented; K2 is from the code only.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | The program is in ROM and no loader is documented, so an update is a chip change; a seller claims early units have the program socketed | no loader inferred; the socket unverified |
| U2 | 1.04 holds the message "UPDATE  EPROM" (`0x377A`) among the tape and MIDI load messages; what shows it, and whether anything is written, is not traced | code; its use open |
| U3 | Back up to tape or SysEx before opening the unit; a reinitialise clears memory | documented (K1) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The versions between 1.00 and 1.04, their dates and changes |
| Q2 | Which two keys start the self-test (K2), and whether they are read only at power-on |
| Q3 | What program the current production SR-16 runs, and on what board |
| Q4 | What "UPDATE  EPROM" is for (U2): a message for a tape or dump from a later version, or a loader |
| Q5 | The dump's byte layout and model byte ([midi-undocumented.md](https://wiki.jamtronix.com/sr-16/midi-undocumented/index.md#Q1)) |

## Ghidra quick start

All rows: code (our reading of the 1.04 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | 1.04, 65,536 bytes, SHA-256 in [sources.md](https://wiki.jamtronix.com/sr-16/sources/index.md#R1); load the file as it is, no unpacking |
| J2 | Language | `8051:BE:16:default` (built into Ghidra) |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF` = the file; EXTMEM (MOVX) `0x0000` DM3AG, `0x0200` LCD, `0x0300` key row out, `0x0400` key read, `0x8000`–`0xFFFF` battery RAM (from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), reported) |
| J4 | Entry points | reset `0x0000`; external interrupt 0 `0x0003`, timer 0 `0x000B`, external interrupt 1 `0x0013`, timer 1 `0x001B`, serial `0x0023` (MIDI) |
| J5 | Where to start | the serial interrupt (MIDI ring), the self-test messages at `0x5757`, "NOT SR16" (`0x3796`) for the dump receiver, "SEND OUT MIDI?" (`0x35D4`) for the sender. Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/sr-16/ghidra-labels.csv) |
| J6 | Traps | the code switches 8051 register banks inside the interrupt, and the dump loops do 16-bit pointer arithmetic that Ghidra decompiles as garbled `CONCAT11` chains: read them in the listing; MOVX addresses go in EXTMEM, not CODE |
