# Alesis MidiVerb 4: boot and firmware

From the 1.04 program EPROM image ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)) and Alesis's
[reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf). Nothing was tried on a unit.

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | one 64 KB external EPROM (27C512 class), the CPU's whole code space `0x0000`–`0xFFFF` | 1.04 read; a 1.03 image is held in the same archive, not read; 1.03 is the SysEx document's version (March 1995) | code (1.04, the size); inferred (the EPROM type); documented (1.03) |
| V2 | Effects microcode | inside the program; the CPU writes the M4 through the chip's window at `0x9000`–`0x900E` | — | code (the writes); inferred (that they carry the microcode) |

No list of versions and no image from Alesis was found.

### Image format

| ID | Item | Value | Tag |
|---|---|---|---|
| W1 | Container | none: a flat 64 KB image, CPU address = file offset | code |
| W2 | Layout | reset and interrupt vectors from `0x0000`; power-on init and the main loop at `0x0124`; effect, parameter, page-layout and algorithm-name tables at `0x3000`–`0xAB06`, with the program-name table from `0xDD69`; application code (display, MIDI, panel, tests) from `0xAB07` | code |
| W3 | Checksum | a 16-bit additive byte sum in the last two bytes, `0xFFFE`–`0xFFFF` (`CE F4` in 1.04), compared by the power-on ROM test; no signature | code |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | The display shows the Alesis MidiVerb 4 name briefly, then the last selected program and bank | documented |
| B2 | Reset jumps (`LJMP`) to `0x0124`: the init sets the timer modes (`TMOD` `0x21`), the on-chip UART to mode 1 for MIDI and the interrupt enables (`IE` `0x92`) | code |
| B3 | The init reads the panel and, at `0x0166`–`0x0187`, branches to one of the two test paths when the test buttons are held ([K2](#K2)); otherwise it goes on to the main loop | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | **PROG + D** held while switching on | reinitialises: Utility settings to defaults, Preset 01 recalled | yes: the 128 user programs | documented |
| K2 | **two buttons** held while switching on; which two is not pinned (the code's scan bits are known, their mapping to the printed buttons not fully) | the automatic test suite (`0xF767`) or the interactive **TEST MENU** of seven tests (`0xF781`), stepped with the encoder | none found; test 7 writes the effects chip's whole memory | code |

Not at power-on: **PROG + EDIT** shows the software version briefly; **PROG + UTIL** toggles bypass (documented).

### The test menu

| ID | Test | What it does | Tag |
|---|---|---|---|
| T1 | ROM | sums the image and compares with `0xFFFE`–`0xFFFF`; read only | code |
| T2 | RAM | walks the SRAM `0x2000`–`0x3FFF`, writing each byte's complement and restoring it | code |
| T3 | LED | the LEDs | code |
| T4 | LCD | the display | code |
| T5 | Switch and encoder | names each button as it is pressed and follows the encoder; read only | code |
| T6 | MIDI In and Out | sends `0x55` and expects it back: needs a cable from MIDI Out to MIDI In | code |
| T7 | DSP RAM | writes every address of the effects chip through `0x900A`–`0x900E` | code |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No loader: the SysEx dispatch has no firmware-write or loader command and nothing else writes the program, which is in an EPROM; an update is a chip change | code |
| U2 | Back up the user bank with Send MIDI Sysex: All before opening the unit or reinitialising | documented |
| U3 | A new image needs only its additive checksum at `0xFFFE`–`0xFFFF` right to pass the ROM test ([W3](#W3)) | code |

## Ghidra quick start

For your own session on your own copy of 1.04 ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/midiverb-4/ghidra-labels.csv) (33 routines, tables, RAM and I/O addresses; all 33 import once the J3 blocks
exist), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). Besides code addresses it
names two other spaces: `EXTMEM::` (the external data space) and `INTMEM::` (the 8051's internal RAM).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 65,536-byte program EPROM, 1.04 ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)); a flat image, loaded as it is, no unpacking or container | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader; the 8031 runs its code from this flat 64 KB. Auto-analysis on | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`, the image. In the external data space, each a block of its own: SRAM `0x2000`–`0x3FFF`, the LCD `0x8000`–`0x8001`, the effects chip `0x9000`–`0x900E`. Internal RAM holds the debounced panel bits at `0x20`–`0x24` | code |
| J4 | Entry points | reset `0x0000` (`LJMP 0x0124`), then the 8051's interrupt vectors: Timer 0 at `0x000B` (the encoder's quadrature and MIDI clock timing), the UART at `0x0023` (MIDI in and out); init and the main loop at `0x0124` | code |
| J5 | Where to start | the MIDI receiver `0xB5D0`; system messages and SysEx `0xB89D`; the Identity Reply `0xBAF8`; the request dispatch `0xBBB0` with its handlers `0xBC41`, `0xBCAB`, `0xBCD8`, and the store jump table `0xBA60`; the tests `0xF767` and `0xF781`; the display driver `0xAC37`; the panel scan `0x02B2`; the tables at `0x3000`–`0xAB06` | code |
| J6 | Traps | the panel is not memory-mapped: it is scanned on ports P1 and P3 into internal RAM `0x20`–`0x24`, so there is no panel address to look for; the LCD and the effects chip are in the external data space (`MOVX`, with P2 the high byte), not code space; data tables sit between code blocks, so start from the entry points rather than a linear sweep | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the program EPROM is socketed, and which versions besides 1.03 and 1.04 are in the field |
| Q2 | Which two printed buttons open the test menu, and which choice picks the automatic suite |
| Q3 | Whether the M4 microcode is fixed per configuration in the program or built from parts |
