# Antares AVP-1 Vocal Producer: hardware

Connections and specifications are from Antares's AVP-1 owner's manual (Rev 1.2, January 2002) and the
[Sound On Sound review of May 2002](https://www.soundonsound.com/reviews/antares-avp1). No service manual, schematic or
board photo was found, so no chip on the board is identified.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Line Input | in | 6.3 mm jack, TS | mono unbalanced line level (not a microphone input), 9.3 dBu, 10 kΩ | no analogue gain control: the level is set at the source; a digital trim follows the converter (documented); the review puts the nominal level near −8 dBu and full scale near +4 dBu (reported: [Sound On Sound](https://www.soundonsound.com/reviews/antares-avp1)) |
| IO2 | Main Line Output | out | 6.3 mm jack, TS | unbalanced, 8.5 dBu | documented |
| IO3 | Double Track Line Output | out | 6.3 mm jack, TS | unbalanced, 8.5 dBu; carries the doubled voice in stereo double-track mode | documented |
| IO4 | MIDI In, MIDI Out | in; out | 5-pin DIN | MIDI; no Thru | Out carries the SysEx dumps (documented) |
| IO5 | Footswitch | in | 6.3 mm jack, TS | switch, either polarity | its polarity is sensed at power-on, so plug it in first (documented) |
| IO6 | AC Power Input | in | coaxial socket (reported: [Sound On Sound](https://www.soundonsound.com/reviews/antares-avp1)) | 9 V AC, 1000 mA, 50 or 60 Hz, from the supplied wall supply; 9 W | only the supplied supply may be used (documented) |

There is no power switch: the unit is meant to stay on (documented). Unlike the [ATR-1a](https://wiki.jamtronix.com/atr-1a/hardware/index.md#IO7),
whose supply has three windings on a 7-pin DIN, the AVP-1 takes a single 9 V AC feed (documented, both manuals).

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

Analogue at the jacks, digital between the converters (documented: the input meter reads the analogue level and digital
clipping starts at 0 dB). No chip is identified; the boxes are the parts the manual's features need (inferred).

```mermaid
flowchart LR
  inp([Line Input]):::ext --> ip["input stage"]:::ana --> adc["A/D, not identified"]:::conv --> dsp["DSP, not identified"]:::dig
  dsp --> dac["D/A, two channels, not identified"]:::conv --> op["output stages"]:::ana --> out([Main and Double Track outputs]):::ext
  midi([MIDI In, footswitch]):::ext -.-> cpu["controller, not identified"]:::dig
  panel([knob, 31 keys]):::ext -.-> cpu
  cpu -.-> mout([MIDI Out]):::ext
  rom["program memory, not identified"]:::dig -.-> cpu
  nv["preset memory, kind not stated"]:::dig -.-> cpu
  cpu -.-> dsp
  cpu -.-> lcd["LCD 2 x 20, five LED meters"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Whether the controller and the DSP are one chip or two, and whether there is more than one DSP, is not known.

### Logical: inside the DSP, stock firmware

The program is not known; this is the order the manual's modules and panel follow (documented for the modules;
the order inferred from the panel, left to right, and the dynamics notes).

```mermaid
flowchart LR
  subgraph DSP["DSP, as the manual describes it"]
    direction LR
    trim["input trim"]:::dig --> mm["mic modeler: source out, model in, tube"]:::dig --> at["Auto-Tune"]:::dig
    at --> cg["compressor, gate"]:::dig --> ds["de-esser"]:::dig --> eq["EQ, two bands"]:::dig --> og["output gain"]:::dig
    at -.-> dt["double track"]:::dig
    dt --> ds
  end
  a([from A/D]):::ext --> trim
  og --> b([main out]):::ext
  ds --> c([double track out]):::ext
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
| K1 | Pitch detection | finds the period of a repeating waveform within a few cycles; up to C6 (higher may read an octave low), down to 42 Hz; sensitivity 0–25; four input-type algorithms: soprano, alto/tenor, low male, instrument | digital | documented |
| K2 | Correction | to the nearest note of the preset's scale (25 stock scales: chromatic, 12 major, 12 minor; each note tune, bypass or blank); speed 0–25, 0 instant; detune ±100 cents | digital | documented |
| K3 | Mic modeler | removes a source mic's response (14 named mics, five generic kinds, or bypass) and applies one of 11 model types; low cut and proximity for each; derived from the stand-alone AMM-1 | digital | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/antares-avp1)) for the AMM-1 |
| K4 | Tube | a saturating preamp model, drive 0 to 12 dB | digital | documented |
| K5 | Compressor, gate | threshold −36 to 0 dB, ratio to 99:1, make-up to 36 dB, attack, release, knee 0–100; downward expanding gate to 1:99 | digital | documented |
| K6 | De-esser | a compressor keyed by a two-pole high-pass filter, 2971 Hz to 20 kHz; acts on the double track too | digital | documented |
| K7 | EQ | two bands, each off, low or high shelf (slope 0.3–2.0), peaking, notch, band-pass, 6 or 12 dB low- or high-pass | digital | documented |
| K8 | Double track | without Auto-Tune on, a second voice made by passing the signal through Auto-Tune; with it on, the uncorrected signal; mixed 1–50 % into the main output, or stereo to the second jack | digital | documented |
| K9 | Delay through | the pitch path delays the signal by at most 4 ms | digital | documented |
| K10 | Bypass | main bypass passes the input unprocessed and locks the other keys | digital (inferred: switched in the DSP) | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | not identified | not known |
| P2 | DSP | not identified; the converters' bit depth and the sample rate are not published either | not known |
| P3 | Program memory | not identified; the factory presets can be restored from the panel, so a copy of them lives beside the program | inferred |
| P4 | User memory | 35 presets (each location starts with a factory preset; there is no separate user bank) and the Setup values; the kind of memory is not stated | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/antares-avp1)) for the shared bank |
| P5 | Frequency response, THD+N | 10 Hz–20 kHz ±0.2 dB; under 0.005 % at 1 kHz | documented |
| P6 | Display | 2 × 20 character LCD with a contrast setting; LED meters: input 5, output 5, correction 4, compressor 5, de-esser 5 (the panel text calls the meter ranges 15 dB) | documented |
| P7 | Controls | data knob; cursor left and right, SETUP, PAGE, PRESET, SAVE; 25 module keys, six of them ON keys | documented |
| P8 | Power | 9 V AC, 1000 mA, 9 W, external supply; no switch | documented |
| P9 | Size, weight | 19 × 1.75 × 5 inches (1U); 4.5 lb, supply 0.6 lb | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Controller, not identified | panel, LCD, MIDI, presets | — | inferred (the role) |
| H2 | DSP, not identified | every audio module | — | inferred (the role) |
| H3 | Program memory, not identified | the firmware and the factory presets | — | inferred |
| H4 | Preset memory, not identified | 35 presets, Setup values | — | documented (that it is kept); inferred (a separate part) |
| H5 | A/D and D/A converters, not identified | one input, two outputs | — | inferred (the role) |

## Memory map

Not known: no schematic, service manual or image.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | not known | — | not known |

## Sources

The owner's manual for connections and specifications; the Sound On Sound review for the supply socket, the levels and
the AMM-1 origin. Details in [sources.md](https://wiki.jamtronix.com/avp-1/sources/index.md).
