# Roland JV-880: boot and firmware

## Firmware images

The program is in two parts: a mask ROM inside the CPU and an external ROM in a socket. Roland's service notes treat
them as a pair. Both were read for this folder; sizes and SHA-256s are in [sources.md](https://wiki.jamtronix.com/jv-880/sources/index.md).

| ID | Part | Where it lives | Versions | What it holds | Tag |
|---|---|---|---|---|---|
| V1 | internal ROM, 32 KB | inside the H8/532 (HD6435328, IC16), Roland R15199810 | one part number known | the vectors, a small multitasking kernel, the MIDI and SysEx engine, the panel and LCD drivers | documented (part); code (contents) |
| V2 | program ROM, 256 KB | a mask ROM in a 32-pin socket (IC17); the service part is a programmed 27C020 | 1.00, 1.01 | mostly data: patches, performances, demo songs, parameter tables, all the screen text; plus a few routines called from IC16 (the DT1 buffer helper at `0x2E800`) | documented (part); reported (versions: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)); code (contents) |
| V3 | wave ROMs | soldered mask ROMs | one set | the waves | documented |

The 1.01 IC17 carries its version in the test-mode banner, "VERSION 1.01 92/12/14" (code). Roland's service notes say a
revision may replace both the CPU and IC17 (documented).

## Interesting strings

From 1.01's IC17 ([R2](https://wiki.jamtronix.com/jv-880/sources/index.md#R2)); the internal ROM ([R1](https://wiki.jamtronix.com/jv-880/sources/index.md#R1)) holds no text. Curated, not every
string. Addresses are CPU addresses with the two ROMs loaded as in [J1](#J1), so IC17's byte `0x3F132` is at
`0x3F132`. Screens are two 24-character lines stored as one string; short label lists are fixed-width fields, ended by a
zero byte and preceded by a count byte (inferred).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x3F132 | version | ==< JV-880 TEST MODE >== VERSION 1.01 92/12/14 | the test mode's banner ([K1](#K1)) |
| W2 | 0x3F17C | test mode | 1.LCD TEST, 2.Memory TEST, 3.RAM-CARD TEST, 4.Expansion PCB TEST … 10.Memory Initialize, 11.EXIT TEST MODE | the eleven tests ([K1](#K1)) |
| W3 | 0x3F2C3 | test mode | CPU RAM:NG, RAM1:NG, RAM2:NG, WAVE:NG, PCM:NG, BATT: . V, Protect SW OFF, Insert Exp PCM, Exp:NG | the test results and prompts ([K1](#K1)) |
| W4 | 0x3F407 | test mode | OUT:MAIN L, OUT:MAIN R, OUT:SUB L, OUT:SUB R, OUT:Chorus, OUT:Reverb | the sound test's outputs ([K1](#K1)) |
| W5 | 0x39898 | version | SYNTHESIZER MODULE, Roland JV-880 | a two-line name screen, very likely the one at power-on (inferred) |
| W6 | 0x39802 | errors | Use M-256E only! | a data card of the wrong type (inferred); it sits between the "Roland JV-80D" and "Roland JV-80N" block names, which also head the preset data |
| W7 | 0x3E786 | menu | Util:Factory preset, Are you sure?, Turn protect off once? | the factory reset in Utility ([U3](#U3)) |
| W8 | 0x3E52E | menu | Util:Data card INT ~ CARD, Util:Bulk dump INT ~ MIDI, Util:Temporary dump PERFORMANCE … ALL | the card and dump pages (~ is the arrow) |
| W9 | 0x3F556 | errors | Internal RAM protect, Internal battery low, Data card not ready … MIDI:Check sum error, MIDI:Card write protect | the error messages, 24-character lines |
| W10 | 0x3F883 | algorithms | CHORUS1, CHORUS2, CHORUS3; ROOM1, ROOM2, STAGE1, STAGE2, HALL1, HALL2, DELAY, PAN-DLY | the chorus and reverb types, 7-character fields |
| W11 | 0x3D3E7 | parameters | System MIDI Control channel, Unit number, Rx switch Program change … Exclusive | the System MIDI pages |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | after power-on the outputs are muted for a few seconds by a protection circuit | documented |
| B2 | the reset vector at `0x0` (four bytes, `00 00 07 DA`) starts the CPU at `0x07DA` | code |
| B3 | the reset routine sets up the RAM control, ports, watchdog and interrupt priorities, sets the serial port to MIDI's 31,250 baud, clears work and external RAM, then creates the kernel's tasks | code |
| B4 | the program runs as tasks under a small preemptive kernel: `TRAPA #0x48` (handler `0x052E`) wakes a task, the others create tasks and signal; the scheduler is at `0x0617`; MIDI receive hands complete messages to a task this way | code |

### Power-on keys and hidden modes

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **EDIT + COMPARE** (TONE SWITCH 3) held at power-on | the test mode: the version and date, then eleven tests (LCD, memory, RAM card, expansion board, switches, LEDs and encoder, MIDI, sound, effects, memory initialisation, exit), chosen with the DATA dial or CURSOR | only test 10, which loads the factory presets | documented (service notes, D2); code (the menu text at `0x3F132`) |
| K2 | UTILITY, then ROM Play | the demo songs | no | documented |

Where the code checks the K1 keys was not found: the check runs in a task after the RAM set-up, not in the reset
routine (code; Q1).

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | **Replace the chips.** No loader over MIDI or card is documented, and the 1.01 receive code has no download command | documented (service parts); code |
| U2 | A revision may need the CPU as well as IC17, since the core program is in the CPU's mask ROM | documented |
| U3 | Back up user memory by bulk dump or a DATA card first: test 10, Factory Preset and chip changes may lose it | documented |

## Ghidra quick start

All rows: code (the 1.01 read), unless a row says otherwise.

| ID | Row | What it says |
|---|---|---|
| J1 | Image | the 1.01 pair: the internal ROM (32,768 bytes) and IC17 (262,144 bytes), SHA-256s in [sources.md](https://wiki.jamtronix.com/jv-880/sources/index.md). Build one CPU-space file: the internal ROM at `0x00000`, zeros to `0x0FFFF`, IC17's bytes `0x10000`–`0x3FFFF` at `0x10000`, then IC17's first 64 KB at `0x40000` (327,680 bytes in all) |
| J2 | Language | an H8/500 module ([c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500)), language `H8:BE:16:H8520Max`, compiler spec default; it may print "unknown register TPH" when it loads, which does no harm |
| J3 | Memory blocks | load the J1 file at `0x0`; add uninitialised blocks for external RAM `0xA0000`–`0xBFFFF`, battery RAM `0xC0000`–`0xD7FFF` and the card `0xE0000`–`0xF7FFF`; the peripherals sit in the zero gap at `0x0F000`–`0x0F405` and the on-chip registers at `0xFF80`–`0xFFFF` ([ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/jv-880/ghidra-labels.csv)) |
| J4 | Entry points | reset `0x07DA` from the four-byte vectors at `0x00`–`0xFF`; most other vectors go to a shared handler at `0x00E5`; the kernel's `TRAPA` handlers `0x052E`, `0x057B`, `0x0426`, `0x0283` |
| J5 | Where to start | MIDI parse loop `0x6AA5` and its status router `0x6B04`; SysEx header check `0x6EB3` (model compare `0x6ECD`); end-of-exclusive and checksum `0x6F5C`; DT1 sender `0x7111` and byte sender `0x71BE`; panel scan `0x3513`; LCD flush `0x3492`; scheduler `0x0617`; in IC17, the DT1 buffer helper `0x2E800` and the screen text from `0x3C000` |
| J6 | Traps | IC17's first 64 KB appears at `0x40000`, not `0x0` (J1). The H8/500 decoder accepts almost any bytes, so IC17's data disassembles into plausible code and false far calls (`0x40141`, `0x40505` are patch-name text); believe a region is code only with a real call site and clean flow. Operands like `@0x4BB6:16` in the MIDI and panel code are in data page `0x0A`, so the real address is `0xA4BB6`. Letting Ghidra create functions automatically crashed its constant-propagation analyser with this module; disassemble from the entry points instead |

## Open questions

| ID | Question |
|---|---|
| Q1 | Where in the code the test-mode keys (K1) are read, and how the expansion-board test identifies an SR-JV80 board |
| Q2 | What the 1.00 build changed against 1.01, and whether 1.01 needs a different CPU |
| Q3 | How the handler task turns an RQ1/DT1 address into a RAM or battery-RAM location (not traced byte by byte) |
