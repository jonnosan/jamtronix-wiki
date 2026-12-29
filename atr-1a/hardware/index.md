# Antares ATR-1a Auto-Tune: hardware

Connections and specifications are from Antares's ATR-1a owner's manual; the ATR-1's are from the
[Sound On Sound review of October 1998](https://www.soundonsound.com/reviews/antares-atr1). No service manual,
schematic or board photo was found, so no chip on the board is identified.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT | in | female XLR | mono balanced, line level (not a microphone input), up to 17.9 dBu, 40 kΩ | documented |
| IO2 | INPUT | in | 6.3 mm jack, TRS or TS | mono balanced on TRS, mono unbalanced on TS, up to 17.9 dBu, 40 kΩ | a plug in the jack disconnects the XLR; the two do not mix (documented) |
| IO3 | OUTPUT | out | male XLR | mono balanced, up to 17.7 dBu, 470 Ω | documented |
| IO4 | OUTPUT | out | 6.3 mm jack | mono unbalanced, up to 17.7 dBu (11.7 dBu on a TRS plug, per the specification table), 470 Ω | documented |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | the only MIDI port; no Out or Thru (documented) |
| IO6 | FOOT SWITCH | in | 6.3 mm jack, TS | switch, either polarity | sensed at power-on, so plug it in first; bypass or step (documented) |
| IO7 | AC INPUT | in | 7-pin DIN | AC from the supplied transformer: 10.5 V AC and two 17.25 V AC windings, 50 or 60 Hz, 15 W | AC, so no polarity; only the supplied unit may be used (documented) |
| IO8 | Ground switch (ATR-1) | — | switch | circuit or chassis ground | reported on the ATR-1 ([Sound On Sound, 1998](https://www.soundonsound.com/reviews/antares-atr1)); not in the ATR-1a manual |

There is no power switch: the unit is meant to stay on (documented).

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

Analogue at the input and output stages, digital between the converters (documented: 20-bit ADC, 24-bit DAC, 56-bit
processing). No chip is identified; the boxes are the parts the manual's features need (inferred).

```mermaid
flowchart LR
  inp([INPUT XLR or jack]):::ext --> ip["input stage"]:::ana --> adc["A/D, 20-bit"]:::conv --> dsp["DSP, not identified"]:::dig
  dsp --> dac["D/A, 24-bit"]:::conv --> op["output stage"]:::ana --> out([OUTPUT XLR and jack]):::ext
  midi([MIDI IN, footswitch]):::ext -.-> cpu["controller, not identified"]:::dig
  panel([knob, 6 keys]):::ext -.-> cpu
  rom["program chip, socketed"]:::dig -.-> cpu
  ee["EEPROM"]:::dig -.-> cpu
  cpu -.-> dsp
  cpu -.-> lcd["LCD 2 x 20, LED meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Whether the controller and the DSP are one chip or two is not known.

### Logical: inside the DSP, stock firmware

The program is not known; this is the processing the manual describes.

```mermaid
flowchart LR
  subgraph DSP["DSP, as the manual describes it"]
    direction LR
    det["pitch detection, periodicity"]:::dig -.-> tgt["nearest scale note, or held MIDI notes"]:::dig
    tgt -.-> spd["speed: rate of correction"]:::dig
    spd -.-> vib["vibrato, bend, detune"]:::dig
    vib -.-> sh["pitch shift"]:::dig
  end
  a([from A/D]):::ext --> det
  a --> sh --> b([to D/A]):::ext
  class DSP box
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
| K1 | Pitch detection | finds the period of a repeating waveform within a few cycles; up to C6 (higher input may read an octave low); down to 55 Hz, or 25 Hz in bass mode, where notes above A4 may be read a fifth off; sensitivity sets how much variation still counts as periodic | digital, DSP | documented |
| K2 | Target | the nearest note of the program's 12-note scale (each note tuned, bypassed or removed), or of the MIDI notes held in Note mode | digital | documented |
| K3 | Correction | speed 0–25 sets how fast the output moves to the target; 0 is instant and removes vibrato | digital | documented |
| K4 | Vibrato | sine, square or saw, depth 0–100 cents, rate 0.1–9.7 Hz, onset delay 0–3500 ms; restarts at each new attack; applied after the speed stage | digital | documented |
| K5 | Pitch shift | output pitch moved by the correction plus vibrato, bend (±200 cents) and detune (±100 cents) | digital | documented |
| K6 | Delay through | at most 4 ms | digital | documented |
| K7 | Bypass | passes audio unprocessed, without clicks; by key, footswitch, song step or SysEx | digital (inferred: switched in the DSP) | documented |
| K8 | Filters, EQ, dynamics | none | — | documented (none described) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified | not known |
| P2 | DSP | not identified; "56-bit internal processing" fits a Motorola DSP56000-family part, whose accumulators are 56 bits (24-bit data) | documented (the 56 bits); inferred (the family) |
| P3 | Program memory | one socketed chip, type and size not published | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |
| P4 | User memory | EEPROM: 50 programs, 20 songs of 15 steps, system settings, a 20-character owner message | documented |
| P5 | Sample rate | 46.875 kHz; that is 12 MHz ÷ 256, a likely clock relation | documented (the rate); inferred (the relation) |
| P6 | Converters | A/D 20-bit, 103 dB dynamic range; D/A 24-bit, 105 dB; data format 20-bit linear | documented |
| P7 | Frequency response, THD+N | 10 Hz–20 kHz (+0.06/−0.23 dB); under 0.005% at 1 kHz | documented |
| P8 | Display | 2 × 20 character LCD, contrast set in System; 10 LEDs of pitch change (flat in green, sharp in yellow, in cents; ±90 cents on the ATR-1); 6 LEDs of input level, the red one at −3 dB | documented; reported ([Sound On Sound, 1998](https://www.soundonsound.com/reviews/antares-atr1)) for the ATR-1's range |
| P9 | Controls | data knob, CURSOR left and right, PROGRAMS, PAGE, SYSTEM, BYPASS | documented |
| P10 | Size, weight | 19 × 1.75 × 5 inches (1U), 4 lb; supply 1.3 lb | documented |
| P11 | ATR-1 | 1U, the same controls and connectors, plus a ground switch; tracking down to 50 Hz; an older colour scheme | reported ([Sound On Sound, 1998](https://www.soundonsound.com/reviews/antares-atr1), [2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Program chip, part not published | the firmware; socketed; the ATR-1a upgrade replaces it | — | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |
| H2 | EEPROM, part not published | programs, songs, settings | — | documented |
| H3 | A/D converter, 20-bit, part not published | input | — | documented |
| H4 | D/A converter, 24-bit, part not published | output | — | documented |
| H5 | DSP, not identified | pitch detection and shifting | — | inferred (the role) |
| H6 | Controller, not identified | panel, LCD, MIDI, EEPROM | — | inferred (the role) |

## Memory map

Not known: no schematic, service manual or image.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | not known | — | not known |

## Sources

The owner's manual for connections and specifications; the Sound On Sound reviews for the ATR-1 and the upgrade chip.
Details in [sources.md](https://wiki.jamtronix.com/atr-1a/sources/index.md).
