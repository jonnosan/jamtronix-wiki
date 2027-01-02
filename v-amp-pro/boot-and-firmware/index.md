# Behringer V-AMP PRO and BASS V-AMP PRO: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | V-AMP PRO | build 2.2.3, 9 May 2003, one 64 KB one-time-programmable 27C512 labelled LX1PRO Ver2.23 | code (build string); reported (chip and label) |
| V2 | BASS V-AMP PRO | build 1.09, 10 Jul 2003, one 128 KB Holtek HT27C010 labelled LX1BPRO V1.09: two 64 KB banks for the 80C32, the program in the first, the factory presets in the second | code; reported (chip and label) |
| V3 | Packing | **plain**: the reset vector is an 8051 long jump and the strings read straight from the dump. The data lines are not crossed as on the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md) family's EPROMs; swapping bits 3 and 4 spoils the strings | code |
| V4 | One codebase | the two builds share start-up, interrupt layout, MIDI parser and SysEx grammar, at other addresses | code |
| V5 | The DSP's program | in neither image, and the 80C32 never sends one: every write to the DSP's serial host port is a short fixed frame with no streaming loop, and no external-memory address is written in bulk (code). The V-AMP PRO's 64 KB holds 8051 code plus data: an 8.4 KB block at `0x2F01`–`0x5001` with no instructions in it, whose bytes read as signed 24-bit values (code), most likely cabinet responses or amp-model coefficients for the DSP (inferred), the preset table and small tables. The BASS's second bank holds the factory presets and other data that does not decode as DSP code (code). So the DSP56364 starts its program from its own memory, a serial EEPROM or on-chip ROM (inferred, not pinned) | code (the absence); inferred (where it is) |

## Interesting strings

All rows: code (read from the 2.2.3 and 1.09 images; BASS addresses above `0xFFFF` are file offsets).

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| IS1 | `0xEBF5` | credit | `>>> BEHRINGER V-AMP-PRO 2.2.3 *** May 9 2003 *** HW & SW by Thomas Zint *** DSP SW by Thomas Zint & Joerg Weissflog *** BEHRINGER 2001 <<<` | V-AMP PRO build, date and authors |
| IS2 | `0xEC80` | credit | ` BEHRINGER V-AMP-PRO 2.2.3   TZ-JW-2001` | the same, short |
| IS3 | `0xFEAB` | version | `BEHRINGER V-AMP-PRO 2.2.3` | the ID string |
| IS4 | BASS `0xE7CF` | credit | `>>> BEHRINGER BASS V-AMP PRO 1.09 *** Jul 10 2003 *** HW by TZ *** SW by TZ & TK ***DSP SW TZ & JW & JA *** BEHRINGER 2003 <<<` | BASS build, date and authors' initials |
| IS5 | BASS `0xE84E` | credit | ` BEHRINGER BASS V-AMP PRO 1.09   TZ-TK-JW-JA-2003` | the same, short |
| IS6 | BASS `0xFD95` | version | `BEHRINGER BASS V-AMP PRO 1.09` | the ID string |
| IS7 | `0x6C9B`; BASS `0xFCD5` | labels | `S1S2S3L1L2`; `S1S2S3L1L2L3` | configuration names, two characters each for the display: five on the V-AMP PRO, six on the BASS |
| IS8 | `0x6C82`; BASS `0xFCBC` | labels | `E F GbG AbA BbB C DbD Eb` | the tuner's twelve note names |
| IS9 | `0x5532` … `0x6C72` | preset names | `Street w/o Name`, `SRV`, `Every Breath U T`, … `Percussion Spin` | the V-AMP PRO's 125 factory preset names, one every 48 bytes |
| IS10 | BASS file `0x13C87` … `0x157A7` | preset names | `Fusion Bass`, `Fretless Solo`, `Hip Hop`, … `Oh Lord.org` | the BASS's 125 factory preset names, one every 56 bytes |

No test, diagnostic or service words appear in either image.

## Boot sequence

| ID | Step | What happens | Tag |
|---|---|---|---|
| B1 | Reset | `LJMP 0xEF28` (BASS `0xEB21`): clear internal RAM `0x00`–`0x7F`, set the stack, then fill external RAM with defaults from a run-length table at `0xFF99` | code |
| B2 | Settings check | each stored setting is clamped to its range (channel 0–15, MIDI THRU 0 or 1, and so on) | code |
| B3 | Peripherals | a register set is written over the serial bus with P1.5 as select: the DSP's host interface or an audio codec ([H4](https://wiki.jamtronix.com/v-amp-pro/hardware/index.md#H4)) | code; inferred |
| B4 | Running | the last preset used is loaded | documented |

### Power-on keys

| ID | Keys | What happens | Tag |
|---|---|---|---|
| K1 | D + E held at switch-on | `CL` shows; release, then press both arrow keys: **every preset returns to the factory set**. Not traced in the code | documented (both manuals) |
| K2 | others | none found in the code; a key held at start-up that opens a test mode was looked for and not found, but not ruled out | code |

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | Route | none: the program runs from a one-time-programmable chip and no MIDI message writes code memory ([X1](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X1)) | code; reported (the chip type) |
| U2 | A custom build | would need a new EPROM in its place; whether the chip is socketed is not known | inferred |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels files, one a model, are
[ghidra-labels-bass.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/v-amp-pro/ghidra-labels-bass.csv) (11 addresses) and [ghidra-labels-pro.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/v-amp-pro/ghidra-labels-pro.csv) (27 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | V-AMP PRO 2.2.3, 65,536 bytes ([B1](https://wiki.jamtronix.com/v-amp-pro/sources/index.md#B1)), or BASS 1.09, 131,072 bytes ([B2](https://wiki.jamtronix.com/v-amp-pro/sources/index.md#B2)), plain; one Ghidra program each | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary | code |
| J3 | Memory blocks | V-AMP PRO: the image at CODE `0x0000`. BASS: the first half at CODE `0x0000`, the second as an overlay `BANK1` at `0x0000`. Both: EXTMEM `0x0000`–`0x20FF`, uninitialised ([memory map](https://wiki.jamtronix.com/v-amp-pro/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000`, on to `0xEF28` (BASS `0xEB21`); serial `0x0023`, on to `0xE230` on the V-AMP PRO | code |
| J5 | Where to start | V-AMP PRO: the SysEx handler `0xC5AA`, the preset reply `0xF1BA`, the DSP read `0xF13A`. The BASS shares this code at other addresses, which its labels file doesn't give | code |
| J6 | Traps | `0x2F01`–`0x5001` on the V-AMP PRO is data, not code ([V5](#V5)); an address in the BASS's second bank is its file offset less 0x10000 | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Where the DSP56364's program lives: a serial EEPROM on its host interface or the chip's own ROM. On a unit, the [`7E` memory read](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X9) of the running DSP could help tell |
| Q2 | What the start-up register writes over P1.5 set up |
| Q3 | Which port line switches the BASS's banks |
| Q4 | Whether a test mode exists after all, on a key the code reads only late in start-up |
