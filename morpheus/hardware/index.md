# E-mu Morpheus and UltraProteus: hardware

No schematic or service manual was found. The chips come from the opened Morpheus in
[Sound On Sound's review of December 1993](https://www.muzines.co.uk/articles/morphology/10809); the UltraProteus from an
owner's page ([polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)). There is
no memory map.

## I/O

All rows: documented (Morpheus operation manual, FI420 Rev. C: Basic Setup), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Outputs, three stereo pairs | out | 6 × 1/4" jack | mono each; balancing not stated | four of them double as effect send and return points |
| IO2 | Headphones (front) | out | jack | stereo | |
| IO3 | MIDI In, Out, Thru | in, out | 5-pin DIN | MIDI | |
| IO4 | Memory card (front) | in, out | credit-card slot (PCMCIA SRAM on the UltraProteus: reported, [polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)) | presets, hyperpresets, midimaps | |
| IO5 | Mains | in | not stated | AC; switches itself between 110 and 220 V | no voltage selector |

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

Digital up to the DACs (reported). Which ASIC does what is not known.

```mermaid
flowchart LR
  io([panel, MIDI, card]):::ext -.-> cpu["68020"]:::dig
  cpu -.-> asic["5 E-mu ASICs, made by AMI"]:::dig
  rom["8 MB sample ROM (16 MB UltraProteus); SIMM socket"]:::dig --> asic
  asic --> fx["ADSP-2115 effects board"]:::dig
  fx --> dac["6 x AD1860, 18-bit"]:::conv --> out([3 stereo outputs, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the ASICs, stock firmware

Program and chip roles unknown; the voice as the manual and reviews describe it.

```mermaid
flowchart LR
  s1["layer 1: sample"]:::dig --> z1["Z-plane filter 1"]:::dig --> mix["crossfade, pan"]:::dig
  s2["layer 2: sample"]:::dig --> z2["Z-plane filter 2"]:::dig --> mix
  cpu["68020: envelopes, function generators, LFOs, morph"]:::dig -.-> z1
  cpu -.-> z2
  mix --> fx["effects A and B"]:::dig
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
| K1 | Voices | 32, each preset up to two layers | digital, ASICs | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| K2 | Z-plane filter | a filter morphed between frames of 14-pole filters (eight frames on a cube: two axes from key and velocity, the third morphed in real time) | digital, which ASIC not known | reported ([Music Technology, Nov 1993](https://www.muzines.co.uk/articles/e-mu-morpheus/7649)) |
| K3 | Effects | two processors, A and B | digital, ADSP-2115 | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| K4 | Outputs | six 18-bit DACs, 39 kHz | converter | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| K5 | Sampling, user samples | none | — | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68020, 68-pin PLCC (UltraProteus: MC68020) | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809), [polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)) |
| P2 | Program memory | not known | — |
| P3 | Sample memory | Morpheus 8 MB (Proteus sound set 7); UltraProteus 16 MB, 484 waves; 16-bit at 39 kHz | reported |
| P4 | Sound engine | 32 voices, 16 parts; five custom ASICs | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| P5 | Memory | 128 ROM and 128 RAM presets, 128 RAM hyperpresets, 16 midimaps; as many again on a card; lithium battery (BR-2330) | reported |
| P6 | Display | backlit LCD | reported |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68020 | CPU | — | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| H2 | 5 × AMI custom ASICs | sound generation and filtering; roles not identified | — | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| H3 | Analog Devices ADSP-2115 | effects, on a piggyback board | — | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| H4 | 6 × AD1860 | 18-bit DACs | — | reported ([Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |

## Memory map

Not known: no schematic, no firmware read, and no emulator maps it.

## Sources

A review's teardown and an owner's page; see [sources.md](https://wiki.jamtronix.com/morpheus/sources/index.md).
