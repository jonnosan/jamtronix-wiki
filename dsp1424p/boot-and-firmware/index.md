# Behringer Ultramizer Pro DSP1424P: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM | a 32 KB Holtek HT27C256 holding all the 80C32's code; data bits 3 and 4 are crossed on the board, as on the DSP1000P and DSP1124P, so the bytes on the chip are scrambled | 1.3 ([B1](https://wiki.jamtronix.com/dsp1424p/sources/index.md#firmware-builds-read)) | code (the scramble); reported (the chip and label, the dump's notes) |
| V2 | Relatives | the dump's notes say the program EPROMs of the DSP1x24P boxes can be swapped between them, apart from some panel LEDs and the DSP memory chips fitted; the DSP1424P's own model byte (`05`) is in its code | — | reported (the dump's notes); code (the model byte) |

Behringer published no image. The board photo with the dump shows the EPROM in a socket (reported).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the 8051 vector at `0x0000` jumps to `0x1A29`, which sets the stack to `0xD7`, selects the I/O page (P2 = `0x80`), writes `0x7F` to `0x8020`, clears internal RAM and calls the set-up routines before the main loop at `0x04AD` | code |
| B4 | the DSP is checked: a short test program is loaded and must answer `A5 5A`; if it does not, the unit stops there (`0x1A22`) | code |
| B5 | the two power-on key holds are checked ([below](#power-on-keys)), then the settings and the last preset are read | code |
| B2 | the last preset is recalled; a new preset takes effect about a second after it is chosen, marked by a dot in the display | documented |
| B3 | store enable turns itself off at power-off | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | MAX. OUT LEVEL + PRESET | **factory reset**: all 1,024 bytes of the preset memory are rewritten from a table in the EPROM (`0x00AD`–`0x04AC`), presets and settings alike. The manual has a section on it (1.3.3), not legible in the copies read | **yes: every preset and setting** | documented (that it exists); code (the keys; not tried on a unit) |
| K2 | MAX. OUT LEVEL alone | **shows `1.3`**, the firmware version, until the key is released: an undocumented version display, as on the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md) | no | code (not tried on a unit) |

These are the only two key codes the start-up code compares (code). No engineering, test or service mode was found
(looked for, not proven absent).

## Interesting strings

The image holds **no ASCII text**: the unit has only an LED display. The one run of bytes that reads as text in a
strings scan is a table:

| ID | Address | Kind | Text | What it is | Tag |
|---|---|---|---|---|---|
| S1 | `0x7C00`–`0x7CFF` | table, 256 bytes | `@@@@@@AAAAAABBBB` … `}}}~~~` | rises steadily from `0x40` to `0x7F` in 64 steps: a lookup that maps a byte to one of 64 steps, most likely a level curve, not text | code; its use inferred |
| S2 | `0x1254` | immediates | `AllOK` | the marker at the end of a whole-unit dump ([X4](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#X4)), built from five `MOV` instructions, not stored as a string | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update procedure or loader exists: the 80C32 fetches its program only from the EPROM and nothing writes it; the dump carries presets, not code | documented (none described); code (none possible) |
| U2 | a new program goes in as a replacement EPROM, scrambled the same way; no checksum of the program was found | code; inferred (that none is checked) |
| U3 | back up with a bulk dump first, from the `d` page or by SysEx `4F` ([X4](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#X4)) | documented; code |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsp1424p/ghidra-labels.csv) (54 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | 1.3, 32,768 bytes ([B1](https://wiki.jamtronix.com/dsp1424p/sources/index.md#B1)), with data bits 3 and 4 of every byte swapped first ([V1](#V1)) | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary | code |
| J3 | Memory blocks | the swapped image at CODE `0x0000`; EXTMEM `0x8000`–`0x80FF`, uninitialised ([memory map](https://wiki.jamtronix.com/dsp1424p/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000`, on to `0x1A29`; serial `0x573D`, timer 0 `0x18FC`, external interrupt 0 `0x19E0` | code |
| J5 | Where to start | the MIDI receive `0x573D`, the dispatch `0x0D4B`, the controller table `0x0DD3` and the SysEx handler `0x0F1E` | code |
| J6 | Traps | the raw image disassembles into plausible nonsense: check that reset reads `LJMP 0x1A29` before going on. External interrupt 1 and timer 1 lead to an endless loop at `0x1A1A`, which is not the main loop | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the DSP's two programs and their coefficient tables do, word by word ([where they are](https://wiki.jamtronix.com/dsp1424p/hardware/index.md#the-dsp-port)) |
| Q2 | Whether the power-on keys work on a unit as the code says (untried) |
