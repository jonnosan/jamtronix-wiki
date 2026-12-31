# Lexicon 300 (M300): boot and firmware

## Firmware images

All in `Lexicon M300 Firmware [see note].zip` (237,880 bytes, SHA-1 `27a4eb731dff91aea1231de3b3a5e28e05ee902b`) in the
Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection),
by its file listing (reported). 3.00 was read; the others were identified from their strings and start bytes (code).

| ID | Build | Where it lives | Image | Tag |
|---|---|---|---|---|
| V1 | main program 3.00 | ROMs U23 (low, `0x00000`) and U22 (high, `0x20000`), each a whole byte-wide bank, not the even and odd halves of a 16-bit program; U23 carries `Copyright 1990 Lexicon` and U22 `Model 300 V3.00` | `M300_U22_300.bin`, `M300_U23_300.bin`, 131,072 bytes each ([B1](https://wiki.jamtronix.com/m300/sources/index.md#firmware-builds-read)) | reported (the files); code (the layout) |
| V2 | main program 3.5L | ROMs U22 and U23 | `M300_U22_35L.bin`, `M300_U23_35L.bin`, 131,072 bytes each; by the note, for switching a unit already on 3.50 to LARC operation | reported |
| V3 | front panel 1.00 | the front-panel controller, an 8051-family chip with an external ROM: the image starts with an 8051 long jump, then sets the 8051's timers | `M300FPC_100.bin`, 16,384 bytes | reported (the file); code (the CPU) |
| V4 | front panel 2.01 | as V3; carries a 1989 Lexicon copyright and "Front Panel Code Version 2.01" | `M300FPC_201.bin`, 16,384 bytes | reported (the file); code (the strings) |
| V5 | main program 3.50 | ROMs and a custom GAL | not in the zip | reported (that it exists) |

The note says 3.5 added dual-machine operation with new audio configurations, a second LFO, a version of the 224XL
Rich Plate, six split algorithms and fixes (reported); the V3.0 manual already describes Dual Mono and Cascade setups,
Rich Plate and six split algorithms (documented), so the note's list may describe the step from 2.x (inferred).

## Interesting strings

From main program 3.00, U23 then U22 joined ([B3](https://wiki.jamtronix.com/m300/sources/index.md#firmware-builds-read)); curated, not every string.
Addresses are in the joined image at base 0 ([J1](#J1)), so `0x20000` and up is U22. W11 is from the front-panel
image 2.01 ([B7](https://wiki.jamtronix.com/m300/sources/index.md#firmware-builds-read)), at its own offsets. Most texts are C strings, many of them
`printf` formats; the source file names show the program was written in C.

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x3F058 | version | Model 300 V3.00 | the version text at the end of U22 ([V1](#V1), [J5](#J5)) |
| W2 | 0x054AD | credit | Copyright 1990 Lexicon IncV#X1.20 | the copyright in U23 ([V1](#V1)); the bytes just before it decode as Z80 instructions, so this may be the program behind the `z80code` label ([J6](#J6)), version X1.20 (inferred) |
| W3 | 0x2D8D0 | debug | REGISTERS, DOWNLOAD, RESET, REBOOT, POKE, PEEK, DEBUG>, Breakpoint, User Break at 0x%05.5X, FILL START END VALUE, awaiting .bin, boot @0x%X | the serial debug monitor's commands and prompt ([debug monitor](#debug-monitor)) |
| W4 | 0x2D86A | debug | Reset, Bus Error, Illegal Adr, Illegal Inst, Div by 0, TRAPV, Priv Error, Trace, A line, F line, Exception %03.3X @ 0x%05.5X | the 68000 exceptions the monitor names |
| W5 | 0x2D3EB | debug | ACTIVE, RUNQ, PEND, SLEEP, pri=%3.3d, stk=%5.5d, HEAP: %d bytes in %d fragments | a task list with priorities and stacks, and a heap report: the program runs on a small multitasking kernel (inferred) |
| W6 | 0x2D468 | debug | Error @ line %d of `%s', fifo.c, paramtask.c, setup.c, effect.c, systask.c, panel_in_task.c, ui_input.c, levels.c, flange.c … | an error report naming the source file and line, and the file names it is given ([J5](#J5)) |
| W7 | 0x2D6C3 | loader | tsd_load z80code, sd_command, sd_ld data, utb_load, utb_load_slave, utb_chga_coef, utb_clrmem, utb_load_chorus … | the names of the commands that load and drive the DSP engines ([K7](https://wiki.jamtronix.com/m300/hardware/index.md#K7)) |
| W8 | 0x2DD5C | errors | 300 FATAL ERROR, ! ILLEGAL CONFIG !, ! ILLEGAL EFFECT !, ! EMPTY REGISTER !, SETUP LOAD CANCELED, BAD/NO DIGITAL INPUT, Check Din Connector! | fatal and display errors, the digital-input check among them |
| W9 | 0x323B8 | errors | MIDI SysEx Error:   Too Busy To Get Data, … Resend Message, … Invalid Message, Automation Error:   Event/Param Ignored | what the display shows when a SysEx message or an automation event can't be taken |
| W10 | 0x2F525 | menu | Purge Tools: FACTORY, SETUP EFX MIDI TCODE, !!Purges User Data!! | the Purge Tools page and its warning ([TC1](https://wiki.jamtronix.com/m300/menu-map/index.md#TC1)) |
| W11 | 0x0035, 0x012D, 0x2022 | credit, version, errors | (c) Copyright 1989, Lexicon, Inc.; LEXICON 300 DIGITAL EFFECTS SYSTEM … Front Panel Code … Version 2.01; EXTERNAL DATA MEMORY ERROR | the front-panel controller's copyright, its start-up text and a RAM error ([V4](#V4)) |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | at power-on the unit returns to its last state | documented (300L manual) |
| B2 | as shipped, it starts in analog input at 48 kHz with setup preset 101 Large Hall | documented |
| B3 | in a brown-out it freezes, then resets as at power-on when the voltage returns | documented |
| B4 | the reset vector at `0x00000` (U23) starts a stub at `0x00008` that masks interrupts and sets the stack to `0x8000`; the main entry is at `0x20008` in U22. The ROM seen at address 0 only at reset, then swapped for RAM, is the usual 68000 pattern and fits the GAL's job | code; inferred (the swap) |

### Power-on keys

None documented in the owner's manuals read, and none found in the code this pass.

### Debug monitor

3.00 holds a serial **`DEBUG>` monitor**: a prompt, breakpoints set and cleared at an address, a download command, a
reboot and a boot-at-address command, and messages for 68000 exceptions with 20-bit addresses (code). What starts it
and which port it talks on are not known; the DE-9 COMM port, reserved on the 300 (documented), is the likeliest
(inferred). Purge and clear functions in the code (FACTORY purge, CLEAR SETUP, EFX and MIDI, loading the factory and
demo registers) match the documented Purge Tools ([TC1](https://wiki.jamtronix.com/m300/menu-map/index.md#TC1)).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | Lexicon sold upgrade kits to 3.5; they ran out long ago | reported (the collection's note) |
| U2 | copying the ROMs is not enough for 3.5: a custom GAL logic chip is also needed | reported (the collection's note) |
| U3 | a custom build would go into the U22 and U23 sockets in place of Lexicon's ROMs, the GAL kept; the image has no MIDI loader and no checksum or signature on the ROMs, and the DSP programs it downloads ([K7](https://wiki.jamtronix.com/m300/hardware/index.md#K7)) are part of it | inferred; code (no loader, no check) |
| U4 | back up the registers first with Control mode's DUMP, All Registers | documented |

## Ghidra quick start

For your own session on your own copy of 3.00 ([B1](https://wiki.jamtronix.com/m300/sources/index.md#firmware-builds-read)); we publish no image. The
labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/m300/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | join the two ROMs end to end, U23 first: `M300_U23_300.bin` then `M300_U22_300.bin`, 262,144 bytes. No interleave ([V1](#V1)) | code |
| J2 | Language | `68000:BE:32:default`, raw binary loader, base 0. The CPU is a 68008 (8-bit bus, 1 MB address space); Ghidra's 68000 decodes it. About 1,330 functions come out of auto-analysis | code |
| J3 | Memory blocks | the joined image at `0x00000`–`0x3FFFF` (U23 low, U22 high); add RAM for the low addresses the code uses after boot (MIDI receive state at `0x3138`–`0x3144`, the DSP command registers near `0x3D3A`, the stack below `0x8000`) and from `0x50000` (data tables) | code; inferred (the blocks) |
| J4 | Entry points | the reset vector at `0x00000`; the stub at `0x00008`; the main entry `0x20008` | code |
| J5 | Where to start | the MIDI receiver `0x170BE`, its SysEx end at `0x1720A` and the manufacturer dispatch `0x1780C`; the DSP control routine `0x1E924` and the loader's names near `0x2D6C3`; the version text at `0x3F058`; the source file names (`paramtask.c`, `effect.c`, `panel_in_task.c`) and the `DEBUG>` strings name the rest | code |
| J6 | Traps | low addresses are ROM at reset and RAM later, so the RAM addresses in J3 overlap the U23 bank in the listing; read a reference below `0x8000` as RAM unless it is in the reset path. A label `z80code` in the image is unexplained | code; inferred (the overlap) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The 68008 part and the DSP parts, from the 300 or 300L service manual |
| Q2 | What the GAL decodes, and why 3.5 needs a new one |
| Q4 | Whether a power-on key opens diagnostics or shows the versions |
| Q5 | What starts the `DEBUG>` monitor and which port it uses |
| Q6 | The DSP engines' program and coefficient format |
