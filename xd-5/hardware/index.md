# Kawai XD-5: hardware

No service manual or schematic was found. Connectors and specifications are from Kawai's
[owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN) and a
[Music Technology review](https://www.muzines.co.uk/articles/kawai-xd5/2168).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT L, R/MONO | out | 1/4" jacks | two mono unbalanced outputs, a stereo pair; R/MONO alone carries the mono mix | documented |
| IO2 | OUTPUT 1–6 | out | six 1/4" jacks | individual outputs, mono, by output patch | documented |
| IO3 | PHONES (front) | out | 1/4" stereo jack | the L and R/MONO signal | documented |
| IO4 | MIDI IN, OUT, THRU | in; out | 5-pin DIN | MIDI | documented |
| IO5 | Card slot (front) | — | Kawai card slot | DC-16 memory cards: 64 singles, 16 kits, 16 output patches | documented |
| IO6 | DC IN | in | power jack from an external AC adaptor | 12 V DC (the panel's DC IN 12V); polarity not stated | documented ([owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN)) |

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

No chip is identified; the boxes are the functions the manual names. Digital filters, so digital up to the converters.

```mermaid
flowchart LR
  midi([MIDI, 31 keys, sliders]):::ext -.-> cpu["CPU, not identified; battery-backed RAM"]:::dig
  card([DC-16 card]):::ext -.-> cpu
  cpu -.-> gen["tone generator: 32 sources, 256 waves"]:::dig
  rom["wave ROM"]:::dig --> gen
  gen --> dac["DACs"]:::conv --> outs([L, R/MONO, 1–6, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the tone generator, stock firmware

```mermaid
flowchart LR
  dco["4 sources: DCO, a PCM or DC wave, auto bend"]:::dig --> dca["DCA: ADSR, velocity"]:::dig --> dcf["2 DCFs: cutoff, resonance, envelope"]:::dig --> sub["submix A–H"]:::dig --> outp["output patch: pan or outputs 1–6"]:::conv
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
| K1 | Sources | four per tone, each a PCM sample (16-bit, 44.1 kHz) or a digital cyclic wave, with coarse, fine, fixed key and key track; ring modulation (AM) between pairs | digital | documented |
| K2 | Source modes | NORMAL: two sources, one filter; TWIN: two such pairs; DOUBLE: four sources into two filters in series | digital | documented |
| K3 | Envelopes | DCA: level, attack, decay, sustain, release, velocity, decay by velocity; DCF: its own ADSR and depth | digital | documented |
| K4 | Filters | two digital filters with cutoff, resonance and velocity depth | digital | documented |
| K5 | Auto bend | a pitch bend at the start, with time, depth and velocity depth | digital | documented |
| K6 | Mixer | output patch: 8 submixes to the stereo pair (panned) or the six individual outputs | digital | documented |
| K7 | Effects | none | — | documented (none listed) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified; the K4's is a NEC µPD78310 at 12 MHz | not known; the K4 reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/kawai/k4.cpp)) |
| P2 | Sound | 16-bit PCM and DC waves, 256 in all (215 PCM, 41 DC) | documented; the split reported ([Music Technology](https://www.muzines.co.uk/articles/kawai-xd5/2168)) |
| P3 | Polyphony | 32 sources: 16 tones in NORMAL, 8 in TWIN or DOUBLE | documented |
| P4 | Memory | 64 single, 16 kit (88 keys each), 16 output patches inside; the same on a card | documented |
| P5 | Display | 16 × 2 backlit LCD | documented |
| P6 | Size, weight | 483 × 218.5 × 88 mm (2U), 2.8 kg | documented |
| P7 | Battery | lithium, for the memory | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | CPU | — | not known |
| H2 | NEC µPD78310; 27C512; three 4 Mbit wave mask ROMs | the K4's CPU, program ROM and wave ROMs: leads for the XD-5, not seen in one | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/kawai/k4.cpp)); the XD-5 link inferred |

## Memory map

Not known.

## Sources

Kawai's owner's manual and a review; MAME's K4 driver for the comparison. Full list in [sources.md](https://wiki.jamtronix.com/xd-5/sources/index.md).
