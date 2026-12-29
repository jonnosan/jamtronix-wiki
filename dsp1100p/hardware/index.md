# Behringer Feedback Destroyer Pro DSP1100P: hardware

No service manual, schematic or board photo was used. Connectors and specifications are from the
[user's manual](https://archive.org/details/manual_DSP1100P_OM_BEHRINGER_EN); what is inside beyond what it says is
inferred from its relatives.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | XLR and 1/4" jack, wired in parallel | servo-balanced, RF-filtered; 60 kΩ balanced, 30 kΩ unbalanced; −10 dBV or +4 dBu by a switch; +16 dBu maximum at +4 | an unbalanced plug is made up by 6 dB automatically (documented) |
| IO2 | Outputs L, R | out | XLR and 1/4" jack | servo-balanced; 60 Ω balanced | documented |
| IO3 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI, opto-isolated | documented |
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

Two DSPs are documented; the controller is not identified, and the boxes marked "as DSP1000P" are a guess from the
shared MIDI menu and sample rate.

```mermaid
flowchart LR
  ins([Inputs L, R]):::ext --> pre["servo-balanced input, 4580 op-amps"]:::ana --> adc["20-bit sigma-delta ADC"]:::conv
  adc --> dsp["two 24-bit DSPs, 46.875 kHz (as DSP1000P?)"]:::dig --> dac["20-bit DAC"]:::conv --> outs([Outputs L, R]):::ext
  panel([keys, jog wheel, MIDI]):::ext -.-> mcu["controller, program memory (as DSP1000P?)"]:::dig
  mcu -.-> dsp
  mcu -.-> led["2½-digit LED display, 24 filter LEDs, meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

The processing as the manual describes it (documented); one engine per DSP is our reading (inferred).

```mermaid
flowchart LR
  in["input L, R"]:::conv --> eng["engine L and engine R, or coupled"]:::dig
  eng --> bank["12 filters per channel: off, parametric, single-shot, auto"]:::dig --> out["output L, R"]:::conv
  ana["analyser: 1/60-octave bands against the whole signal"]:::dig -.-> bank
  in -.-> ana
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
| K1 | Filters | 12 per channel, each fully parametric: one of 31 ISO centres with a fine tune of 1/60-octave steps, bandwidth 1/60 to 2 octaves, gain −48 to +16 dB | digital | documented |
| K2 | Feedback detection | 1/60-octave bands compared with the whole signal; a difference beyond the threshold (−3 to −9 dB, default −6) sets a filter | digital | documented |
| K3 | Single-shot, auto | single-shot locks to its frequency; auto frees the oldest filter for new feedback | digital | documented |
| K4 | Engines | a "dual-engine" processor, left and right working alone or coupled | digital | documented |
| K5 | Converters | 20-bit sigma-delta, 64/128× oversampling, 46.875 kHz | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Controller | not identified; by the shared MIDI menu, very probably the DSP1000P's kind of 8051-family part | inferred |
| P2 | DSP | two 24-bit DSPs, parts not named; 46.875 kHz is the DSP1000P's TMS57002 rate | documented; inferred (the relation) |
| P3 | Analogue | 4580 low-noise op-amps | documented |
| P4 | Preset memory | ten presets and a fixed default, kept without a battery | documented |
| P5 | Display | 2½-digit LED display with plus and minus, Hz, kHz, 1/60 and dB indicators; 24 filter LEDs; two eight-LED meters | documented |
| P6 | Audio | 20 Hz–20 kHz −3 dB; noise over 94 dB unweighted; THD 0.0075 %; crosstalk under −76 dB | documented |
| P7 | Size, weight | 1U, 190.5 mm deep; about 2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | controller, not identified | panel, MIDI, presets | — | inferred |
| H2 | two DSPs, not identified | the filters and analyser | — | documented (two 24-bit DSPs) |
| H3 | 4580 op-amps | analogue stages | — | documented |

## Memory map

Not known.

## Sources

The user's manual only. Full list in [sources.md](https://wiki.jamtronix.com/dsp1100p/sources/index.md).
