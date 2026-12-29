# Behringer DSP1000P: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | a socketed 28-pin EPROM on the front-panel board, labelled "DSP1000P REV 1.0a"; 32 KB | code; the socket observed |
| F2 | Distribution | **none** — there is no in-field update: no flash, no loader, no update file. A new program means burning a chip | code; inferred |
| F3 | Read as | the chip reads as a 27C256 (32 KB); read on a programmer as a 27C512 it gives two identical halves (the extra address line has nothing to drive) | code |
| F4 | On-chip format | plain 8051 code, **once data bits 3 and 4 are un-crossed** (the board swaps them; see [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md)); no checksum, header or compression | code |
| F5 | Layout | 8051 code `0x0000`–`0x6376`; **unused `0x6377`–`0x6B1B`** (1,957 bytes of `0x00`); DSP programs `0x6B1C`–`0x7FFF` | code |
| F6 | DSP programs | six effect programs of 258 three-byte words (774 bytes each), back to back up to `0x7FFF`, one per effect family, each loaded with its own coefficient table when the effect changes; plus three 64-word programs (at boot, between effects, and as a buffer during a dump receive). See [hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#dsp-programs) | code |

## Boot sequence

From power-on the reset handler sets the stack, clears RAM, starts the ~1 ms timer tick and the UART, boots the
DSP over the host port, then reads the front-panel keys **once** and acts on the exact code held [code]:

| ID | Held at power-on | Does | Tag |
|---|---|---|---|
| K1 | EFFECT + STORE (~2 s) | **factory reset**: rewrites all 100 presets from a default table in the EPROM, counting the numbers up on the display. Documented | documented; code |
| K2 | EFFECT alone | **shows "1.0"** on the display and holds it until the key is released — an **undocumented version display**; the manual describes no such thing. On our [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) it shows "2.0"; [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) shows ` 3.` then ` 03` at every power-on | code; measured 19 Dec 2026 (2.0); documented (VP303) |

The last step of the reset sequence is a **delay-memory test** [code]: the CPU loads the DSP's boot program, has
it write a test pattern into its delay RAM and read it back, and checks the result. If it doesn't match, the unit
stops for good showing **"rr"** on the two full digits — a fault display the manual does not mention. There is no
user-reachable test or service mode: the only other fixed display patterns are the version string and the
Mix-mode two-dash display. Normal running shows the current preset number [code].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none; the code cannot rewrite its own program (no flash, no writable program memory) | code; inferred |
| U2 | Settings vs program | the 1 KB I²C EEPROM holds presets and settings and is written in normal use; the **program** EPROM is read-only to the CPU | code |
| U3 | Custom firmware | by **replacing the EPROM**: no checksum gates the image, and a patched image need only be re-scrambled (D3/D4 exchanged) before burning; a 27C512 with the image in both 32 KB halves stands in for the 27C256. **Done**: [firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md), built in the 1,957 unused bytes (F5) and in zero words at the ends of the DSP programs, burned and tested on a unit; and [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md), a whole replacement program written from scratch, which the unit has run since 21 Dec 2026. **Native downloaded code is not possible** without added hardware — the CPU fetches code only from the EPROM, the serial EEPROM is not in the code space, the 256-byte RAM is not executable and there is no external RAM; a download-and-run scheme would have to be a bytecode interpreter built into a replacement image | code; measured 19 Dec 2026 (2.0); measured 21 Dec 2026 (VP303) |

## Ghidra quick start

For your own session on your own copy of REV 1.0a ([B2](https://wiki.jamtronix.com/dsp1000p/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsp1000p/ghidra-labels.csv) (16 routines, tables and DSP programs, and the EEPROM), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The EEPROM is not in the CPU's address
space: its one label is written `EEPROM::` and needs a block of that name (J3), or is skipped.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 32,768-byte REV 1.0a program ([B2](https://wiki.jamtronix.com/dsp1000p/sources/index.md#firmware-builds-read)): the first 32 KB of a 27C512 read ([B1](https://wiki.jamtronix.com/dsp1000p/sources/index.md#firmware-builds-read)), with data bits 3 and 4 swapped back in every byte ([the scramble](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#the-data-line-scramble)); no header, checksum or compression | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader (an 8032-class CPU) | code |
| J3 | Memory blocks | CODE `0x0000`–`0x7FFF`, the image: 8051 code to `0x6376`, unused to `0x6B1B`, then the TMS57002 programs to `0x7FFF` (data to the 8051). EXTMEM: the DSP host port `0x00`/`0x10`/`0x20` and the display latch `0x30`/`0x31`; INTMEM `0x00`–`0xFF`, the only RAM. For the EEPROM label, an uninitialised overlay block named `EEPROM`, `0x000`–`0x3FF` ([memory map](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the 8051 vectors: reset `0x0000` (stack at `0xD0`, timers, UART, the DSP, then the main loop); external 0 `0x0003`, the data wheel; Timer 0 `0x000B`, the ~1 ms display and key scan; the serial interrupt `0x0023`, MIDI, whose handler is `0x19CD` | code |
| J5 | Where to start | the MIDI interrupt `0x19CD`; the DSP host-port routines `0x1E4D` (write a word), `0x1E5B` (a burst), `0x1E9F` (read); the effect change `0x0607` and its program loaders `0x1FF6` and `0x2189`; the EEPROM routines `0x2E01` and `0x2E27`; the boot delay-memory test `0x193A`; the display font `0x1CCD`; the DSP programs from `0x6B1C` ([DSP programs](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#dsp-programs)) | code |
| J6 | Traps | straight off the chip the bytes are scrambled (D3 and D4 crossed): unscrambled, the reset code starts `MOV SP,#0xD0`; a 27C512 read gives the image twice; `0x6B1C` on is DSP microcode in three-byte words, not 8051 code, and the gap before it is zeros; every `MOVX` is I/O, never RAM (the firmware sets P2 = `0x80` to select it) | code |

## Open questions

- Whether the DSP applies its overflow-mode switches within their own instruction word, as the programs' LFOs
  need ([hardware.md](https://wiki.jamtronix.com/dsp1000p/hardware/index.md#what-the-dsp-programs-do)): to settle on a unit.
