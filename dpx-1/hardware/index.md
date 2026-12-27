# Oberheim DPX-1: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | AUDIO OUT (mono) | out | 1/4" jack | mono unbalanced, up to 10 V peak to peak into 10 kΩ | muted at power-off |
| IO2 | Individual voice outputs 1–8 | out | 1/4" jack | mono unbalanced each, about 1.2 V peak to peak | option, on a back-panel plate with the CD-ROM port; not muted at power-off |
| IO3 | CD-ROM | in, out | DB-9 | to Optical Media International's CDS3 drive | option, same plate |
| IO4 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | |
| IO5 | Disk drives | in, out | built in | one 3.5" (double-sided, double-density), one 5.25" | the 3.5" is read first |
| IO6 | Mains | in | IEC, voltage select | AC, 95–130 V or 200–240 V | |

All documented ([owner's manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Owner%20Manual.pdf),
[addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)).
How the HDX-20 hard disk connects is not stated in either.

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

Digital up to the voice converters, analogue after. Only the processor, the EPROM sockets, an SSM2013 and the per-voice
output points are named in the documents seen; the rest is from the manuals' descriptions.

```mermaid
flowchart LR
  d([3.5" and 5.25" drives]):::ext -.-> cpu["68000 processor"]:::dig
  m([MIDI, CD-ROM]):::ext -.-> cpu
  rom["2 EPROMs, H and L"]:::dig -.-> cpu
  cpu -.-> ram["sample RAM, 1 MB"]:::dig
  ram --> v["8 voices, 12-bit"]:::dig --> dac["D/A per voice"]:::conv --> f["filter, VCA"]:::ana
  f --> mix["mix"]:::ana --> o([mono out]):::ext
  f --> ivo([8 voice outputs, option]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The converter and filter boxes are inferred: the documents give a filter per sound and eight voice signals on the
analogue board, but name no converter or filter chip.

### Logical: inside the 68000, stock firmware

```mermaid
flowchart LR
  subgraph CPU["68000 program"]
    direction LR
    ld["disk loader: E-II, P2000, Mirage, S900, DPX"]:::dig --> cv["convert to 12-bit linear"]:::dig --> map["presets, key maps, voice assignment"]:::dig
    mi["MIDI in, sample dump"]:::dig -.-> map
  end
  map -.-> v["voice playback, filter, envelopes"]:::dig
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
| K1 | Loading | reads another sampler's disk, works out its format in about a second, converts all samples to 12-bit linear and rebuilds the presets, key maps and per-sample filter settings | digital (68000) | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| K2 | Voices | eight; four in Dual Oscillator mode, which Mirage sounds using two oscillators need | digital | documented |
| K3 | Filter | one setting per sample from the source disk; Filter Limit stops it opening past the Mirage's own setting; from 2.1 a brightness offset | analogue (inferred) | documented |
| K4 | Envelopes | as the source disk sets them | — | documented |
| K5 | Prophet 2000 stack mode | not implemented | — | reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| K6 | Sampling | none: playback only | — | documented |
| K7 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68000 | documented (service manual, ECO 1117 drawing) |
| P2 | Program memory | two 28-pin EPROMs, H in socket U413 and L in U310 (high and low bytes, inferred) | documented |
| P3 | Sample memory | 1 MB, 512 K 12-bit samples | documented |
| P4 | Voices | 8 | documented |
| P5 | Resolution | 12-bit linear after conversion | documented |
| P6 | Audio | 80 dB signal to noise, 72 dB dynamic range | documented |
| P7 | Display | two digits with decimal points; LEDs for the six functions, BUSY and ERROR | documented |
| P8 | HDX-20 | an Oberheim rack SCSI hard disk, 20 MB in 19 banks, supported from 2.1 | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68000 | CPU | — | documented (service manual) |
| H2 | 2 × 28-pin EPROM | program, labelled "DPX-1 x.x H" and "x.x L" | U413, U310 | documented (service manual) |
| H3 | SSM2013 | at U102, a VCA; a change order adds parts to stabilise it | U102 | documented (service manual) |

## Memory map

Not known.

## Sources

The DPX-1 owner's manual, the 2.1/2.2 addendum and the service manual with its engineering change orders. Details in [sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md).
