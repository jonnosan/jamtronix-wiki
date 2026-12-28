# Alesis SR-16: hardware

No SR-16 service manual was found. The connectors are from the [reference manual](https://www.alesis.com/rscdn/920/documents/SR16%20Reference%20Rev%20C.pdf);
chips and addresses from the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), which does not
run the SR-16 to a working state and makes no sound.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main outputs, left and right | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | one plug alone gives a mono mix with pan ignored (documented) |
| IO2 | Aux outputs, left and right | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | each pad goes to Main or Aux (documented) |
| IO3 | MIDI In, MIDI Out | in; out | 5-pin DIN | MIDI | Out can merge In (MIDITHRU) (documented) |
| IO4 | Tape in/out | in; out | 1/8" mini jack | cassette data | the manual names one tape in/out connection for both directions (documented) |
| IO5 | Start/Stop footswitch | in | 1/4" jack | momentary, normally open or closed: sensed at power-on | documented |
| IO6 | Count/A/B/Fill footswitch | in | 1/4" jack | momentary | tap tempo, fill, A/B (documented) |
| IO7 | Power | in | adapter jack | the text says 9 V AC; a drawing beside it is labelled 12 V DC | polarity not stated (documented) |
| IO8 | Headphones | — | none | none | no headphone output (reported: [Sound On Sound, Dec 1990](https://www.muzines.co.uk/articles/alesis-sr16/7337)) |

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

Digital up to the DAC, analogue after it. The DAC and output stages are assumed from the [HR-16](https://wiki.jamtronix.com/hr-16/hardware/index.md), which uses the same sound chip (inferred).

```mermaid
flowchart LR
  panel([buttons, 12 pads, volume]):::ext -.-> cpu["80C31, 12 MHz; 64 KB program; 32 KB battery RAM"]:::dig
  io([MIDI, tape, footswitches]):::ext -.-> cpu
  cpu -.-> lcd["custom LCD, HD44780 driven"]:::dig
  cpu -.-> asic["DM3AG ASIC"]:::dig
  rom["2 x 512 KB sample ROMs"]:::dig --> asic
  asic --> dac["DAC (as HR-16)"]:::conv
  dac --> outs["output stages"]:::ana --> jacks([Main, Aux L and R]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DM3AG, stock firmware

The same fixed-function chip as the HR-16; see the [HR-16's diagram](https://wiki.jamtronix.com/hr-16/hardware/index.md#logical-inside-the-dm3ag-stock-firmware).

```mermaid
flowchart LR
  cpu["80C31 program"]:::dig -.-> asic["DM3AG: unknown inside; plays a sample per command"]:::dig
  rom["sample ROMs"]:::dig --> asic
  asic --> dac["DAC"]:::conv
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
| K1 | Playback | 16 voices from over 230 sounds; louder hits of many sounds play a different sample ("dynamic articulation") | digital (DM3AG) | documented; the chip reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| K2 | Samples | recorded at 16-bit resolution, by Alesis's account | digital | documented |
| K3 | Converter, outputs | not documented; very probably as the HR-16 | converter, analogue | inferred |
| K4 | Filters, envelopes, effects | none | — | documented (none offered) |
| K5 | Dynamics | velocity-sensitive pads, eight recorded levels, eleven response curves | analogue, converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 80C31, 12 MHz | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P2 | Program memory | 64 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P3 | RAM | 32 KB, battery backed | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P4 | Sound | DM3AG; two 512 KB sample ROMs; 16 voices; 233 sounds | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp); [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/alesis-sr16/776)); voices documented |
| P5 | Sequencer | 50 preset and 50 user patterns, each with A, B and two fills (400 in all); 100 songs; 50 preset and 50 user drum sets; patterns 1–128 beats; tempo 20–255 | documented |
| P6 | Display | custom LCD: 2 lines of 8 characters plus fixed symbols driven by the last two character cells; not backlit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp); [Music Technology, Feb 1991](https://www.muzines.co.uk/articles/alesis-sr16/776)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 80C31 | CPU, 12 MHz | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H2 | Program ROM, 64 KB | program; socketed on early units by a seller's claim | program `0000`–`FFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)); the socket unverified |
| H3 | SRAM, 32 KB | user memory | data `8000`–`FFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H4 | DM3AG | sample playback | written at data `0000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H5 | Sample ROMs U5, U6 | 512 KB each | DM3AG bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H6 | HD44780 LCD controller | display | data `0200` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) (reported); each I/O address is repeated through its 256-byte block.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | program `0000`–`FFFF` | program ROM, not bit-swapped (the HR-16's is) | reported |
| A2 | data `0000` | DM3AG command | reported |
| A3 | data `0200` | LCD; the keypad row latch's top bit picks command or data | reported |
| A4 | data `0300` | keypad row | reported |
| A5 | data `0400` | keypad read | reported |
| A6 | data `8000`–`FFFF` | battery SRAM | reported |

## Sources

The reference manual for the connectors; the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) for chips and addresses. Full list in [sources.md](https://wiki.jamtronix.com/sr-16/sources/index.md).
