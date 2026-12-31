# Yamaha QX5FD: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | a 64 KB mask ROM, Yamaha part XE724B0; its self-test names firmware V1.00 of 8 Jun 1988 | the MIDI implementation chart is version 1.0 of 1 Mar 1988 | code (the ROM); documented (the chart); reported (the part, from the dump's label) |

No image is linked here; Yamaha never published one. MAME has no QX5FD driver to name builds ([MAME's Yamaha folder](https://github.com/mamedev/mame/tree/master/src/mame/yamaha), 28 Dec 2026).

## Interesting strings

From the XE724B0 ROM, firmware V1.00 ([R1](https://wiki.jamtronix.com/qx5fd/sources/index.md#R1)); curated, not every string. Addresses are offsets in the
flat 64 KB image ([J3](#J3)): from `0x8000` up they are also run-time addresses; below `0x8000` (the paged half)
they are only offsets. Most texts follow the call that prints them in the code, so the byte before each is code.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x86BF | test mode, date, version | * TEST PROGRAM *1988.06.08 V1.00 | the self-test's banner, which dates the build ([B1](#B1), [J5](#J5)) |
| W2 | 0x88AE | test mode | 2> ROM, 3> RAM1, 4> RAM2, 5> BANK SELECT, 6> FIRQ, 7> IRQ, 8> FSK CLOCK, 10> LED, 11> SW.TEMPO … 24> SW.START, 25> DIAL, 26> MIDI, 27> FOOT SWITCH, 28> CLICK, 29> TAPE, 30> DISK | the self-test's steps: memory, interrupts, tape clock, LEDs, each panel key, the dial, the jacks and the drive ([J5](#J5)); which keys start it is open ([Q2](#Q2)) |
| W3 | 0x96BA | errors | * ERROR * Clock too fast, Out of sync, MIDI buffer over, MIDI data error, Memory full, TR1 not ready, Memory error, Illegal format, Invalid data, Disk full, Disk protected, Bad disk, Illegal changed, No disk, Undefined error | the error screens ([J5](#J5)) |
| W4 | 0x9853 | errors | * WARNING * Memory near full | the one warning |
| W5 | 0xD0FD | status | LM  NSEQ1, LM  NSEQ | the names in the sequence bulk dump's header ([file-formats K5](https://wiki.jamtronix.com/qx5fd/file-formats/index.md#K5), [midi-documented S1](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md#S1)) |
| W6 | 0x9C06 | status | * TRANSMIT *, * RECEIVE * | the bulk dump screens ([menu-map S34](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#S34), [S35](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#S35)) |
| W7 | 0xB07A | menu | * INSERT *, * DELETE *, * REPLACE *, * INCLUDE *, * CAN'T RECALL * | event-edit actions |
| W8 | 0x247B | menu | 1> COPY, 2> DELETE, 3> REMOVE, 4> SHIFT, 5> QUANTIZE, 6> TRANSPOSE, 7> VELOCITY, 8> GATE TIME, 9> CRESCENDO, 10> CREATE, 11> REVERSE | the measure-edit jobs ([menu-map S7](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#S7)) |
| W9 | 0x3303 | menu | 1> EXCHANGE, 2> COPY, 3> TR.DOWN, 4> CLEAR, 5> CUT, 6> INSERT, 7> EXTRACT, 8> CLOCK MOV, 9> THIN OUT, 10> SHIFT, 11> EXPAND, 12> RECALL | the track-edit jobs ([menu-map S17](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#S17)) |
| W10 | 0x52AE | menu | 1> BEAT/MEASURE, 2> CLICK, 3> REPEAT, 4> EDIT CONFIRM, 5> FOOT SWITCH, 6> LOCATE DELAY, 7> TRACK LABEL | the setup jobs ([menu-map S36](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#S36)) |
| W11 | 0x5605 | menu | 1> REMOTE IN, 2> REMOTE OUT, 3> ECHO, 4> DEVICE NUMBER; 1> INPUT ASSIGN, 2> OUTPUT ASSIGN, … 7> SYS.EXCLUSIVE | the MIDI 1 and MIDI 2 jobs |
| W12 | 0xAD3D | menu | CLOCK IN= Tape Midi Int, CLOCK OUT= | the clock page ([menu-map S4](https://wiki.jamtronix.com/qx5fd/menu-map/index.md#S4)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | No power-on key combination is described in the manual pages read; the code has one: at reset it reads the panel's key matrix and, on one of three patterns, runs a factory self-test (TEST PROGRAM V1.00, 1988.06.08) instead of the sequencer | documented (none described); code (the self-test) |
| B2 | At power-on every Setup, MIDI 1 and MIDI 2 setting returns to its default (the setup memory chart, p. 59); each disk file saves the setup with its tracks, and Load Setup restores it. The QX5 kept its settings through power-off and had four setup memories; the QX5FD has neither | documented ([QX5FD owner's manual](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 57–59; [QX5 owner's manual](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf)) |
| B3 | Whether the tracks and macros survive power-off is not stated in the pages read; the reset of the settings suggests that nothing is battery-backed | inferred |
| B4 | When a disk is in the drive at Load/Save, the unit reads its directory and shows NO DISK, NO DIRECTORY (unreadable or wrong format) or NO FILE | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No update route is documented and no updated version was found. Load/Save reads only song files; no job loads a program | documented (the jobs); the rest not known |
| U2 | Before any work on the unit, save every track and macro to disk or send them as a SysEx dump ([S1](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md#S1)) | inferred |

## Ghidra quick start

For your own session on your own copy of the program ROM ([R1](https://wiki.jamtronix.com/qx5fd/sources/index.md#firmware-builds-read)); we publish no
image. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/qx5fd/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 64 KB mask ROM XE724B0, firmware V1.00 of 8 Jun 1988: 65,536 bytes, SHA-256 `4fd133907fe236e586e579894623d077a17db8b388a52af0f5d221d81c5e2f73` ([R1](https://wiki.jamtronix.com/qx5fd/sources/index.md#firmware-builds-read)) | code |
| J2 | Language | `MC68HC11:BE:16:default`, the Ghidra-Rare HC11 module ([I11](https://wiki.jamtronix.com/qx5fd/index.md#I11)); Ghidra's own 6800 folder lacks the HC11, and the code is not 6301 code ([F6](https://wiki.jamtronix.com/qx5fd/index.md#F6)) | code |
| J3 | Memory blocks | the whole image flat at `0x0000`. Its top half is the fixed ROM and runs where it sits, `0x8000`–`0xFFFF`; its bottom half is paged in below `0x8000` through a bank register ([memory map](https://wiki.jamtronix.com/qx5fd/hardware/index.md#memory-map)), so labels below `0x8000` are offsets in the flat image, not run-time addresses: the paging window was not pinned | code |
| J4 | Entry points | the reset vector at `0xFFFE` gives `0x825E`; the reset path reads the key matrix at `0x82B7` and goes to the self-test gate `0x86DF` or on to the main loop `0x9513` ([B1](#B1)); the other vectors: `0xFFFC` (clock monitor) to `0xFAEF`, `0xFFF6` to an `RTI` at `0xD593`, `0xFFF2` to `0xD893` | code |
| J5 | Where to start | the self-test banner `0x86BE`, its gate `0x86DF` and the choice of three variants at `0x8726` (mode flags `0x5F20`, `0x5F21`); the service-menu texts from `0x8994` (`5> BANK SELECT` to `28> CLICK`) and the error texts `0x90DC`–`0x9874`; the LCD writers `0xB3ED`–`0xB408` (control `0x0201`, data `0x0204`); the routines that write the bank latch `0x0700`, `0xB5C4` (the most called), `0xB59E` and `0xB5E7`; MIDI out through the one-byte send `0x80DE`; in the paged half: the MIDI receive dispatch `0x6960`, the two Yamaha-ID checks `0x6C01` and `0x6E9B`, the SysEx builder `0x6233` and the clock sender `0x4FA0`. The run-time I/O is not in the labels: key matrix `0x0000`–`0x0002`, LCD and panel `0x0200`–`0x0206`, latches `0x0500` and `0x0700` (very probably the bank register), RAM about `0x2000`–`0x5FFF`, an external 6850-type ACIA for MIDI | code; inferred (the bank register) |
| J6 | Traps | the paged half's labels are flat-image offsets (J3); applying the run-time I/O addresses of J5 to the flat image lands on ROM bytes, not I/O; MIDI goes through the external ACIA, not the 68HC11's own serial port; which keys give the three self-test patterns needs the key-matrix map ([Q2](#Q2)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the mask ROM is socketed, and which EPROM would fit in its place |
| Q2 | Which panel keys give the three self-test patterns, and what each variant tests |
| Q3 | Whether there was more than one firmware version |
| Q4 | Whether the sequence memory is battery-backed |
