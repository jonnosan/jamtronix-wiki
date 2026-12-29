# LinnDrum: hardware

## I/O

All rows: documented (LinnDrum owner's manual: setup, rear-panel inputs and outputs, power requirements), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left, Right | out | jack | mono each; balancing not stated | the stereo mix |
| IO2 | One output per drum, and click (16) | out | jack | mono; balancing not stated | before the faders |
| IO3 | Trigger in 1–5 | in | jack | pulse | see [midi-documented.md](https://wiki.jamtronix.com/linndrum/midi-documented/index.md#messages) |
| IO4 | Trigger out | out | jack | 5 V pulse | |
| IO5 | Sync in, out | in, out | jack | 0–5 V, 48 per quarter note | |
| IO6 | Cassette in, out | in, out | jack | data | patterns and songs |
| IO7 | CV in 1–2 | in | jack | 0–5 V | tuning |
| IO8 | Remote play/stop | in | jack | footswitch | |
| IO9 | Mains | in | cable | 90–135 V AC; internally switchable to 180–270 V AC | |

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

Three converters make all the sounds. The Z80 says "start" and how loud. Everything after them is analogue.

```mermaid
flowchart LR
  keys([buttons, triggers, tape]):::ext -.-> cpu["Z80, 2 MHz"]:::dig
  cpu -.-> a & s & t
  a["8 drums taking turns: one clock, sample EPROMs"]:::dig --> ad["AM6070, then a sample-and-hold each"]:::conv --> f1["bass filter, hi-hat amplifier, the rest plain"]:::ana --> mix
  s["snare or sidestick: own clock, EPROMs"]:::dig --> sd["AM6070"]:::conv --> f2["smoothing"]:::ana --> mix
  t["a tom or a conga: own clock, EPROMs"]:::dig --> td["AM6070"]:::conv --> f3["CEM3320, opens and closes on each hit"]:::ana --> mix
  pots([tuning knobs, CV in]):::ext -.-> s & t
  mix["mixer: volume and pan sliders"]:::ana --> out([left, right]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Each drum also goes straight to its own socket, before the faders.

### Logical: inside the Z80, stock firmware

The program makes no sound except the beep.

```mermaid
flowchart LR
  subgraph CPU["Z80 program"]
    direction LR
    p["98 patterns, 49 songs, 48 steps a quarter note"]:::dig -.-> t["10 drum starts, loudness"]:::dig
    r["recording, error correct, timing A–F"]:::dig -.-> p
    f["cassette storage"]:::dig -.-> p
    bp["beep"]:::dig
  end
  sy([tempo clock or sync in]):::ext -.-> p
  t -.-> g["drum circuits"]:::dig
  bp --> c["click circuit"]:::ana
  class CPU box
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
| K1 | The shared eight | bass, cabasa, tambourine, claps, cowbell, hi-hat, ride and crash. One converter plays a sample of each in turn; a switch and eight sample-and-holds separate them again | digital, converter, analogue | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K2 | Clocks | 74LS627 oscillators: one for the shared eight (set by a trimmer on the board), one for snare and sidestick, one for toms and congas | analogue | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K3 | Tuning | snare by a knob, toms and congas by five; the other drums are fixed | analogue | documented |
| K4 | Converters | three AM6070, 8-bit companding and multiplying: the reference current sets the loudness | converter | documented |
| K5 | Bass filter | CEM3320 low-pass, about 1.4 kHz at rest, opened wide by each hit and closing again | analogue | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K6 | Tom and conga filter | CEM3320 low-pass, from about 650 Hz to 46 kHz in the same way | analogue | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K7 | Hi-hat | a looping sample through a CEM3360 amplifier with an open or closed decay; a knob sets the closed one | analogue | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K8 | Smoothing | about 16 kHz on the shared drums' own outputs, 24 kHz on snare and sidestick | analogue | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K9 | Who cuts whom | snare and sidestick can't sound together; of the toms and congas only one at a time | digital | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| K10 | Click, beep | click from a 556, beep from the CPU | analogue; digital | documented |
| K11 | Mixer | volume and pan sliders, 4558 op-amps | analogue | documented |
| K12 | Oscillators, LFO, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80, 2 MHz (4 MHz ÷ 2) | documented |
| P2 | Program memory | 8 KB: two 2732 EPROMs, U14 (A) and U13 (B) | documented; code |
| P3 | Pattern memory | 8 KB: four 6116 RAMs, battery-backed | documented |
| P4 | Sound engine | samples in EPROM through three converters; no sound chip | documented |
| P5 | Sample rate | 28 to 35 kHz (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) | reported ([Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) |
| P6 | Voices | 10 at once; [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum) says 12 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| P7 | Sounds | 15, and click: bass, snare, sidestick, hi-hat open and closed, three toms, two congas, ride, crash, cabasa, tambourine, cowbell, claps | documented |
| P8 | Patterns, songs | 49 described, 98 held; 49 songs of 99 steps | documented; code |
| P9 | Built | about 5,000 (reported: [Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) | reported ([Wikipedia](https://en.wikipedia.org/wiki/LinnDrum)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80A | CPU | — | documented |
| H2 | 2 × 2732 | program | `0x0000`, `0x1000` | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| H3 | 4 × HM6116 | RAM | `0x2000`–`0x3FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code |
| H4 | sample EPROMs, 4 KB each | bass, cabasa, tambourine, claps, cowbell, snare, sidestick: one each. Tom: two. Conga: two. Hi-hat: four. Ride, crash: eight each | not on the CPU's bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code (sizes) |
| H5 | 3 × AM6070 | converters | — | documented |
| H6 | 2 × CEM3320, 1 × CEM3360 | filters, hi-hat amplifier | — | documented |
| H7 | 74LS627 | sample clocks | — | documented |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x1FFF` | program, except A2 and A3 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code |
| A2 | `0x1F80`–`0x1FBF` | outputs and inputs: displays, lights, drum starts | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| A3 | `0x1FC0`–`0x1FFF` | key matrix; 3.1 reads its rows from `0x1FC1` up | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)); code |
| A4 | `0x2000`–`0x3FFF` | RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)) |
| A5 | `0x2002` | current pattern, 0 to 97 | code |
| A6 | `0x20ED` | top of the stack | code |
| A7 | `0x20EF` up | patterns and songs ([layout](https://wiki.jamtronix.com/linndrum/file-formats/index.md#memory-layout)) | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)); code |
| A8 | `0x4000` | 3.1 writes a test byte here and notes whether it stays | code |
| A9 | `0x2020`, `0x2021` | countdown and digit for the [held second digit](https://wiki.jamtronix.com/linndrum/midi-undocumented/index.md#messages) | code |

Address lines 14 and 15 go nowhere, so everything repeats every 16 KB (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp)). The program uses this: 3.1 calls its own routines
at `0x8000` up, and 2.1 its ports at `0xDFxx` (code).

## Sources

The LinnDrum service manual and owner's manual; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/linn/linndrum.cpp), whose driver describes the analogue circuits in detail. Full list in [sources.md](https://wiki.jamtronix.com/linndrum/sources/index.md).
