# TT-606: hardware

**Not studied.** No firmware image was read and the unit has not been opened, so there is no CPU, chip list or
memory map here yet.

## I/O

All rows: documented (TT-606 / TT-78 manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | jack (size not stated) | mono (balance not stated) | main mix |
| IO2 | PHONES | out | jack (size not stated) | stereo (unbalanced/balanced not stated) | amplified |
| IO3 | Instrument outputs | out | 3.5 mm TS | mono unbalanced, each | one per voice or submix (number not stated); a plug removes it from the mix |
| IO4 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO5 | MIDI OUT/THRU | out, thru | 5-pin DIN | MIDI | rear switch picks out or thru |
| IO6 | Power (9 V DC) | in | DC barrel (9 V) | power | centre negative, 300 mA or more |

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

The maker describes analogue voices under a digital sequencer. The unit has not been opened, so no chip is identified and this is drawn from the manual and MIDI traffic.

```mermaid
flowchart LR
  ctl(["panel, MIDI IN"]):::ext -.-> mcu["controller, not identified"]:::dig
  mcu -.->|"triggers, tone settings"| v["nine analogue voices"]:::ana
  v --> mix["level knobs, mixer"]:::ana --> out(["Output, Phones"]):::ext
  v --> ind(["Instrument outputs"]):::ext
  mcu -.->|"OUT position"| mo(["MIDI OUT, THRU"]):::ext
  ctl -.->|"THRU position: a copy of MIDI IN"| mo
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the controller, stock firmware

RezOSDrum's program has not been read. The boxes are its documented functions, not its code.

```mermaid
flowchart LR
  subgraph MCU["controller, RezOSDrum"]
    direction LR
    seq["sequencer, accent, flam, roll, shuffle"]:::dig
    nu["Nuance: tempo-synced LFO on each voice's tone"]:::dig
    midi["MIDI notes and CCs"]:::dig
  end
  seq -.-> v["analogue voices"]:::ana
  nu -.-> v
  midi -.-> v
  class MCU box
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
| BL1 | Sound source | nine voices: BD, SD, LT, HT, CY, OH, CH, RS, CP; their circuits are not traced | analogue | documented (manual) |
| BL2 | Tone | one tone setting per voice: tuning, snare snap, decay, hat tuning, rim timbre, clap density | analogue, set by the controller or knob | documented (manual) |
| BL3 | How settings reach the voices | whether by converter, digital potentiometer or switching is not known | not known | inferred |
| BL4 | LFO | Nuance moves a voice's tone in time with the tempo | digital, controller | documented (manual) |
| BL5 | Effects, drive | none documented | — | documented (manual) |
| BL6 | Controller | chip not identified | digital | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Voices | analogue 606-style: BD, SD, LT, HT, CY, OH, CH, RS, CP | documented |
| H2 | Outputs | a mono main output; an amplified stereo headphone jack; 3.5 mm per-voice (or submix) outputs, each removing its voice from the main mix when plugged | documented |
| H3 | Memory | 64 patterns (4 pages × 16), 1–64 steps each with a fill; 9 tracks of up to 240 bars; kits | documented |
| H4 | MIDI | DIN IN; DIN OUT/THRU (rear switch) | documented |

## Chips

Not identified.

## Memory map

Not determined.

## Sources

| ID | Source | Used for |
|---|---|---|
| Z1 | Cyclone Analogic, TT-606 / TT-78 manual | H1–H4 |

Details in [sources.md](https://wiki.jamtronix.com/tt606/sources/index.md).
