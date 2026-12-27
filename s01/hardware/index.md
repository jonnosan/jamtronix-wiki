# Akai S01: hardware

## I/O

From the manual's specification page and the reviews. The copy of the specification read is partly garbled; the
reviews settle the number of outputs.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Input | in | 1/4 inch jack (front) | mono, not stated whether balanced | gain switch: high −52 dBm or low −12 dBm; a REC LEVEL knob. Documented |
| IO2 | Output | out | 1/4 inch jack, front and rear | mono, not stated whether balanced | one mixed output, on both panels (reported: [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| IO3 | Headphones | out | stereo 1/4 inch jack (front) | the mono mix, presumably on both channels | documented; the signal inferred |
| IO4 | Foot switch | in | 1/4 inch jack | switch | starts playback or sampling (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01)) |
| IO5 | MIDI IN 1, IN 2, OUT, THRU | in, out | 5-pin DIN | MIDI | one input at a time, chosen by a front-panel switch. Documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| IO6 | Floppy drive | — | 3.5 inch | 2DD, 2HD | documented |
| IO7 | Mains | in | IEC | 120 V, 220–230 V or 240 V AC by region, 15 W | documented |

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

No chip is identified. The manual's signal diagram, restated: an input stage with gain, a 16-bit ADC, sample memory, an
8 times oversampling filter and a DAC, two outputs and headphones (documented).

```mermaid
flowchart LR
  inp([input]):::ext --> pre["input stage, gain switch"]:::ana --> adc["16-bit ADC"]:::conv --> eng["sample playback, 8 voices: chips not identified"]:::dig
  mem["1 MB sample memory, 2 MB with EXM01"]:::dig --> eng
  ctl([keys, knob, floppy, MIDI]):::ext -.-> eng
  eng --> os["8 times oversampling filter"]:::dig --> dac["DAC"]:::conv --> out["output stage"]:::ana --> o([out, headphones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the unknown sound chip, stock firmware

```mermaid
flowchart LR
  subgraph CHIP["playback, program unknown"]
    direction LR
    rd["sample read: start, end, loop or one-shot"]:::dig --> p["pitch: coarse, fine, constant pitch"]:::dig --> a["level, release"]:::dig
  end
  m([MIDI notes, bank keys]):::ext -.-> rd
  a --> o([mono mix]):::ext
  class CHIP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

What the parameters do, from the reviews; how and in which chip is not known.

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit linear at a fixed 32 kHz, mono; a trigger threshold of 0–100, 100 meaning start by hand | converter | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)); documented (16-bit) |
| K2 | Playback | 8 voices, one sample per bank | digital, chip not known | documented |
| K3 | Envelope | level and release only | digital | reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| K4 | Filter, LFO, effects | none; the 8 times oversampling filter is the output filter | — | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/akai/s01)); documented |
| K5 | Loops | on, off or one-shot; set by hand, no crossfade | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| K6 | Mixer | one mono output | — | reported ([Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified | — |
| P2 | Program memory | probably two 27C256 EPROMs (32 KB each): an owner's dump on a public archive is described that way | inferred |
| P3 | Sample memory | 1 MB; 2 MB with the EXM01 board | documented |
| P4 | Sampling time | 15.625 s, 31.25 s expanded (the reviews); the copy of the manual read gives a first figure that does not match | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| P5 | Voices, samples | 8, 8 | documented |
| P6 | Display | three-digit LED display, LEDs in the parameter matrix, four LEDs as a record meter | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
| P7 | Size, weight | 2U, 483 × 88 × 431 mm, 6.7 kg | documented |
| P8 | Price | £699 in 1992; £799 in Akai's February 1993 list | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Music Technology](https://www.muzines.co.uk/articles/akai-3000-series-samplers/2420)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | not identified | CPU | — | — |
| H2 | not identified | sound generation | — | — |

## Memory map

Not known: no schematic, service manual or emulation was found.

## Sources

The S01 operator's manual and the 1992 reviews; no service manual was found. Details in [sources.md](https://wiki.jamtronix.com/s01/sources/index.md).
