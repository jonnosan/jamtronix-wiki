# Akai X7000 and S700: boot and firmware

## Firmware images

One 16 KB EPROM holds the OS; the X7000 adds a mask-programmed keyboard processor (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)). X7000 1.2 and 1.6 and S700 1.6 and 2.1 were read
(their checksums match MAME's; sizes and SHA-256 in [sources.md](https://wiki.jamtronix.com/x7000/sources/index.md#firmware-builds-read)); the keyboard
processor's ROM was not, as no dump exists.

| ID | Model | Version | Size | Tag |
|---|---|---|---|---|
| V1 | X7000 | 1.2 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V2 | X7000 | 1.6 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V3 | X7000 | keyboard processor, µPD78C11 mask ROM 044 | 4 KB, inside the chip | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| V4 | S700 | 1.6, on a TMM27128 EPROM | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)) |
| V5 | S700 | 2.1 | 16 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

Later versions added crossfade looping (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)); which
version is not stated. No release dates are known.

## Interesting strings

From X7000 1.2 ([R1](https://wiki.jamtronix.com/x7000/sources/index.md#R1)); curated, not every string. Addresses are CPU addresses (the ROM runs at 0,
[J2](#J2)). Screen text is kept in 16-character fields, one display line each; a backslash in them very likely marks
where a digit or value is drawn (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x215F | version | ** Akai X7000 ** | the name shown at power-on ([B1](#B1)) |
| W2 | 0x3EFD | test mode | RAM test V1.2, Testing RAM, S\D-1 to -4 bad, D0 to 3  bad, D4 to 7  bad | the hidden sample-RAM test's prompt and results ([T2](#T2), [T4](#T4)) |
| W3 | 0x3F45 | debug | RDBC4, WABM4, LADR4, MODBY4, DSTOP5, RDBC5, WABM5, LADR5, MODBY5, RAMSK1 | six-character names each followed by a few bytes at the end of the ROM, very likely left-over assembler symbols (inferred) |
| W4 | 0xEDB | loader | S700 FORMAT 0.00 | a disk format label, the S700's (inferred) |
| W5 | 0x1CEB | errors | Bad data on disk, Disk not mounted, Verify error, Write protected, Recording done | the disk and sampling messages |
| W6 | 0x1D7B | menu | SET TO LOAD S\, SET TO LOAD P\\, LOADING S\: P\\, SET TO SAVE S\, … SET TO VRFY P\\, VRFYING S\: P\\, Verification OK | the disk load, save and verify prompts for samples (S) and programs (P) |
| W7 | 0x1C9B | parameters | Pressure sens= 0, TRIGG=, NOTE =, END =, LFO DELAY=, LFO DEPTH=, LFO SPEED=, LOOP =, FILTER =, … MASTER TUNE=+100 | the parameter pages |
| W8 | 0x1DBB | parameters | MIDI rcv ch  =, MIDI trans ch=, Multi program, Special mono, Prog change off, Pitch wheel  7 | the MIDI pages and modes ([midi-documented N5](https://wiki.jamtronix.com/x7000/midi-documented/index.md#N5)) |
| W9 | 0x2E12 | status | Receiving smpl \, Sending sample \ | a sample going in or out over MIDI |
| W10 | 0x745 | status | Crunching...... | a busy message; for what it is shown was not traced |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | power on: the display shows the model's name | documented |
| B2 | every program is set up with a sine-wave test tone across keys 24 to 99, cleared for a sample number when a sample is recorded or loaded into it | documented |
| B3 | the unit waits ready to load sample 1 from disk; MIDI is omni on, program P1 | documented |

## Hidden RAM test

Both models carry a sample-RAM test that the manuals do not mention. It is in the program, not a separate chip.

| ID | Item | X7000 1.2 | S700 1.6, 2.1 | Tag |
|---|---|---|---|---|
| T1 | Gate | six voices holding the notes 37, 39, 42, 44, 46 and 49 (a table at `0x0B9B`), checked by the routine at `0x3E41` | the Play Back button held (bit 4 of the panel port `0x4C00`), checked at `0x3BB1` | code; the X7000's "note per voice" reading inferred; the button's name reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| T2 | Prompt | "RAM test V1.2" | "RAM test ?" | code |
| T3 | Start | one key (internal code `0x1C`); any other key leaves | one key (internal code `0x13`); any other key leaves | code |
| T4 | Test | for each voice bank, writes the low byte of every address to `0x8000`–`0xFFFF` by a memory and an I/O cycle and reads both back; reports the bad nibble ("D0 to 3", "D4 to 7") or a bad bank; then the next bank, without end | as the X7000 | code; "without end" read from the loop, so power off to leave (inferred) |
| T5 | When it is checked | from one place in the program's state machine (X7000 `0x0C32`, S700 `0x0BB4`); which panel moment that is was not traced | as the X7000 | code (the call); open |

The six notes are the black keys of one octave and the next C# (37 = C#, 39 = D#, 42 = F#, 44 = G#, 46 = A#,
49 = C#), one per voice in order (inferred). X7000 1.6 has neither the prompt nor the check: the test was taken
out between 1.2 and 1.6 (code: absent by search; the note table is still at `0x0B9B`).

No other key held at power-on is documented, reported or found.

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace the EPROM; there is no loader. The keyboard processor's program can't be changed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)); inferred |

## Ghidra quick start

For your own session on your own copy of X7000 1.2 ([R1](https://wiki.jamtronix.com/x7000/sources/index.md#firmware-builds-read)); we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/x7000/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | X7000 1.2: 16,384 bytes, SHA-256 `4abd5a445769dd368b5bf2a63ddd78f63bc6a77b3d4d0d91e382a670b89f677d` ([R1](https://wiki.jamtronix.com/x7000/sources/index.md#firmware-builds-read)); the labels are 1.2's | code |
| J2 | Language | `z80:LE:16:default`, Ghidra's own, raw binary, base 0 | code |
| J3 | Memory blocks | ROM `0x0000`–`0x3FFF`; RAM with the six voice records at `0x6C40` (0x39 bytes each) and the SysEx settings near `0x60xx`; I/O: the key-CPU latch `0x4F00` and the LCD `0x4900` | code |
| J4 | Entry points | reset at `0x0000`; the RAM test runs from its only caller `0x0C32` to the gate `0x3E41` and on to `0x3E5F` ([the test](#hidden-ram-test)) | code |
| J5 | Where to start | the gate `0x3E41` with its note table `0x0B9B` (T1); the voice records `0x6C40`; the flag `0x60C0` that SysEx `05` and `06` set, which nothing reads | code |
| J6 | Traps | the Akai SysEx set is shared with the S700, and its handlers were located in S700 2.1, not in the X7000, so they are not labelled here. The key CPU only sends to the Z80 through `0x4F00`: nothing goes back, so keys can't be injected; the LCD at `0x4900` is never read by a SysEx command | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What changed between 1.2, 1.6 and 2.1, and whether the X7000 had a 2.x |
| Q2 | Whether the S700 and X7000 programs differ beyond the keyboard handling |
| Q3 | When the hidden RAM test's check runs (power-on or a play state), and which panel octave the six notes are |
