# Roland JV-880: hardware

From Roland's service notes (September 1992) and the owner's manual for the parts and connectors; the memory map is
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)'s, which matches
[giulioz/jv880_juce](https://github.com/giulioz/jv880_juce)'s `MCU_Read` and the 1.01 code. Nothing was measured.
The same parts are listed beside the JV-1080's in [jv-1080/hardware.md](https://wiki.jamtronix.com/jv-1080/hardware/index.md).

## I/O

All rows: documented (the owner's manual, D1; the opto-coupler from the service notes, D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN OUTPUT L (MONO), R | out | 2 × 1/4" jack | mono each, balancing not stated | the processed signal; L alone gives mono |
| IO2 | SUB OUTPUT L, R | out | 2 × 1/4" jack | mono each, balancing not stated | the dry signal, without chorus or reverb |
| IO3 | PHONES | out | 1/4" jack, front | stereo | the main outputs keep playing with phones in |
| IO4 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | IN through an opto-coupler |
| IO5 | PCM CARD | in | card slot, front | SO-PCM1 series wave cards | |
| IO6 | DATA CARD | in, out | card slot, front | M-256E and similar battery cards | patches, performances, rhythm |
| IO7 | Expansion | in | internal connector | one SR-JV80 wave board | |
| IO8 | AC | in | mains cable | AC 117, 220 or 240 V by model | no DC input |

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

Sound is made and processed digitally in one Roland chip; only the DACs' output stages are analogue.

```mermaid
flowchart LR
  midi([panel, MIDI IN, DATA card]):::ext -.-> cpu["H8/532, 20 MHz, 32 KB ROM inside"]:::dig
  prg["256 KB program ROM IC17, socket"]:::dig -.-> cpu
  ram["work RAM, battery RAM"]:::dig -.-> cpu
  cpu -.-> ga["gate array: LCD, panel scan, cards"]:::dig
  cpu -.-> gp["TC6116 (GP4): 28 voices, effects"]:::dig
  wave["4 MB wave ROM, PCM card, SR-JV80"]:::dig --> gp
  gp --> fx["effects RAM"]:::dig --> gp
  gp --> dac["DACs: main, sub"]:::conv --> out([MAIN, SUB, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the GP4, stock firmware

Each patch is up to four tones; each tone a wave, a filter (TVF) and an amplifier (TVA) with envelopes and two LFOs
(documented). In the chip, as its emulators model it (reported:
[MAME roland_gp](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_gp.cpp),
[Nuked-SC55](https://github.com/nukeykt/Nuked-SC55)):

```mermaid
flowchart LR
  subgraph CHIP["GP4 (TC6116)"]
    direction LR
    wg["wave player"]:::dig --> tvf["TVF: filter with resonance"]:::dig --> tva["TVA: level, pan"]:::dig
    env["envelopes: pitch, filter, level"]:::dig -.-> tvf
    env -.-> tva
    tva --> mix["mixer, sends"]:::dig --> dsp["reverb, chorus"]:::dig
  end
  fw["CPU program: tones, LFOs, controllers"]:::dig -.-> env
  dsp --> dac["DACs"]:::conv
  class CHIP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Oscillators | sampled waves from ROM, a PCM card or an SR-JV80 board | digital, GP4 | documented |
| K2 | Filter | TVF per tone, with resonance and its own envelope | digital, GP4 | documented |
| K3 | Amplifier, envelopes | TVA per tone; pitch, TVF and TVA envelopes | digital, GP4 | documented |
| K4 | LFO | two per tone | digital, the program (inferred) | documented |
| K5 | Effects | reverb (or delay) and chorus | digital, GP4 | documented |
| K6 | Output | one DAC for the main pair, another for the sub pair | converter, analogue | documented |
| K7 | Drive, analogue filter | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi HD6435328 (H8/532), Roland part R15199810, 32 KB mask ROM inside, 20 MHz; big-endian, run in maximum mode (20-bit addresses from the page registers) | documented (part); reported (clock: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)); code (mode) |
| P2 | Program ROM | 256 KB (2 Mbit), IC17 | documented |
| P3 | Wave ROM | 4 MB in two chips | documented |
| P4 | Sound chip | TC6116AF (GP4), 28 voices, 7 parts plus rhythm | documented |
| P5 | Display | 24 characters × 2 lines, backlit, an HD44780 | documented (size); reported (controller: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| P6 | MIDI | the H8/532's one on-chip serial port at 31,250 baud (registers `0xFFD8`–`0xFFDD`); no external UART | code |
| P7 | Size, weight | 482 × 358 × 45 mm, EIA 1U; 4.2 kg | documented |
| P8 | Power | AC, 16 W (117 V) or 20 W (220/240 V) | documented |
| P9 | Backup | a CR2032 cell on the main board | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD6435328 (IC16) | CPU with 32 KB internal ROM | internal ROM `0x00000`–`0x07FFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)), code |
| H2 | mask ROM in a 32-pin socket (IC17) | program and data, 256 KB; service part a programmed 27C020 | `0x10000`–`0x3FFFF`, and its first 64 KB at `0x40000` | documented; address reported, code |
| H3 | TC6116AF, GP4 (IC22) | sound generator and effects, 23.2 MHz | `0x0F000`–`0x0F3FF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H4 | gate array (IC26) | interrupts, panel scan columns (`0x0F401`), the LCD strobe, card I/O | `0x0F400`–`0x0F403` | documented (role); address reported, code (`0x0F401`, `0x0F402`) |
| H5 | HD44780 | LCD, written only: no busy or data read in the code | `0x0F404`–`0x0F405` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)); code |
| H6 | 2 wave ROMs (IC27, IC25) | wave ROMs A and B, 2 MB each | the GP4's bus | documented |
| H7 | effects RAM (IC24) | the GP4's delay memory | the GP4's bus | documented |
| H8 | battery RAM (IC18) | user patches, performances, rhythm | `0xC0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| H9 | DACs (IC3, IC8) | main and sub outputs | — | documented |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) (a skeleton driver without
sound) and [giulioz/jv880_juce](https://github.com/giulioz/jv880_juce) (`Source/emulator/mcu.cpp`), which agree; the
1.01 code reads and writes these ranges as listed (code).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x07FFF` | the CPU's internal ROM: vectors, kernel, MIDI engine | reported; code |
| A2 | `0x08000`–`0x0DFFF` | work RAM, also seen at `0xA8000` | reported |
| A3 | `0x0F000`–`0x0F405` | the GP4's registers, the gate array, the LCD | reported; code |
| A4 | `0x10000`–`0x3FFFF` | IC17 from its offset `0x10000`, one to one | reported; code |
| A5 | `0x40000`–`0x4FFFF` | IC17's first 64 KB | reported; code |
| A6 | `0xA0000`–`0xBFFFF` | external RAM: the MIDI receive buffer (`0xA4AAE`), the SysEx buffers, the panel state | reported; code (the buffers) |
| A7 | `0xC0000`–`0xD7FFF` | battery RAM | reported |
| A8 | `0xE0000`–`0xF7FFF` | the DATA card; reads `FF` when empty | reported |
| A9 | `0xFF80`–`0xFFFF` | the H8/532's on-chip registers (ports, timers, ADC, serial) | reported; code |

There is no bank register: the external ROM is fixed by the address decoder, and the program reaches pages 1 to 4,
external RAM and the card through the CPU's page registers (the MIDI and panel code runs with its data pages at `0x0A`)
(code).

## Sources

Roland's service notes and owner's manual; [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp);
[giulioz/jv880_juce](https://github.com/giulioz/jv880_juce). Full list in [sources.md](https://wiki.jamtronix.com/jv-880/sources/index.md).
