# Novation Drum Station: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Program | one 32 KB ROM (`u15`) for the CPU | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)); code |
| B2 | Samples | one 512 KB ROM (`u28`). The DSP's own program is at its start ([sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md), B1-B3) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/novation/drumsta.cpp)) |
| B3 | Versions | MAME's set is labelled **v1.2** (both ROMs). The final production version is **1.3** (documented). The 1.3 sample ROM is byte-identical to MAME's v1.2 one; only the program changed, by **six bytes** (measured + code, 20 Dec 2026, one unit; see below); the V2 model shipped with 1.3, which fixed a polyphony bug that glitched some sampled sounds (reported, [polynominal.com](https://polynominal.com/novation-drum-station-v2/index.html)) | reported; documented; code |
| B4 | Distribution | none: Novation never issued firmware files; an upgrade meant a new chip from the dealer | documented |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| S1 | At power-on the unit starts in Program mode on the last program used | documented |
| S2 | Start-up (`0x0EC0`) sets the stack, clears RAM, initialises the ports, timers and UART, then at `0x0F7C` tests **AUDITION** (CPU port 2): if it is held, it takes a special branch (`0x0F85`) that writes the version-tracking bytes (below). The manual describes holding **AUDITION at power-on** as showing the OS version on the display. On one 1.3 unit, one try, no version was shown: it started on the last program [measured 20 Dec 2026]. | code (20 Dec 2026); documented; measured 20 Dec 2026 |
| S3 | The DSP loads its program from the sample ROM by itself ([sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md)) | inferred (emulated, 25 Dec 2026) |
| S4 | No other power-on key test is in the reset path; AUDITION is the only key wired to a CPU port pin, so no other boot combo is possible before the UI starts. A **service / test mode was looked for and not found**: the SysEx handler accepts only the two dump shapes, the key decoder dispatches one key at a time (no multi-key combo), and the main loop is a **round-robin task scheduler** whose index is only ever cleared at boot and stepped forward — never loaded with a chosen value — so no key can divert it to a hidden task | code (20 Dec 2026) |

## Firmware update

Not possible in the field: the firmware is in ROM, not flash, and the manual says so (documented). Replacing the
program ROM is the only route (1.2 → 1.3 needs the program only; the sample ROMs are identical). Both ROMs are
socketed EPROMs on the 1.3 unit we opened (measured 20 Dec 2026). A custom firmware would be a new 32 KB program image: the
boot path shows no image checksum or signature, and a rebuilt image runs: see [firmware 1.4](https://wiki.jamtronix.com/drum-station/firmware-1.4p2/index.md)
(measured 25 Dec 2026).

## Difference 1.2 → 1.3 (six bytes, code)

The 1.3 program differs from MAME's v1.2 `u15` in exactly six bytes; nothing moved, both end at `0x7FD8`, and the
sample ROM is unchanged. What each byte is was read from the disassembly:

| ID | Offset(s) | 1.2 → 1.3 | What it is | Tag |
|---|---|---|---|---|
| X1 | `0x00DA`, `0x00E5`, `0x00EF` | `1C` → `19` (28 → 25) | one entry in each of three per-voice parameter sub-tables in low ROM (the sub-tables start at the pointer bytes at `0x00F0`) | code; inferred (the parameter's exact meaning) |
| X2 | `0x0F89`, `0x0F8E` | `0C` → `0D` (12 → 13) | the immediate written on the **AUDITION power-on branch** (`0x0F85`) into the variables that otherwise hold the current program number; it tracks the version number | code; inferred (that this is the version shown) |
| X3 | `0x3677` | `FF` → `FE` (bit 0 cleared) | the immediate in a `mov (xp), imm` that writes a **per-voice state byte** in the voice-allocation code | code |

The V2's polyphony fix is **X1 and X3** — the per-voice parameter and the voice-state marker; **X2** is the
version number (cosmetic). The sample ROM did not change, so the fix is entirely in these program bytes (code;
inferred which byte does what).

## Ghidra quick start

For your own session on your own copy of the 1.3 program ROM ([R3](https://wiki.jamtronix.com/drum-station/sources/index.md#firmware-builds-read)). The labels file
is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/drum-station/ghidra-labels.csv) (15 routines, tables, RAM and I/O addresses), for
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Ghidra has no MN1880 language, so the
file is for whatever disassembler you use; its program-space addresses are bare, and its data-space ones are written
`DATA::`.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 32,768-byte 1.3 program ROM ([R3](https://wiki.jamtronix.com/drum-station/sources/index.md#firmware-builds-read)), a flat image of program space `0x0000`–`0x7FFF`, no container; MAME's v1.2 `u15` ([R1](https://wiki.jamtronix.com/drum-station/sources/index.md#firmware-builds-read)) differs in six bytes ([1.2 → 1.3](#difference-12--13-six-bytes-code)) and the addresses hold for both | code |
| J2 | Language | none: neither Ghidra nor Ghidra-Rare has the Panasonic MN1880. Use [MAME's MN1880 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/mn1880) (in `unidasm`) as an MN1880023 with the MMU off, fetching big-endian; it decodes linearly, so seed a recursive pass from the vectors and the table at `0x0493` | code |
| J3 | Memory blocks | program space: the ROM, `0x0000`–`0x7FFF`, nothing else. Data space, separate: registers `0x00`–`0x5F`, RAM to `0x037F`, the DSP's IDMA latches `0x8000`/`0x8800`, the control latch `0x9000`, row select `0x9800`, LEDs `0xA000`, segments `0xA800`, the EEPROM `0xB000`–`0xB7FF`, `0xB800` ([memory map](https://wiki.jamtronix.com/drum-station/hardware/index.md#memory-map)) | code; reported (the I/O, as MAME maps it) |
| J4 | Entry points | the vector table `0x0000`–`0x003F`, big-endian words, two CPU contexts: reset → `0x0EC0`; level *n* at `0x0004` + 2*n* (the second context at +`0x20`); MIDI receive is level 9, vector `0x0016` → `0x3252` | code |
| J5 | Where to start | the start-up `0x0EC0` and its AUDITION test at `0x0F7C`; the scheduler `0x2F60` and its task table `0x0493`; the MIDI receive interrupt `0x3252`, the parser `0x3289` and its status dispatch `0x2FAA`; the send routine `0x584C` and the dumps `0x58B5`/`0x585C`; the display `0x0DB3`; the key scan `0x4F84`; the factory programs from `0x5A02` | code |
| J6 | Traps | big-endian, branch operands included: read little-endian, the absolute targets land above the ROM; the task table is the only way to most of the UI code, so a sweep from the vectors alone finds little; the DSP's program is in the sample ROM, not here ([sound-chip.md](https://wiki.jamtronix.com/drum-station/sound-chip/index.md)) | code |

## Open questions

| ID | Question |
|---|---|
| Q2 | Any power-on key combination or SysEx that reaches a test/initialise mode (nothing in the reset path; a jump table is unfollowed) |
| Q3 | Are the ROMs socketed EPROMs on every version (seen on one 1.3 unit)? |
| Q4 | The exact per-voice parameter that X1 lowers from 28 to 25 |
