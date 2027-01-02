# Behringer Feedback Destroyer Pro DSP1124P: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM | a 32 KB 27C256 read through the controller's program fetch only; data bits 3 and 4 are crossed on the board, as on the DSP1000P, so the bytes on the chip are scrambled; whether it is socketed is not known | 1.4 ([B1](https://wiki.jamtronix.com/dsp1124p/sources/index.md#firmware-builds-read)) | code; the socket not seen |
| V2 | The 27C512 copy | the collection's second image, `DSP1124_V14_27C512.bin`, is the same 32 KB twice: the 27C256 read as a 27C512 | 1.4 ([B2](https://wiki.jamtronix.com/dsp1124p/sources/index.md#firmware-builds-read)) | code |
| V3 | Relatives | the DSP1000P's program EPROM is socketed and scrambled the same way; the later DSP1024P and DSP1224P carry the program twice on a chip of double size | — | code (DSP1000P, [V1](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md)); reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html), the later pair) |

Behringer's product page offers no firmware file (documented,
[behringer.com](https://www.behringer.com/en/products/0822-AAB), 29 Dec 2026). The manual calls the design
software-upgradeable and says the system software can be updated, but describes no way to do it (documented).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the 8051 vector at `0x0000` jumps to `0x1AFF`, which sets the stack to `0xCC` and selects the I/O page (P2 = `0x80`) | code |
| B2 | from `0x1B1C` the DSP set-up at `0x19F1` loads the TMS57002: first the family's short delay-memory test from `0x7E98`, whose answer it never reads, then the 258-word main program from `0x7B92` and its coefficients ([D1](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#D1), [D2](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#D2)) | code |
| B3 | the display shows the last preset used, and that preset is recalled | documented |
| B4 | store enable is cleared at every power-on | documented |
| B5 | a newly chosen preset takes effect about a second later, marked by a dot in the display | documented |
| B6 | settings that single-shot and auto filters find are lost at power-off unless stored | documented |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | FILTER SELECT + STORE, held through switch-on and about a second after | the preset numbers count up and every preset returns to its factory setting | all ten presets | documented |
| K2 | the key whose code is `0x28`, held at switch-on | a fixed pattern (`0x79`, `0x99`) stays in the display until the key is let go, very probably the version, "1.4"; which panel key has that code is not known | nothing | code; inferred (what it shows) |

No engineering or service menu was found in the code (looked for, not proven absent).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update procedure, loader or update file exists: the program is fetched only from the EPROM and nothing writes it; the bulk dump carries presets, not code | documented (none described); code (none possible) |
| U2 | a new program goes in as a replacement EPROM, scrambled the same way; no checksum is checked; 14,666 bytes from `0x4189` are free | code; whether the chip is socketed needs a unit |
| U3 | back up with a bulk dump first (`d` page set to 2, STORE) | documented |

## Ghidra quick start

For your own session on your own copy of 1.4 ([B1](https://wiki.jamtronix.com/dsp1124p/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsp1124p/ghidra-labels.csv) (16 labels: routines, the DSP programs, the free space and the I/O addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The I/O labels are written `EXTMEM::`,
the 8051's external data space.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the 32,768-byte 1.4 program ([B1](https://wiki.jamtronix.com/dsp1124p/sources/index.md#firmware-builds-read)), with data bits 3 and 4 swapped back in every byte ([V1](#V1)); no header, checksum or compression; the 27C512 copy is the same image twice ([V2](#V2)) | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader (an 8032-class CPU) | code |
| J3 | Memory blocks | CODE `0x0000`–`0x7FFF`, the image: 8051 code and tables to `0x4188`, zeros to `0x7AD2`, then the TMS57002 programs (data to the 8051). EXTMEM: the DSP host port `0x00`/`0x10`/`0x20` and the display latch `0x30`/`0x31`; INTMEM `0x00`–`0xFF`, the only RAM ([memory map](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the 8051 vectors: reset `0x0000` → `0x1AFF`; external 0 `0x0003` → `0x19E9`, which also serves the external 1 and Timer 1 vectors; Timer 0 `0x000B` → `0x1904`; the serial interrupt `0x0023` → `0x1B5A`, MIDI | code |
| J5 | Where to start | the MIDI interrupt `0x1B5A` and the message dispatch `0x1185`; the DSP set-up `0x19F1` and the program load `0x209D`; the DSP programs at `0x7B92` and `0x7E98` ([DSP programs](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#dsp-programs)) | code |
| J6 | Traps | straight off the chip the bytes are scrambled (D3 and D4 crossed): only the reset jump reads right without the swap; a 27C512 read gives the image twice; `0x7B92` on is DSP microcode in three-byte words, not 8051 code, and the gap before it is zeros; every `MOVX` is I/O, never RAM | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROM is socketed |
| Q2 | Which panel key has code `0x28`, and what the version display shows |
| Q3 | Whether an earlier version than 1.4 exists |
