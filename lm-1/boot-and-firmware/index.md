# Linn LM-1: boot and firmware

## Firmware images

| ID | Version | Goes with | Tag |
|---|---|---|---|
| V1 | 1.1 | LM-1 version 1 | documented |
| V2 | 2.1 | version 2 | documented |
| V3 | 3.1 | version 3 | documented |

Three 2716 EPROMs, 6,144 bytes in all. Only 3.1 was found, and it is disassembled; its hash is in [sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md#R1). The program is
sold as a part, and the three versions follow the three boards (documented).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | a power-fail circuit holds the Z80 in reset and locks the RAM until the supply is up: on at about 100 V AC, off at about 90 | documented |
| B2 | v3.1 sets its stack to `0xA07C`, waits in a short delay loop, then calls its set-up code at `0x812D`, in the `0x8000` copy of the program ([A1](https://wiki.jamtronix.com/lm-1/hardware/index.md#A1)) | code |
| B3 | the set-up code looks for the byte `0x5A` at `0xA035`; when it is missing it calls a routine that, by its place here, starts the pattern memory afresh, then writes `0x5A` there | code; the routine's job inferred |
| B4 | it clears the sequencer status at `0xA001` and the pattern number at `0xA002`, so pattern 00 comes up | code; reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Patches.h)) for the two bytes |
| B5 | pattern 00 is shown; chain 1 and 1/16 auto-correct are selected | documented |
| B6 | from here on the program runs in the `0x8000` copy: of the 96 routines Ghidra finds, all but the reset are at `0x8xxx` or `0x9xxx` | code |

No key held at power-on is documented. The service test is reached from the panel:

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | CHAIN ON-OFF, then hold RECORD and press LAST ENTRY | **memory test**: the display blinks the number of a bad RAM chip (1–16), or stays still if all are good. What it does to stored patterns is not stated | documented (service manual) |

The test's routine has not been picked out in the code.

## Firmware update

New EPROMs; there is no other way in (documented). Drum sounds are changed the same way: the maker sold replacement chips and would make
them from an owner's tape. All but the hi-hat can be changed (documented).

## Ghidra quick start

All rows: code (our reading of the v3.1 image), unless a row says otherwise.

| ID | Row | Value |
|---|---|---|
| J1 | Image | v3.1, 6,144 bytes: the three 2716s in one file ([sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md#R1)) |
| J2 | Language | `z80:LE:16:default` (built into Ghidra), base `0x0000` |
| J3 | Memory blocks | the image at `0x0000`–`0x17FF` **and again at `0x8000`–`0x97FF`** (a byte-mapped block in Ghidra works); RAM from `0xA000`; the I/O bytes `0xD800`–`0xD80F` as a volatile block ([hardware.md](https://wiki.jamtronix.com/lm-1/hardware/index.md#memory-map)). Loaded at `0x0000` alone, very little disassembles: the reset's first call already goes to `0x812D` |
| J4 | Entry points | reset `0x0000` only. There is no `IM`, `RETI` or `RETN` instruction, and `0x0038` falls in the middle of an instruction of the start-up code, so the program seems not to use interrupts (inferred) |
| J5 | Where to start | the set-up at `0x812D`; the output refresh at `0x82C8`, called from about two dozen places, which copies `0xA016` to `0xD802` and another RAM byte to `0xD80F`; the display refresh at `0x85CE`; the sequencer's pattern start at `0x8BD5` (reported: [joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Patches.ino), checked in the image). Labels: [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/lm-1/ghidra-labels.csv) |
| J6 | Traps | there are no `IN` or `OUT` instructions: all I/O is the memory at `0xD800`–`0xD80F`, so mark those bytes volatile; don't seed the restart vectors as code: `0x0000`–`0x0038` is one run of start-up code; addresses here are for v3.1, and [joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h) warns that other versions may differ (reported) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Versions 1.1 and 2.1: no dump was found |
| Q2 | Whether 3.1 runs on version 2 boards |
| Q3 | Where in the code the memory test is, and whether it leaves stored patterns as they were |
| Q4 | Why the program runs from the `0x8000` copy: how the board decodes the address lines is not checked against the schematics |
