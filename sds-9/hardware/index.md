# Simmons SDS 9: hardware

From an [owner's redrawn schematic set](https://archive.org/details/sm_SDS9-schematics) (2004–2006: power supply,
computer, pad inputs, input multiplexer, two CV demultiplexers, MIDI, each voice, outputs), which this page tags
reported, and the [user guide](https://www.manualslib.com/manual/1062380/Simmons-Sds-9.html) and reviews (documented and
reported). Simmons's own service schematics cover only the power supply, by the set's introduction (reported).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Trigger inputs, channels 1–5 (bass, snare, three toms) | in | 1/4" jacks; snare a stereo jack | pad piezos; the snare's stereo lead carries head and rim, a mono lead loses the rim | documented |
| IO2 | Individual outputs | out | 1/4" jacks | mono, one per drum; the snare's is a stereo jack: snare and rim apart, or mixed on a mono lead | documented |
| IO3 | Mix output | out | 1/4" jack | mono mix of all five drums, by the individual level controls and the mix level | documented |
| IO4 | Stereo output | out | 1/4" stereo jack | a stereo mix | documented |
| IO5 | Headphones | out | 1/4" stereo jack | 600 Ω phones recommended | documented |
| IO6 | Foot Select | in | 1/4" jack | footswitch, wired as the kit select button | documented |
| IO7 | MIDI IN, OUT | in; out | 5-pin DIN | MIDI, on the 8031's serial port | documented; reported (the 8031) |
| IO8 | Tape In, Out | in; out | jacks | cassette dump of kits and settings | documented |
| IO9 | Trigger inputs for sequencers | in | not stated | for non-MIDI drum programmers | reported ([Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117)) |
| IO10 | Mains | in | three-core lead | 240, 220, 115 or 100 V as labelled; earthed | documented |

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

The computer and converters are digital; the toms, filters, envelopes and mixing are analogue. From the
[owner's schematic](https://archive.org/details/sm_SDS9-schematics) (reported).

```mermaid
flowchart LR
  pads([5 pads, 7 knobs]):::ext --> adc["4067 mux, ZN427 ADC"]:::conv -.-> cpu["8031, 12 MHz; 27128; 6116"]:::dig
  panel([buttons, display, MIDI, tape]):::ext -.-> cpu
  cpu -.-> dac["ZN428 DAC, 4051 demuxes, S&H"]:::conv
  dac -.-> toms["3 analogue tom voices"]:::ana
  dac --> bass["bass: software audio, filter"]:::ana
  cpu -.-> snare["snare and rim: counters, sound EPROMs, DAC0800"]:::conv
  toms --> mix["outputs and mixing"]:::ana
  bass --> mix
  snare --> mix
  mix --> outs([outputs, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 8031, stock firmware

```mermaid
flowchart LR
  hit([pad hit level]):::ext -.-> kit["kit: per-drum parameters"]:::dig
  kit -.-> cv["control voltages: pitch, sweep, decay, balance"]:::dig
  kit -.-> trig["trigger pulses, 2-skin switch"]:::dig
  kit --> bass["bass thump and click samples to the DAC"]:::conv
  kit -.-> echo["echo: retriggers at lower levels"]:::dig
  kit -.-> midi["MIDI notes out"]:::dig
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
| K1 | Bass drum | "thump" and "click" with amount, pitch and length; produced by the CPU through the DAC, then a filter | digital, the 8031 and ZN428 | documented; reported (the path: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| K2 | Snare, rim, cross-stick | 8-bit samples from EPROM played by a voltage-controlled clock and counters into a DAC0800; filter pitch, resonance and sweep, sample pitch and bend, decay, snare/rim balance; two rim sounds, A and B, picked by a PROM Select control. [Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359) puts A and B on one rim EPROM; the schematic draws the rim player with two sockets, IC29 and IC30, the rim-select line choosing between them | analogue clock and envelope, 8-bit converter | documented (the controls); reported (one EPROM: the review; two: the [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| K3 | Toms | analogue: filter pitch and sweep, tone pitch, bend, decay, noise/tone balance, click; a second, unrelated tone for a double-headed sound; Copy Tom copies the high tom to the others at lower pitches | analogue | documented; reported (a CEM3394 on each tom voice, the high tom's at IC36: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| K4 | Echo | repeats retrigger the drum at falling levels, counted from the last hit, so they stay in time | the 8031 | reported ([Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117)) |
| K5 | Noise | a transistor noise source into an LM301 | analogue | reported |
| K6 | Clock | a 555 at about 1 kHz: the CPU's interrupt, and a sawtooth used by the envelopes | analogue | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Intel 8031, 12 MHz crystal | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| P2 | Program memory | 27128 EPROM, 16 KB | reported |
| P3 | RAM | 6116, 2 KB, backed by a 3.6 V battery | reported |
| P4 | Sound EPROMs | snare and rim: 2764 or 27128 (8 or 16 KB) by a switch, behind a hatch on top of the unit | documented; reported (the parts) |
| P5 | Kits | 20 factory (banks A–D × 5) and 20 user | documented |
| P6 | Display | one 7-segment digit for the kit, LEDs for bank and mode | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8031 (IC46) | CPU; serial port for MIDI | — | reported |
| H2 | 27128 (IC47) | program EPROM | program space | reported |
| H3 | 6116 (IC48) | battery-backed RAM | not decoded | reported |
| H4 | 74LS373 (IC57) | address latch | — | reported |
| H5 | 74LS138 (IC70) | address decoder for the I/O devices | — | reported |
| H6 | 8255 (IC45) | port A the LEDs for each channel's programme (D9–D19) and the prog and midi mode LEDs (D2, D3), port B the 7-segment display, port C the buttons (five function keys, MODE, BANK SELECT, KIT SELECT and the footswitch) | not decoded | reported |
| H7 | 74LS374 (IC59) | output latch: LEDs D20–D23 (marked not fitted on the schematic), 2-skin on/off, bass trigger, tape disable; the play and bank A–D LEDs hang on the 8031's port 1 | not decoded | reported |
| H8 | 4067 (IC50), 74LS175 (IC51), ZN427 (IC54) | input multiplexer, its address latch, 8-bit ADC: six hit levels and seven knobs | not decoded | reported |
| H9 | ZN428 (IC60), 74LS374 (IC58), 74LS156 (IC61), 4051 × 5 (IC64–IC68) | 8-bit DAC and the demultiplexers that hold its outputs as control voltages | not decoded | reported |
| H10 | 4024, 4040, 2764/27128 (IC25), DAC0800 (IC26) | snare voice; the rim voice the same, with two sound EPROMs (IC29, IC30) and a DAC0800 (IC31) | — | reported |

## Memory map

Not decoded. The schematic gives the decoder (a 74LS138 on the 8031's address and control lines) and the devices on
it, but no addresses were worked out from it here.

## Sources

An owner's redrawn schematic set, the user guide and reviews. Full list in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md).
