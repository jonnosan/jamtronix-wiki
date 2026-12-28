# Akai SG01: hardware

No schematic or service manual is known to exist in public (reported: [polynominal](https://www.polynominal.com/akai-sg01k/)).
The chips come from owners' pages; the sockets from [Sound On Sound's review](https://www.soundonsound.com/reviews/akai-sg01v)
and the same pages. There is no memory map.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Outputs L, R | out | two 1/4" jacks (SG01v, SG01p); stereo RCA on the SG01k | mono each; balancing not stated | reported |
| IO2 | Headphones | out | stereo mini jack | stereo | reported |
| IO3 | Input (SG01k) | in | stereo RCA | monitor through only | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |
| IO4 | MIDI In, Out, Thru | in, out | 5-pin DIN | MIDI | reported |
| IO5 | RS-232 (SG01k) | in, out | not stated | serial to a computer, needs a driver | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |
| IO6 | Power | in | barrel jack | 10 V DC, centre positive | reported ([polynominal](https://www.polynominal.com/akai-sg01v/)) |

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

All digital up to the DAC (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)).

```mermaid
flowchart LR
  io([7 buttons, MIDI, RS-232]):::ext -.-> cpu["NEC µPD70236 (V53)"]:::dig
  cpu -.-> asic["L7A0986 ASIC"]:::dig
  cpu -.-> dsp["L7A1045 voice DSP"]:::dig
  rom["PCM ROM, 6-8 MB"]:::dig --> dsp
  dsp --> dac["NEC µPD63210GT DAC"]:::conv --> out([outputs, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the L7A1045, stock firmware

A sample voice through a resonant filter and envelope, as the review describes it; the chip's use here is not studied.

```mermaid
flowchart LR
  w["waveform from ROM, short loops"]:::dig --> f["24 dB/oct resonant filter"]:::dig --> e["envelope, modulation"]:::dig --> r["reverb (16 types)"]:::dig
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
| K1 | Voices | 32 sample voices, 30 with the reverb on | digital | reported |
| K2 | Filter | digital, 24 dB/octave, resonant | digital | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)) |
| K3 | Reverb | 16 types | digital, which chip not known | reported |
| K4 | Output | one DAC | converter | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC µPD70236 (V53), clock not stated | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |
| P2 | Program memory | not known | — |
| P3 | Sample ROM | 8 MB, 128 waves (SG01k, SG01p); 6 MB, 256 waves (SG01v, by [Wikipedia](https://en.wikipedia.org/wiki/Akai_SG01v)) | reported |
| P4 | Sound engine | L7A1045 DSP and L7A0986 ASIC; 32 voices, 16 parts | reported |
| P5 | Display | three-digit seven-segment LED | reported |
| P6 | Size | half-rack, 1U; 214 mm wide | reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_SG01v)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC µPD70236 (V53) | CPU | — | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |
| H2 | Akai L7A1045 | voice DSP | — | reported |
| H3 | Akai L7A0986 | ASIC, role not known | — | reported |
| H4 | NEC µPD63210GT | DAC | — | reported |
| H5 | CR2032 | battery for settings | — | reported |

## Memory map

Not known.

## Sources

Owners' pages and a review; see [sources.md](https://wiki.jamtronix.com/sg01/sources/index.md).
