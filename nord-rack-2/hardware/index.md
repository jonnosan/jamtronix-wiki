# Clavia Nord Rack 2: hardware

No service manual was found. The sockets are from Clavia's [Nord Lead 2 manual](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads). The chips, clocks and
memory map are for the **Nord Lead 2X**, from [The Usual Suspects' Nodal Red 2x notes](https://theusualsuspects.io/technical/nodalred2x), which cite the 2X's schematic,
[Gearmulator's n2xLib](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) and [MAME's skeleton driver](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp).
For the Nord Lead 2 and Rack 2 only the DSP type is reported, and the sources disagree on the count.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Out A, B, C, D | out | 1/4" jacks | four mono line outputs; A and B the stereo pair, A alone for mono | documented; balance not stated |
| IO2 | Headphones | out | 1/4" jack | stereo | documented |
| IO3 | MIDI In, Out | in; out | 5-pin DIN | MIDI | documented; no Thru shown |
| IO4 | Sustain pedal | in | 1/4" jack | footswitch | documented |
| IO5 | Control pedal | in | 1/4" TRS jack | expression pedal with a stereo plug | documented |
| IO6 | PCMCIA card slot (Nord Lead 2, Rack 2) | — | PC card | 64 KB battery-backed SRAM card, formatted by the unit | documented; the 2X has none |
| IO7 | Power | in | not stated | | not stated in the text read |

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

The Nord Lead 2X; all sound is made in the two DSPs, DSP A feeding DSP B, which drives the four outputs.

```mermaid
flowchart LR
  panel([knobs, buttons, LED display]):::ext -.-> mcu["MC68331, about 25.2 MHz"]:::dig
  midi([MIDI In, Out; pedals]):::ext -.-> mcu
  rom["512 KB ROM"]:::dig -.-> mcu
  ram["256 KB RAM"]:::dig -.-> mcu
  eep["64 KB serial EEPROM: patches"]:::dig -.-> mcu
  mcu -.-> dspa["DSP56362 A: half the voices"]:::dig
  mcu -.-> dspb["DSP56362 B: other voices, mix"]:::dig
  dspa --> dspb
  dspb --> dac["D/A, 4 channels"]:::conv --> outs([Out A to D]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56362, stock firmware

The voice as Clavia's manual describes it; the code's own structure is not published.

```mermaid
flowchart LR
  subgraph DSP["DSP program, each slot"]
    direction LR
    osc["osc 1 and 2, sync, FM, noise"]:::dig --> flt["filter: 12 or 24 dB low-pass, band, high, notch; distortion"]:::dig --> amp["amp envelope"]:::dig
    mod["LFO 1, LFO 2 or arpeggiator, mod envelope, velocity morph"]:::dig -.-> osc
    mod -.-> flt
  end
  mcu["68331: parameters over the host ports"]:::dig -.-> DSP
  amp --> out(["Out A to D"]):::ext
  class DSP box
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
| K1 | Oscillators | two per voice, with sync, FM and noise | digital (DSP) | documented |
| K2 | Filter | multimode with distortion | digital (DSP) | documented |
| K3 | Modulation | two LFOs (LFO 2 doubles as arpeggiator), envelopes, velocity morph | digital (DSP) | documented |
| K4 | Effects | none | — | documented (none offered) |
| K5 | Sample rate | 2X: 98,304 Hz in [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), a measured 98.2 kHz by [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x) | digital | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 2X: Motorola MC68331 (CPU32 core), at 32,768 Hz × 768 (about 25.2 MHz); Nord Lead 2: a 68331 is likely, as on the first Nord Lead, but not confirmed | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)); the Nord Lead 2 inferred from [Sound On Sound](https://www.soundonsound.com/reviews/clavia-nord-lead-20) on the first Nord Lead |
| P2 | DSP | 2X: two DSP56362; Nord Lead 2: Motorola DSP56002, four by [sequencer.de](https://sequencer.de/syns/clavia/NordLead.html) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [sequencer.de](https://sequencer.de/syns/clavia/NordLead.html)) |
| P3 | Program memory | 2X: 512 KB ROM; Nord Lead 2: one replaceable OS chip | reported (2X); documented (Nord Lead 2) |
| P4 | RAM | 2X: 256 KB at `100000` (two RAM chips) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| P5 | User memory | 2X: a 64 KB I²C EEPROM, driven by bit-banging the 68331's port GP | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| P6 | Voices | Nord Lead 2: 16; 2X: 20; four slots | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)); reported ([Wikipedia](https://en.wikipedia.org/wiki/Nord_Lead)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC68331 | CPU: boot, MIDI on its serial port, panel, keyboard, EEPROM, DSP reset | — | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H2 | DSP56362 (U2) | DSP A | host port `200008`; both DSPs at `200000` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H3 | DSP56362 (U3) | DSP B, mixes and drives the outputs | host port `200010` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H4 | ROM, 512 KB | program | `000000`–`07FFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp)) |
| H5 | RAM, 2 × 128 KB | working memory and the running OS | `100000`–`13FFFF` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H6 | EEPROM, 64 KB, I²C | patches and system settings | port GP bits 4 and 5 | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| H7 | 74HC374 latches | keyboard scan | `203000` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib)) |

## Memory map

Nord Lead 2X, from the chip-select table in [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) and [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x) (reported; they cite the schematic).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `000000`–`07FFFF` | ROM; the reset PC is `0000C2` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A2 | `100000`–`13FFFF` | RAM (chip selects 8 to 10) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A3 | `200000`–`2007FF` | DSP host ports (chip select 0): `200000` both, `200008` A, `200010` B | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A4 | `202000`–`2027FF` | front panel, buttons, display, LEDs (chip select 6) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A5 | `202800`–`202FFF` | front panel, knob read-back (chip select 4) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A6 | `203000`–`2037FF` | keyboard (chip select 5) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib), [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| A7 | `FFFC00`–`FFFC0F` | the 68331's queued serial module: MIDI | reported ([Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |

## Sources

Clavia's manuals for the sockets; [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp) for the 2X. Full list in [sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md).
