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
