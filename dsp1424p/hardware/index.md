# Behringer Ultramizer Pro DSP1424P: hardware

No service manual, schematic or board photo was used. Connectors and specifications are from the
[user's manual](https://www.manualsdir.com/manuals/55236/behringer-dsp1424p.html); what is inside is inferred from its
relatives.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and 1/4" TRS | two mono balanced inputs, servo-balanced, RF-filtered; 60 kΩ balanced; −10 dBV or +4 dBu by a switch; +16 dBu maximum | an unbalanced plug is made up by 6 dB automatically (documented) |
| IO2 | Outputs L, R | out | XLR and 1/4" TRS | two mono balanced outputs, servo-balanced, 60 Ω | documented |
| IO3 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI, In opto-isolated | documented |
| IO4 | Mains | in | IEC socket, fuse holder as voltage selector | 100–120 or 200–240 V AC by model, 10 W | documented |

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

Analogue to the converters, digital between them. The controller and DSP are not identified; the boxes marked
"as DSP1000P" are a guess from the shared MIDI menu and sample rate.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> pre["servo-balanced input, 4580 op-amps"]:::ana --> adc["24-bit sigma-delta ADC"]:::conv
  adc --> dsp["24-bit DSP, 46.875 kHz (as DSP1000P?)"]:::dig --> dac["24-bit DAC"]:::conv --> outs([Outputs L, R]):::ext
  panel([keys, jog wheel, MIDI]):::ext -.-> mcu["controller, EPROM (as DSP1000P?)"]:::dig
  mcu -.-> dsp
  mcu -.-> led["2½-digit LED display, meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The processing as the manual describes it (documented).

```mermaid
flowchart LR
  in["input"]:::conv --> den["denoiser"]:::dig --> split["crossover, 20 Hz to 20 kHz"]:::dig
  split --> lo["low band compressor, super bass"]:::dig --> sum["sum, 3D width"]:::dig
  split --> hi["high band compressor, exciter"]:::dig --> sum
  sum --> lim["output limiter, Max. Out Level"]:::dig --> out["output"]:::conv
  ultra["Ultramizer: density, speed, range"]:::dig -.-> lo
  ultra -.-> hi
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The order of the blocks is our reading of the manual, not a diagram from it (inferred).

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Two-band dynamics | a crossover in 31 ISO steps; each band compressed; 20 Hz or 20 kHz make it a single-band unit | digital | documented |
| K2 | Ultramizer | adjusts the compressors to a target density and lifts the level up to Max. Out Level, by speed and range | digital | documented |
| K3 | Exciter, super bass | high band from 4–12 kHz, low band up to 50–150 Hz; each band can be muted for listening | digital | documented |
| K4 | Denoiser | an adaptive gate, −90 to 0 dB, with a sensitivity | digital | documented |
| K5 | Converters | 24-bit sigma-delta, 64/128× oversampling, 46.875 kHz | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controller | not identified; by the shared MIDI menu, very probably the DSP1000P's kind of 8051-family part | inferred |
| P2 | DSP | a 24-bit DSP the manual calls dual-engine; part not named; 46.875 kHz is the DSP1000P's TMS57002 rate | documented; inferred (the relation) |
| P3 | Memory | 50 user presets | documented |
| P4 | Display | 2½-digit LED display with unit LEDs and gain-reduction bars | documented |
| P5 | Audio | 20 Hz–20 kHz ±3 dB; over 94 dB unweighted noise figure | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | controller, not identified | panel, MIDI, presets | — | inferred |
| H2 | DSP, not identified | the processing | — | documented (a 24-bit DSP) |
| H3 | 4580 op-amps | analogue stages | — | documented |

## Memory map

Not known.

## Sources

The user's manual only. Full list in [sources.md](https://wiki.jamtronix.com/dsp1424p/sources/index.md).
