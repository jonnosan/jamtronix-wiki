# Behringer Ultramizer Pro DSP1424P: hardware

No service manual or schematic was used. Connectors and specifications are from the
[user's manual](https://www.manualsdir.com/manuals/55236/behringer-dsp1424p.html); the chips from the notes and board
photo that came with the community dump of the program EPROM ([B1](https://wiki.jamtronix.com/dsp1424p/sources/index.md#firmware-builds-read)), and the
memory map from its code.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and 1/4" TRS | two mono balanced inputs, servo-balanced, RF-filtered; 60 kΩ balanced; −10 dBV or +4 dBu by a switch; +16 dBu maximum | an unbalanced plug is made up by 6 dB automatically (documented) |
| IO2 | Outputs L, R | out | XLR and 1/4" TRS | two mono balanced outputs, servo-balanced, 60 Ω | documented |
| IO3 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI, In opto-isolated | documented |
| IO4 | Mains | in | IEC socket, fuse holder as voltage selector | 100–120 or 200–240 V AC by model, 10 W | documented |

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4([socket or control]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Solid arrows carry sound, dotted arrows control.

### Physical: chips and sockets

Analogue to the converters, digital between them. The controller and DSP are named in the notes with [Edward d-tech](https://www.dtech.lv)'s dump; the links
between them are read from the code.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> pre["servo-balanced input, 4580 op-amps"]:::ana --> adc["24-bit sigma-delta ADC"]:::conv
  adc --> dsp["TI TMS57002 DSP, 46.875 kHz"]:::dig --> dac["24-bit DAC"]:::conv --> outs([Outputs L, R]):::ext
  dram["HY514400A DRAM"]:::dig -.- dsp
  panel([keys, jog wheel, MIDI]):::ext -.-> mcu["Philips 80C32"]:::dig
  rom["HT27C256 program EPROM"]:::dig -.-> mcu
  eep["serial EEPROM, 1 KB: presets"]:::dig -.- mcu
  mcu -.-> dsp
  mcu -.-> led["2½-digit LED display, meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The processing as the manual describes it (documented).

```mermaid
flowchart LR
  in["input"]:::conv --> den["denoiser"]:::dig --> split["crossover, 20 Hz to 20 kHz"]:::dig
  split --> lo["low band compressor, super bass"]:::dig --> sum["sum, 3D width"]:::dig
  split --> hi["high band compressor, exciter"]:::dig --> sum
  sum --> lim["output limiter, Max. Out Level"]:::dig --> out["output"]:::conv
  ultra["Ultramizer: density, speed, range"]:::dig -.-> lo
  ultra -.-> hi
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The order of the blocks is our reading of the manual, not a diagram from it (inferred).

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Two-band dynamics | a crossover in 31 ISO steps; each band compressed; 20 Hz or 20 kHz make it a single-band unit | digital | documented |
| K2 | Ultramizer | adjusts the compressors to a target density and lifts the level up to Max. Out Level, by speed and range | digital | documented |
| K3 | Exciter, super bass | high band from 4–12 kHz, low band up to 50–150 Hz; each band can be muted for listening | digital | documented |
| K4 | Denoiser | an adaptive gate, −90 to 0 dB, with a sensitivity | digital | documented |
| K5 | Converters | 24-bit sigma-delta, 64/128× oversampling, 46.875 kHz | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controller | Philips 80C32, the ROM-less 8051: all its code is in the external EPROM | reported (notes with [Edward d-tech](https://www.dtech.lv)'s dump); code |
| P2 | DSP | Texas Instruments TMS57002, the DSP1000P's DSP, run at the same 46.875 kHz | reported (notes with [Edward d-tech](https://www.dtech.lv)'s dump); documented (the rate) |
| P3 | Memory | 50 user presets, in a 1 KB serial EEPROM | documented (the count); code (the EEPROM) |
| P4 | Display | 2½-digit LED display with unit LEDs and gain-reduction bars | documented |
| P5 | Audio | 20 Hz–20 kHz ±3 dB; over 94 dB unweighted noise figure | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Philips 80C32 | panel, MIDI, presets, DSP set-up | — | reported (notes with [Edward d-tech](https://www.dtech.lv)'s dump); code |
| H2 | TI TMS57002 | the processing | `0x8000`, `0x8010`, `0x8020` ([the DSP port](#the-dsp-port)) | reported (notes with [Edward d-tech](https://www.dtech.lv)'s dump); code (the window) |
| H3 | HY514400A DRAM, 70 ns | memory for the TMS57002 | — | reported (notes with [Edward d-tech](https://www.dtech.lv)'s dump) |
| H4 | Holtek HT27C256, labelled DSP1424P Ver1.3, in a socket | the 80C32's program, 32 KB | code `0x0000`–`0x7FFF` | reported (the notes and photo with [Edward d-tech](https://www.dtech.lv)'s dump) |
| H5 | serial EEPROM, 1 KB | presets and settings | I²C on P3.4 (data), P3.5 (clock) | code; the part not identified (an 8-pin chip beside the EPROM, IC13, is a candidate: inferred) |
| H6 | 4580 op-amps | analogue stages | — | documented |

## Memory map

| ID | Range | What | Tag |
|---|---|---|---|
| A1 | code `0x0000`–`0x7FFF` | the EPROM: code from `0x0000`, tables toward the top (`0x7C00`–`0x7CFF` a 256-byte lookup, [S1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#S1)); data bits 3 and 4 crossed | code |
| A2 | vectors | reset `0x1A29`, external interrupt 0 `0x19E0`, timer 0 `0x18FC`, external interrupt 1 and timer 1 `0x1A1A`, serial (MIDI) `0x573D` | code |
| A3 | external `0x8000`–`0x80FF` | the peripheral window: P2 is set to `0x80` once at reset and every `MOVX @R0`/`@R1` lands here: the TMS57002 at `0x8000`, `0x8010` and `0x8020` ([the DSP port](#the-dsp-port)), the display at `0x8030`–`0x8032` ([the display](#the-display-and-the-keys)) | code |
| A4 | internal RAM `0x78`, `0x79` | the basic channel and the channel-match mask | code; that Omni clears the mask inferred |
| A5 | internal RAM `0x80`–`0x9F` | the 32-byte MIDI receive ring | code |
| A6 | internal RAM `0xA0`–`0xA7` | the 8-byte MIDI send ring | code |
| A7 | internal RAM `0xA9`–`0xBF` | the parameter values: 11 pairs, left then right, in the order of controllers 70, 73–77 and 79–83 from `0xA9`, then stereo width (CC 72) alone at `0xBF`. The switches (CC 71, 78, 84, 85, 87) are bits elsewhere | code |
| A8 | I²C EEPROM `0x000`–`0x3FF` | presets and settings ([layout](https://wiki.jamtronix.com/dsp1424p/file-formats/index.md#the-1024-bytes)), read by the routines at `0x2D3D`–`0x2DED` | code |

### The DSP port

| ID | Address | What | Tag |
|---|---|---|---|
| DP1 | `0x8000` | status, read only: bit 0 is high while the DSP is busy with a request | code |
| DP2 | `0x8010` | data, both ways: addresses, program words, coefficients, results | code |
| DP3 | `0x8020` | control, write only: selects what the data port does (`0xEA` then `0xFE` to read a DSP memory word, `0x66` to load program words, `0x6F` and `0xEF` around the loads) | code; the single bits inferred |

To read a word the code writes `0xEA` to `0x8020` and the address to `0x8010`, writes `0xFE` to `0x8020`, waits for
`0x8000` bit 0 to fall and reads four bytes from `0x8010` (`0x20D0`) (code).

The DSP runs one of **two programs of 24-bit words**, loaded from the EPROM each time the channel mode changes: one for
coupled channels at `0x7504`, one for separate channels at `0x780A`. Two small ones, at `0x7B88` and `0x7B10`, serve
start-up and the dump's receive buffer. Coefficient tables are at `0x2362` (coupled) and `0x2593` (separate) (code).

| ID | Point | Coupled, `0x7504` | Separate, `0x780A` | Tag |
|---|---|---|---|---|
| DP4 | Crossover | one shared filter setting for both sides | one for each side | code |
| DP5 | Gain | the louder side drives one gain per band for both | a detector and a gain for each side and band | code |
| DP6 | Delay memory | six reads and six writes a sample; at the start-up settings the bands are delayed 561 samples (12.0 ms) and a later stage 288 (6.1 ms) | the same | code |
| DP7 | Size | 256 instructions, 125 of them the same in both | 256 | code |

No effect program in the other units of the family is related to either, the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md)'s Ultramizer included
([compared](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md)) (code).

### The display and the keys

| ID | Part | What | Tag |
|---|---|---|---|
| DK1 | `0x8030` | column select, one of eight columns a pass; 0 blanks the display | code |
| DK2 | `0x8031`, `0x8032` | the column's LEDs, low = lit, from internal RAM `0x3A`–`0x41` (digits and lights) and `0x4A`–`0x51` (the eight meter bars: input, low and high gain reduction, output, left then right) | code; which bar is input and which output inferred |
| DK3 | `0x42`–`0x49`, `0x52`–`0x59` | second copies, mixed in every other time so that LEDs blink | code |
| DK4 | port P1 | the key matrix, read by the same timer 0 interrupt; the raw code is kept at internal RAM `0x12` | code |
| DK5 | key codes | MAX. OUT LEVEL `28`, ULTRAMIZER `24`, 3D SURROUND `42`, DENOISER `41`, LEFT `18`, RIGHT `14`, EXCITER `12`, SUPER BASS `11`, IN/OUT `22`, PRESET `21` (hex); two keys together give the OR of their codes | code |

## Sources

The user's manual, the dump's notes and photo, and the code. Full list in [sources.md](https://wiki.jamtronix.com/dsp1424p/sources/index.md).
