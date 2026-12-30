# Linn LM-1: hardware

Three versions. Version 1 has its master volume at the top left; version 2 is a redesign with the volume at the top centre; version 3 is
version 2 without the clock rate switch, the record/safe switch, External Clock In and the low-level mixer outputs (documented).

## I/O

All rows: documented (instruction manual D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Left, Right (Mixer Output HI) | out | jack | mono unbalanced each | the stereo mix |
| IO2 | Mixer Output LO, left and right | out | jack | mono unbalanced each | versions 1 and 2 |
| IO3 | One output per drum (12) | out | jack | mono unbalanced | before the mixer; 1 kΩ, 10 V peak to peak |
| IO4 | Click | out | jack | mono unbalanced | versions 2 and 3 |
| IO5 | Tape Storage To, From | out, in | jack | FSK tones | patterns and chains |
| IO6 | Tape Sync To, From | out, in | jack | FSK tones | see [midi-documented.md](https://wiki.jamtronix.com/lm-1/midi-documented/index.md#messages) |
| IO7 | Internal Clock Out | out | jack | 0 to +15 V pulses | |
| IO8 | External Clock In | in | jack | pulses, level not stated | versions 1 and 2 |
| IO9 | Remote Play/Stop | in | jack | switch to ground | |
| IO10 | Mains | in | cable | 105–130 V AC, 50–60 Hz | can be rewired inside for 220 V |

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

Samples and counters are digital; from each drum's converter onwards everything is analogue. The Z80 only says "start" and how loud. This
is version 2 and 3:

```mermaid
flowchart LR
  keys([buttons, tempo]):::ext -.-> cpu["Z80, 1.79 MHz"]:::dig
  tape([tape, clock, footswitch]):::ext -.-> cpu
  cpu -.-> a & b & h
  pots([pitch knob per drum]):::ext -.-> a & b & h
  a["6 plain drums: own clock, counter, 2716s"]:::dig --> ad["AM6070 each"]:::conv --> mix
  b["bass; toms and congas: own clock, counter, 2716s"]:::dig --> bd["AM6070 each"]:::conv --> f["CEM3320 low-pass, falling cutoff"]:::ana --> mix
  h["hi-hat: own clock, looping counter, 2716s"]:::dig --> hd["AM6070"]:::conv --> mix
  env["hi-hat envelope"]:::ana -.->|"reference current"| hd
  mix["mixer: faders, 3-way pan"]:::ana --> out([left, right]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Each drum also goes straight to its own socket, before the mixer. **Version 1** is the same without the filters, and with toms and congas on
separate generators:

```mermaid
flowchart LR
  cpu["Z80"]:::dig -.-> a & h
  a["9 drums: own clock, counter, 2716s"]:::dig --> ad["AM6070 each"]:::conv --> op["op-amp, smoothing"]:::ana --> mix["mixer"]:::ana --> out([left, right]):::ext
  h["hi-hat: looping counter, 2716s"]:::dig --> hd["AM6070"]:::conv --> op
  env["hi-hat envelope"]:::ana -.-> hd
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Z80, stock firmware

The program makes no sound except the beep. This is what the manuals describe; the v3.1 code agrees at this level: it writes the drum starts, the displays and the lights, and reads the switches, all as memory ([memory map](#memory-map)).

```mermaid
flowchart LR
  subgraph CPU["Z80 program"]
    direction LR
    s["patterns, chains, 48 steps a quarter note"]:::dig -.-> t["drum start and loudness"]:::dig
    r["recording, auto-correct, shuffle"]:::dig -.-> s
    f["tape storage"]:::dig -.-> s
    bp["beep"]:::dig
  end
  osc([tempo oscillator, tape sync]):::ext -.-> s
  t -.-> g["drum generators"]:::dig
  bp --> c["click circuit"]:::ana
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known for the LM-1 itself.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Pitch | one oscillator per drum sets how fast its samples are read, over about an octave. XR2206 in version 1, 556 in 2 and 3 | analogue oscillator clocking digital parts | documented |
| K2 | Address counter | 74LS393s count through the chip and stop at the end | digital | documented |
| K3 | Samples | 2,048 bytes for the short drums, 4,096 (two 2716s) for the long ones | digital | documented |
| K4 | Converter | AM6070, one per generator: 8-bit companding, and multiplying, so its reference current sets the loudness | converter | documented |
| K5 | Loudness | two levels on bass, snare, hi-hat, cabasa and tambourine; one on the rest | converter's reference | documented |
| K6 | Filter | none in version 1. In 2 and 3, a CEM3320, 24 dB an octave, on the bass and on toms and congas; the cutoff starts high and falls after each hit | analogue | documented |
| K7 | Hi-hat envelope | the sample runs in a loop; open and closed are two decay rates of an analogue envelope. The closed one has a decay knob | analogue | documented |
| K8 | Toms and congas (2, 3) | one generator, four pitch knobs, four outputs, switched by CMOS switches: only one of the four sounds at a time | digital, then analogue | documented |
| K9 | Click | fixed pulses, loud and soft, from a 556 | analogue | documented |
| K10 | Mixer | 13 faders, left, centre and right switches, op-amps | analogue | documented |
| K11 | Oscillators, LFO, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80 at about 1.79 MHz: 14.318 MHz ÷ 8 (version 1), 3.57 MHz ÷ 2 (versions 2, 3) | documented |
| P2 | Program memory | 6 KB: three 2716 EPROMs | documented |
| P3 | Pattern memory | 4 KB CMOS RAM, sockets for 4 KB more, kept by NiCd cells | documented |
| P4 | Sound engine | samples in EPROM, one converter per generator; no sound chip | documented |
| P5 | Sample rate | 28 kHz (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)); in fact it varies with each pitch knob | reported ([Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)); documented |
| P6 | Voices | 10 generators in version 1, 9 in 2 and 3 | documented |
| P7 | Sounds | 12 drums on 18 buttons: bass, snare, hi-hat, cabasa, tambourine, two toms, two congas, cowbell, clave, claps. No cymbals | documented |
| P8 | Patterns | 100, and 8 chains of 99 links | documented |
| P9 | Built | 525 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)) | reported ([Wikipedia](https://en.wikipedia.org/wiki/Linn_LM-1)) |

## Chips

Version 2 and 3.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 (µPD780C) | CPU | — | documented |
| H2 | 3 × 2716 | program | `0x0000`, and again at `0x8000` | documented; the addresses code |
| H3 | 8 or 16 × HM6504 (4K × 1) | RAM | `0xA000` | documented; the address inferred from the code |
| H4 | 2716s, one or two per generator | samples | not on the CPU's bus | documented |
| H5 | AM6070 × 9 | converters | — | documented |
| H6 | CEM3320 × 2 | filters for bass; toms and congas | — | documented |
| H7 | XR2206 × 2 | tempo oscillator; tape tones | — | documented |
| H8 | XR2211 × 2 | decoding tape storage and tape sync | — | documented |

## Memory map

The I/O addresses are reported by [joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h), whose rebuild runs the original program; the v3.1 code reads or
writes each of them as the row says (code). The program has no `IN` or `OUT` instruction, so all of its I/O is these memory addresses (code).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x17FF`, and the same at `0x8000`–`0x97FF` | program. The reset at `0x0000` calls `0x812D` at once, and all routines but the reset are at `0x8xxx`–`0x9xxx`: the program runs from the second copy | documented (size); code |
| A2 | `0xA000` up | RAM, kept by the NiCd cells ([P3](#P3)); the stack starts at `0xA07C` in v3.1, which keeps a copy of the `0xD802` byte at `0xA016` | code; documented for the NiCd cells; reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h)) for `0xA016`; the base inferred |
| A3 | `0xD800`, `0xD801` | write: pattern and link displays, two decimal digits each | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h)); code (written, after a binary-to-decimal routine) |
| A4 | `0xD802` | write: lights, beep (bit 4), clock out (bit 5), tape tone (bit 6), drum data enable (bit 7, active low) | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h)); code (written in one place, from the copy at `0xA016`) |
| A5 | `0xD803` | read: tempo clock (bit 0), footswitch (1), record/safe (2), tape in (3), clock rate switch (4–7) | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h)); code (read in eight places; bits 0, 1 and 2 tested, the top bits shifted down) |
| A6 | `0xD804`–`0xD80E` | write: start bass, snare, hi-hat, claps, cabasa, tambourine, toms, congas, cowbell, clave, click | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h)); code (a pointer from `0xD804`; `0xD80E` also written alone) |
| A7 | `0xD80F` | write: shuffle and auto-correct lights | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Bus.h)); code (written in the same routine as `0xD802`) |

### RAM variables in v3.1

| ID | Address | Contents | Tag |
|---|---|---|---|
| M1 | `0xA001` | sequencer status: chain on (bit 0), recording (bit 1), playing (bit 2); cleared at start-up | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Patches.h)); code (cleared) |
| M2 | `0xA002` | the pattern selected, 0 to 99 in binary; the keypad stores it at `0x848D` and the main loop shows it from `0x85CE` | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Patches.h)); code (both places checked) |
| M3 | `0xA016` | the copy of the `0xD802` byte ([A4](#A4)) | code; reported |
| M4 | `0xA035` | `0x5A` once the pattern memory has been started ([B3](https://wiki.jamtronix.com/lm-1/boot-and-firmware/index.md#B3)) | code |
| M5 | `0xA07E` up | where each pattern starts, two bytes each; the set-up code writes `0xA468` as the first | reported ([joebritt/luma1](https://github.com/joebritt/luma1/blob/main/TeensyCode/Luma1/LM_Z80Patches.h)); code (the first entry) |

## Sources

The LM-1 service manual (text, parts list and both sets of schematics) and instruction manual; [joebritt/luma1](https://github.com/joebritt/luma1) for addresses; our reading of the v3.1 image. Details in
[sources.md](https://wiki.jamtronix.com/lm-1/sources/index.md).
