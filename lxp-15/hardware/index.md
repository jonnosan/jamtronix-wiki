# Lexicon LXP-15 and LXP-15 II: hardware

No service manual or schematic was used. The control CPU and its memory are from a read of the 2.00 firmware (code). Connectors and specifications are from the
[LXP-15 II manual](http://www.midimanuals.com/manuals/lexicon/lxp-15ii/owners_manual_english/lxp-15-ii_owners_original.pdf)
(the [LXP-15's](http://www.midimanuals.com/manuals/lexicon/lxp-15/owners_manual_english/lxp-15_owners_original.pdf) agree);
what is inside only from the names of the diagnostics.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | 1/4" TS | two mono unbalanced inputs; −26 dBu minimum; 50 kΩ in stereo, 25 kΩ in mono | either serves mono (documented) |
| IO2 | Outputs L, R | out | 1/4" TS | two mono unbalanced outputs, +4 dBu nominal, 600 Ω | either serves mono (documented) |
| IO3 | Foot controllers 1–5 | in | 1/4" TRS | a latching or momentary switch, an analogue voltage or a 50 kΩ pedal on each | documented |
| IO4 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI | documented |
| IO5 | AC power | in | mains cord | 100, 120, 220 or 240 V AC, 50–60 Hz, 20 W | documented |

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

Analogue to the converters, digital between them. The boxes inside are named after the diagnostics, not after chips.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> adc["16-bit ADC, 31.25 kHz"]:::conv --> master["master processor, its RAM and WCS"]:::dig
  master --> slave["slave processor, its RAM and WCS"]:::dig
  dram["audio DRAM"]:::dig --> master
  master --> dac["16-bit DAC"]:::conv --> outs([Outputs L, R]):::ext
  panel([knobs, keys, pedals 1-5, MIDI]):::ext -.-> host["control: banked ROM, shared RAM, nonvolatile memory"]:::dig
  host -.-> master
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the processors, stock firmware

The algorithms as the manuals list them (LXP-15 II: Delay/Reverb, Pitch/Delay, Gate, Plate, Chorus/Delay).

```mermaid
flowchart LR
  in["inputs"]:::conv --> alg["algorithm: delay, pitch, chorus, EQ, reverb"]:::dig --> lvl["level, mix"]:::dig --> out["outputs"]:::conv
  dyn["Dynamic MIDI patches, envelope follower"]:::dig -.-> alg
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
| K1 | Effects | reverb, pitch shift (+1 to −2 octaves), delays to just over a second, chorus, gate, EQ | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/lexicon-lxp15-ii)) |
| K2 | Control | four patches per program and global patches, from MIDI, pedals and (II) an envelope follower | digital | documented |
| K3 | Converters | 16-bit linear PCM, 31.25 kHz; wet path 20 Hz–15 kHz | converter | documented |
| K4 | Analogue stages | unbalanced in and out, a four-LED headroom meter | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Control processor | Zilog Z80 (Z80 code throughout; interrupt mode 1 set at reset); clock not found; the diagnostics test a base ROM and ROM banks A and B, shared RAM, nonvolatile memory and interrupts | code; documented (test names) |
| P2 | Audio processors | a master and a slave, each with RAM and a writable control store, and audio DRAM; very probably Lexicon's own DSP, as on the [JamMan](https://wiki.jamtronix.com/jamman/index.md) of the same years | documented (names); inferred (the part) |
| P3 | Memory | 128 presets and 128 user registers | documented |
| P4 | Display | two lines of 40 characters, backlit LCD | documented |
| P5 | Controls | INPUT, OUTPUT, PAGE (16 positions), ADJUST, VIEW, five soft buttons | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 control processor | panel, MIDI, patches | — | code |
| H3 | program EPROM, 64 KB, U45 | two 32 KB banks | 0x0000–0x7FFF | code; reported (U45, the image's file name) |
| H4 | MIDI UART, part not found | MIDI in and out | I/O 0x28 data, 0x29 status | code |
| H2 | master and slave audio processors, not named | the effects | — | documented (names in diagnostics) |

## Memory map

From the 2.00 image (code); 1.31 is laid out the same way.

| ID | Range | What | Tag |
|---|---|---|---|
| M1 | 0x0000–0x7FFF | program ROM, one of two 32 KB banks (the image's first or second half); the first 0x400 bytes are the same in both (0x1000 in 1.31): reset, the RST routines and the interrupt entry | code |
| M2 | 0x8000–0xFFFF | RAM: the stack starts at 0xBC80; working variables around 0xA300–0xA6FF | code |
| M3 | 0xA372 | the interrupt vector: the mode-1 interrupt (RST 38h) jumps through this word; the routine at 0x0032 sets it and re-enables interrupts | code |
| M4 | I/O 0x28, 0x29 | MIDI UART data and status (bit 1 = byte received) | code |
| M5 | I/O 0x80 | written before each read of the UART status; purpose not known | code |
| M6 | I/O 0x20 | cleared at reset; purpose not known | code |

Which half the diagnostics call base, bank A or bank B, and the port that switches banks, are not known.

## Sources

The owner's manuals only. Full list in [sources.md](https://wiki.jamtronix.com/lxp-15/sources/index.md).
