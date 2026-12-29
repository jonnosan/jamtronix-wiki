# Behringer Modulizer Pro DSP1224P: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program EPROM | an HT27C512-70 one-time-programmable chip, 64 KB, labelled `DATE: 0801`, `REV: DSP12XXP_BS_V12_512` (reported: the uploader's note); read through the controller's program fetch only; data bits 3 and 4 are crossed on the board, as on the DSP1000P | 1.2, by the label ([B1](https://wiki.jamtronix.com/dsp1224p/sources/index.md#firmware-builds-read)) | code; reported (the chip, the label); the version inferred from `V12` |
| V2 | Layout | the 32 KB program fills half the chip and is repeated in the other half: the two halves of the public image are identical | — | code; reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html)) |
| V3 | Relative | the DSP1000P's program EPROM is socketed and scrambled the same way | — | code ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md)) |

Behringer's product page offers no firmware file (documented,
[behringer.com](https://www.behringer.com/en/products/0828-ACI), 29 Dec 2026). The label's `DSP12XXP` may mean one
program family for the DSP1200P and DSP1224P; Circuitbenders say their programs differ (reported), so the name is not
proof of a shared image (inferred).

Straight off the chip the image reads as plausible 8051 code, because the reset jump's bytes are unchanged by the
swap; the MIDI code and the DSP programs only make sense once data bits 3 and 4 are swapped back (code).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the 8051 vector at `0x0000` jumps to `0x170D`, which sets the stack, writes `0x7F` to the DSP's command port and sets the serial port to 31,250 baud, so the crystal is 12 MHz | code |
| B2 | the DSP's memory is tested; on a failure the display shows "rr" and the unit halts (undocumented, as on the DSP1000P) | code |
| B3 | the display shows the last preset used, and that preset is recalled | documented (DSP1200P); inferred (DSP1224P) |
| B4 | store enable is cleared at power-off | documented (DSP1200P); inferred (DSP1224P) |
| B5 | a newly chosen preset takes effect about a second later, marked by a dot; presets chosen by MIDI take effect at once | documented (DSP1200P); inferred (DSP1224P) |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | EFFECT + STORE (key codes `0x29` and `0x28`), held through switch-on and about a second after | the program numbers count up and every preset returns to its default | all 100 presets | documented (DSP1200P); code (the keys checked at power-on) |
| K2 | EFFECT alone | on the DSP1000P, shows the version; this read did not trace it here | nothing | code (DSP1000P); inferred (DSP1224P) |

No test, service or diagnostic menu was found in the code (looked for, not proven absent).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | no update procedure, loader or update file exists: the program is fetched only from the EPROM and nothing writes it; the dump carries the EEPROM, not code | documented (none described); code (none possible) |
| U2 | a new program goes in as a replacement 27C512 EPROM, scrambled the same way and written twice; no checksum is checked. The stock chip is one-time-programmable, so trials want an erasable 27C512. Circuitbenders sell a kit that puts the DSP1024P's and DSP1224P's programs on one chip with a switch, used with the power off | code; reported (the kit) |
| U3 | back up with a bulk dump first, or with the SysEx dump request ([X5](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md#X5)) | documented (DSP1200P); code (the request) |

## Ghidra quick start

For your own session on your own copy of the image ([B1](https://wiki.jamtronix.com/dsp1224p/sources/index.md#firmware-builds-read)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsp1224p/ghidra-labels.csv) (13 labels: routines, the DSP programs and tables, the command port and the
EEPROM), loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)). The EEPROM is not in
the CPU's address space: its one label is written `EEPROM::` and needs a block of that name (J3), or is skipped.

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the first 32,768 bytes of the 64 KB image ([B1](https://wiki.jamtronix.com/dsp1224p/sources/index.md#firmware-builds-read)), with data bits 3 and 4 swapped back in every byte ([B2](https://wiki.jamtronix.com/dsp1224p/sources/index.md#firmware-builds-read)); the second half is the same; no header, checksum or compression | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary loader (an 8032) | code |
| J3 | Memory blocks | CODE `0x0000`–`0x7FFF`, the image: 8051 code and tables to about `0x6580`, the TMS57002 programs `0x6589`–`0x7AB2` and the coefficient tables `0x7C00`–`0x7FFF` (data to the 8051). EXTMEM: the DSP command port `0x20`; INTMEM `0x00`–`0xFF`. For the EEPROM label, an uninitialised overlay block named `EEPROM`, `0x000`–`0x3FF` ([memory map](https://wiki.jamtronix.com/dsp1224p/hardware/index.md#memory-map)) | code |
| J4 | Entry points | the 8051 vectors: reset `0x0000` → `0x170D`; external 0 `0x0003` → `0x1697`; Timer 0 `0x000B` → `0x1607`; the serial interrupt `0x0023` → `0x175F`, MIDI | code |
| J5 | Where to start | the MIDI interrupt `0x175F`; the controller dispatch `0x13F8` and its table `0x140E`; the SysEx dispatch `0x1501` and send `0x18CA`; the DSP load routines from `0x1CA6`; the DSP programs at `0x6589` ([DSP programs](https://wiki.jamtronix.com/dsp1224p/hardware/index.md#dsp-programs)) | code |
| J6 | Traps | straight off the chip the bytes are scrambled (D3 and D4 crossed), though the reset jump reads right either way; the image is the program twice; `0x6589` on is DSP microcode in three-byte words, not 8051 code; every `MOVX` is I/O, never RAM | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the EPROM is socketed on every board |
| Q2 | Which of the 24 effects each of the seven DSP programs serves |
| Q3 | How much of the 8051 code is shared with the DSP1000P's, routine by routine |
| Q4 | Whether any key at power-on shows the version |
