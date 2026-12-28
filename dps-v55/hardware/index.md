# Sony DPS-V55 and DPS-V77: hardware

The DPS-V55's chips and CPU addresses are from [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp),
whose author read them off a board; the connectors from the [V55M manual](https://www.manualsdir.com/manuals/151933/sony-dps-v55m.html).
No schematic was used. The DPS-V77's insides are not known.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT 1–4 (rear) | in | 1/4" jacks | four mono unbalanced inputs in groups A (1, 2) and B (3, 4); −10 dBu or +4 dBu by a switch; over 45 kΩ; 1 and 3 feed both channels of their group when used alone | documented |
| IO2 | OUTPUT 1–4 (rear) | out | 1/4" jacks | four mono unbalanced outputs in the same groups; −10 dBu or +4 dBu by a switch | documented |
| IO3 | MIC IN (front) | in | XLR / 1/4" combination | one mono balanced input, 10 kΩ, up to 40 dB of gain; a switch routes it to channel 1, channels 1 and 2, or nowhere (rear inputs only) | documented |
| IO4 | MIDI IN, MIDI OUT/THRU | in; out | 5-pin DIN | MIDI; the second socket is Out or Thru by a System setting | documented |
| IO5 | AC power cord | in | fixed cord | 230 V AC 50/60 Hz, 12 W (V55M); 120 V 60 Hz (V55) | documented; the V55 reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| IO6 | LCD CONTRAST | — | rear knob | display contrast | documented |
| IO7 | DPS-V77 digital I/O | in; out | Sony 8-pin mini connector | digital audio as on Sony's portable DATs, usable with the analogue I/O at once | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sony-dpsv77)) |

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

DPS-V55. Analogue to the converters, digital between them; the converter parts are not known.

```mermaid
flowchart LR
  ins([Inputs 1-4, MIC IN]):::ext --> pre["input stages, mic preamp"]:::ana --> adc["20-bit ADCs, 48 kHz"]:::conv
  adc --> dsp["Sony CXD2707, 49.152 MHz"]:::dig --> dac["20-bit DACs"]:::conv --> outs([Outputs 1-4]):::ext
  panel([keys, encoder, MIDI]):::ext -.-> cpu["Fujitsu MB90641A, 4 MHz"]:::dig
  rom["EPROM 128 KB, IC704"]:::dig -.-> cpu
  sram["SRAM 32 KB, lithium cell"]:::dig -.-> cpu
  cpu -.-> lcd["HD44780 LCD"]:::dig
  cpu -.-> dsp
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CXD2707, stock firmware

The program structures as the manual and a review describe them (documented; reported:
[Sound On Sound](https://www.soundonsound.com/reviews/sony-dps-v55m)).

```mermaid
flowchart LR
  in["inputs 1-4"]:::conv --> fxa["FXA"]:::dig --> out["outputs 1-4"]:::conv
  in --> fxb["FXB"]:::dig --> out
  mode["4ch: FXA only; 2ch: FXA, FXB in series or parallel; mono pair"]:::dig -.-> fxa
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
| K1 | Effects | 45 algorithms: 9 four-channel, 27 two-channel, 9 mono-pair; two engines, FXA and FXB | digital (CXD2707) | documented; engines reported ([Sound On Sound](https://www.soundonsound.com/reviews/sony-dps-v55m)) |
| K2 | Engine width | 52-bit, as the V77's | digital | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sony-dps-v55m)) |
| K3 | Converters | 20-bit A/D and D/A, 48 kHz | converter | documented |
| K4 | Analogue stages | unbalanced rear I/O, a balanced front mic input | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Fujitsu MB90641A (marked MB90641APF-G-105BND), F²MC-16L family, 4 MHz crystal | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| P2 | Program memory | 128 KB EPROM, MX 27C1000DC-90 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| P3 | DSP | Sony CXD2707, 49.152 MHz crystal | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| P4 | RAM | 32 KB SRAM (CY62256LL-70SNC) with a 3 V lithium cell, an M62021FP reset generator and an M5239L voltage detector | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| P5 | Memory | presets 001–200, user programs 201–400 | documented |
| P6 | Display | LCD unit LC0801 on an HD44780-type controller: two lines, 16 visible characters each | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| P7 | DPS-V77 | 198 presets and 198 user memories; two stereo effect blocks with EQ; patch morphing; a real-time clock that stamps patches | reported ([Sound On Sound](https://www.soundonsound.com/reviews/sony-dpsv77)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MB90641A | CPU; port 1 is the LCD's data bus, port 5 bits 3, 2, 1 its E, R/W and RS | on-chip | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| H2 | CXD2707 | effects DSP | not mapped in MAME | reported |
| H3 | MX 27C1000DC-90 at IC704 | program | `FE0000`–`FFFFFF`, chip select 0 | reported |
| H4 | CY62256LL-70SNC | battery SRAM | `FC0000`–`FC7FFF`, chip select 1, mirrored | reported |
| H5 | HD44780 type | LCD controller | CPU ports | reported |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp) (reported); its author marks the
driver a skeleton, so the map may be incomplete.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `FC0000`–`FC7FFF` | 32 KB battery SRAM; repeated at `FC8000`, `FD0000` and `FD8000` | reported |
| A2 | `FE0000`–`FFFFFF` | 128 KB EPROM | reported |

## Sources

MAME's driver and the V55M manual. Full list in [sources.md](https://wiki.jamtronix.com/dps-v55/sources/index.md).
