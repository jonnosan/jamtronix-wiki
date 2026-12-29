# Quasimidi Rave-O-Lution 309: hardware

Connections and specifications are from Quasimidi's German manual. The CPU and LCD controller are those of
[MAME's skeleton driver](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp), which gives the
309 the same machine as the Quasimidi Sirius keyboard; whether its CPU part was read off a 309 board is not stated.
The sound chips are not identified anywhere found. No service manual or schematic was found.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio outputs L, R | out | 6.3 mm jack, two | mono unbalanced each (inferred: the manual calls them mono jacks) | the stereo mix (documented) |
| IO2 | Phones | out | jack, front | stereo (inferred) | at least 32 ohm phones (documented) |
| IO3 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | documented |
| IO4 | Footswitch | in | 6.3 mm jack | switch | does what SHIFT does; its polarity is detected at switch-on, so plug it in first (documented) |
| IO5 | Power | in | DC socket under the power switch | 10.5 V DC, 1.5 A, from the supplied adapter | polarity not stated (documented) |
| IO6 | Audio expansion: outputs 3, 4 | out | 6.3 mm jack, two | mono unbalanced each (inferred) | option; sections or processed inputs to a mixer, without the internal effects (documented; reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| IO7 | Audio expansion: inputs L, R | in | 6.3 mm jack, two | line level | option; through the 309's filters and LFOs, and gated by the sequencer (documented; reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| IO8 | Expansion slots | — | internal, two | — | for the Synth and Drums & Percussion expansions, under a plate on the base (documented; reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)) |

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

Digital up to the converters; the "analog emulation" is digital (documented: the manual's A.E.S., analog emulation
synthesis). Boxes not in MAME's driver are inferred from the features.

```mermaid
flowchart LR
  midi([MIDI IN, footswitch]):::ext -.-> cpu["Philips 80C552, 12 MHz"]:::dig
  panel([36 knobs, 41 keys, dial]):::ext -.-> cpu
  os["OS chip, socketed"]:::dig -.-> cpu
  ram["battery RAM"]:::dig -.-> cpu
  cpu -.-> lcd["HD44780 LCD, 2 x 16"]:::dig
  cpu -.-> snd["sound chips, not identified"]:::dig
  rom["wave and sample ROM, not identified"]:::dig --> snd
  exp([expansion slots]):::ext --> snd
  snd --> dac["D/A"]:::conv --> out([outputs, phones]):::ext
  cpu -.-> mo([MIDI OUT]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sound chips, stock firmware

The chips are not identified, so this is the signal path the manual describes for one section.

```mermaid
flowchart LR
  subgraph SND["sound chips, as the OS uses them"]
    direction LR
    w["drum sample or modelled wave"]:::dig --> d["VCF drive"]:::dig --> f["VCF, 24 dB low-pass, resonant"]:::dig --> a["VCA"]:::dig --> mix["mix, pan"]:::dig
    eg["EG"]:::dig -.-> f
    eg -.-> a
    lfo["LFO, bass/lead"]:::dig -.-> f
  end
  mix --> fx["FX1 reverb/delay, FX2 chorus/delay, FX3 EQ, Overblast"]:::dig --> o([outputs]):::ext
  class SND box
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
| K1 | Kick, snare, hi-hat | one monophonic voice each, from 26, 25 and 7 raw sounds; mostly samples, some synthesised | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309)) |
| K2 | Percussion | a set of 12 sounds from 128 samples, all 12 at once; 10 sets (20 with the Drums & Percussion expansion) | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| K3 | Bass/lead | monophonic, 28 modelled waves, not samples | digital | documented |
| K4 | Filter | 24 dB per octave low-pass with resonance on every section; drive before it | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309)) |
| K5 | EG, LFO | an EG per section (attack, decay, sustain, release, gate); the LFO on the bass/lead, five shapes, to 10 Hz | digital | documented |
| K6 | Effects | three processors: FX1 rooms, halls, plate, delay, pan delay; FX2 choruses, flanger, delays; FX3 a two-band parametric EQ; plus Overblast, a bass boost | digital | documented |
| K7 | Synth expansion | 37 oscillator models of up to four oscillators, 12 dB low-pass and high-pass filters, tempo-synced LFOs, two more bass/lead voices | digital | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| K8 | Analogue filter or VCA | none | — | documented (A.E.S. is digital) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Philips 80C552 family (8051 core with ADC, Timer 2, ports 4 and 5), 12 MHz crystal, in MAME's driver shared with the Sirius | code (the extra registers in use); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |
| P2 | Program memory | one OS chip, socketed; the 2.0E image is 512 KB | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |
| P3 | Voices | 17 in [Sound On Sound](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309); the manual counts a mono bass/lead and 16 drum and percussion voices | documented; reported |
| P4 | Memory | 64 sounds each for kick, snare, hi-hat and percussion, 128 bass/lead, 10 percussion sets; 100 patterns, 16 songs of up to 99 steps, 100 user and 99 preset motifs, about 20,000 events | documented |
| P5 | Sequencer | 5 tracks, a master track, 8 special loop tracks; 50–250 BPM; nine groove-quantise steps; MIDI clock master or slave | documented |
| P6 | Display | 2 × 16 character LCD, backlit; HD44780-type controller | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |
| P7 | Controls | 34 knobs, Overblast, volume, an alpha dial (EDIT VALUE / TEMPO), 41 keys | documented |
| P8 | Size, weight | 400 × 225 × 98 mm, 482 mm wide with the rack ears, which take 5 rack units; about 3 kg | documented |
| P9 | Memory backup | CR2025 lithium cell; Quasimidi service changes it | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Philips 80C552 | main CPU | program `0x0000`–`0xFFFF` in MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)); code (80C552-family registers in use) |
| H2 | HD44780-type LCD controller | the display | external data `0x8000`–`0x8003` in MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |
| H3 | OS chip | program; size 512 KB, type not published | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |
| H4 | Two chips that run hot | an owner glued heatsinks to them to stop lockups on warm days; not named | — | reported ([the retyped manual's foreword](https://www.vintagesynth.com/sites/default/files/2017-05/309Man.pdf)) |

## Memory map

As MAME's skeleton driver maps it; neither range was checked against a board.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | program `0x0000`–`0xFFFF` | the first 64 KB of the 512 KB image; how the rest is banked in is not known | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)); the banking inferred |
| A2 | data `0x8000`, `0x8001` | LCD write | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |
| A3 | data `0x8002`, `0x8003` | LCD read | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)) |

## Sources

The German owner's manual for connections and specifications; MAME's driver for the CPU and display; the Sound On
Sound review and upgrades article for the expansions. Details in [sources.md](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md).
