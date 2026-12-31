# Behringer DSP2024P: boot and firmware

## Firmware images

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Where it lives | a socketed 32-pin EPROM (Holtek HT27C010, 128 KB) on the board | reported (the dump's photo); inferred (the pin count, from the part type) |
| F2 | Distribution | **none** — no in-field update: no flash, no loader, no update file. Behringer never shipped DSP2024P firmware. A new program means burning a chip | code; inferred |
| F3 | Size / banks | 128 KB = two 64 KB banks chosen by port pin P3.2: **8051 code in bank 0, data in bank 1** ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#bank-1)) | code |
| F4 | On-chip format | plain 8051 code **once data bits 3 and 4 are un-crossed** (the board swaps them; see [hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)); no checksum, header or compression | code |
| F5 | Version | 1.01 by the dump's label; the unit itself shows `V 1.0` (B2 below) | reported; code |

## Interesting strings

From version 1.01 with data bits 3 and 4 swapped back ([B2](https://wiki.jamtronix.com/dsp2024p/sources/index.md#firmware-builds-read)); curated, not every
string. Addresses are in bank 0, the 8051 code (the same as file offsets). The display has four characters, and
nearly every word is stored inline in the code, four bytes straight after a call to the print routine at `0x1B87` or
`0x1B9F`; the address given is the text's, three bytes after the call. Each effect's routine starts with its
four-letter name, then its parameter labels (`PRED`, `DECA`, `DAMP`, `BASS`, `TREB` …).

All rows: code (the text in the image), unless a row says otherwise.

| ID | Address | Kind | Text | What it is |
|---|---|---|---|---|
| W1 | 0x095A | menu | CHAN OMNI PRGM CONT STOR DUMP DREN; BOTH RECV SEND; STER MONO; EXTN INTN; SER1 SER2 PARA | the SETUP pages and their values ([menu-map S4](https://wiki.jamtronix.com/dsp2024p/menu-map/index.md#S4) to [S15](https://wiki.jamtronix.com/dsp2024p/menu-map/index.md#S15)) |
| W2 | 0x0B49 | status | DONE | shown when a dump has been sent ([menu-map S13](https://wiki.jamtronix.com/dsp2024p/menu-map/index.md#S13)) |
| W3 | 0x1065 | status | INIT | the factory reset's first screen ([B1](#B1)) |
| W4 | 0x17C6 | errors | ERR9 | the delay-memory test failed; the unit stops ([J5](#J5)) |
| W5 | 0x3CEA | algorithms | CATH ROOM PLAT AMBI HALL CONC STUD STAG SPRG EARL | the reverb effects, each at the head of its routine |
| W6 | 0x55E7 | algorithms | DLAY ECHO PING CHOR FLAN PHAS LESL PITC VIBR TREM | delays, modulation and pitch |
| W7 | 0x8246 | algorithms | SAMP: RECO STOP PLAY STRT | the sampler effect and its controls ([hardware X6](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#X6)) |
| W8 | 0x85A1 on | algorithms | COMP EXPD GATE LMTR ULTR ENHA EXCI BINA VOCL DIST TUBE FUZZ RING BITS VINY VOCO RESO | dynamics, enhancers, distortion, lo-fi and the vocoder |
| W9 | 0xDEE0, 0xDFAF | algorithms | DL/R; MONO STER PING TAPE | a delay with reverb (inferred), and its four delay types, stored as one 16-byte block |

## Boot sequence

Reset goes through `0x0044`, which selects EPROM bank 0, to the initialiser at `0x179D`, which [code]:

1. sets the stack pointer (`0xCE`) and the ports (P1 = `0xFF`, P2 = `0x80` to select the peripherals), and clears internal
   RAM;
2. stops the TMS57002, and sets up the interrupts and MIDI;
3. loads a small test program into the TMS57002;
4. **tests the DSP's delay memory**: a pattern is written, read back and compared. If it fails, the display shows **`ERR9`**
   and the unit stops there (`0x17C3`);
5. looks at the keys held, first for the version and then for the factory reset (below), then loads the current preset and enters the main loop at `0x0426`.

### Power-on key combinations

| ID | Keys held at power-on | What happens | Tag |
|---|---|---|---|
| B1 | PRESET + STORE | **factory reset**: shows `INIT`, then `R` and a number while it rewrites all 100 user presets from the EPROM. It also puts the settings back: MIDI off, Omni on, program change and controllers off, stereo in, internal mix, `SER1`. The keys are looked at once and need no long hold | code (`0x105D`); inferred (the key names) |
| B2 | STORE + COMPARE | **shows the version, `V 1.0`**, until the keys are released | code (`0x1C41`); inferred (the key names) |

These are the only two. The key names follow from what each key does and agree with the FX2000 manual, which gives the
same reset keys; they are not printed in the ROM [code; inferred].

## Firmware update

| ID | Item | Value | Tag |
|---|---|---|---|
| U1 | In-field update | none; the program cannot rewrite itself (no flash, no writable program memory) | code; inferred |
| U2 | Over MIDI | the SysEx carries preset/settings data only — there is no boot or flash command (unlike Behringer's later GD32 synths) | code |
| U3 | Custom firmware | feasible by **replacing the EPROM**: no checksum gates the image, and a patched image need only be re-scrambled (D3/D4 swapped) before burning. The same dual-image trick as the DSP1000P applies — a larger EPROM carrying stock in one half and a modified image in the other, the select line driven by a switch. **Native downloaded code is not possible** without added hardware (the CPU fetches code only from the EPROM; the 256-byte RAM is not executable) | code; inferred |

## Ghidra quick start

For your own session on your own copy of the version 1.01 image ([B1, B2](https://wiki.jamtronix.com/dsp2024p/sources/index.md#firmware-builds-read)); we
publish no image. The labels file is [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/dsp2024p/ghidra-labels.csv), a first-pass file naming the anchors
below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the dump with data bits 3 and 4 swapped back (the address lines are not crossed): 131,072 bytes, SHA-256 `d298d3153820e1953ae6b2b42bab5076bada7cd9814622adabce4071f4e43191` ([B2](https://wiki.jamtronix.com/dsp2024p/sources/index.md#firmware-builds-read)); the dump as published is B1 | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary | code |
| J3 | Memory blocks | CODE `0x0000`–`0xFFFF`: bank 0, the first 64 KB of the image, all the 8051 code. Bank 1, the second 64 KB, is data read one byte at a time by `0x032E`: add it as an overlay block named `BANK1`, from file offset `0x10000`, so its labels land there and not on the code ([bank 1](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#bank-1)). `EXTMEM`: the DSP host port `0x20`, the display `0x30`/`0x31`, keys and encoders `0x32`/`0x33` (port P2 holds `0x80` for them); `INTMEM` `0x00`–`0xFF`, the only RAM ([memory map](https://wiki.jamtronix.com/dsp2024p/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000` goes through `0x0044`, which selects bank 0, to the initialiser `0x179D` and then the main loop `0x0426`; serial interrupt `0x0023` (MIDI), timer 0 `0x0049` (the 1 ms tick). `0x0000`–`0x03FF` is the same in both banks | code |
| J5 | Where to start | the factory reset `0x105D` and version display `0x1C41` ([B1, B2](#boot-sequence)); the delay-memory test that halts with ERR9 at `0x17C3`; the effect table `0x2CFC` (71 effects, 30 bytes each); in bank 1 the presets `0x0400`, the DSP coefficient images `0x5F4A` and programs `0xB18A`. The SysEx handlers ([midi-undocumented.md](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md)) are the DSP1000P's design; their addresses are not pinned in this build | code |
| J6 | Traps | swap data bits 3 and 4 back first, or nothing decodes; don't disassemble bank 1 as code; the low `io` and `ram` labels belong to `EXTMEM` and `INTMEM`, not CODE. There is no update route and no checksum | code |

## Open questions

- Both key combinations are read from the code and not tried on a unit.
