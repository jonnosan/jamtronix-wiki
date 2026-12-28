# Roland JP-8080: hardware

No service manual was found. Sockets are from Roland's [JP-8080 owner's manual](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf). Chips, clocks and addresses are from
[Gearmulator's JE-8086](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib), which emulates both models, and [The Usual Suspects' notes](https://theusualsuspects.io/technical/je8086);
the ESP chip's part number from [giulioz's 39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT L (MONO), R | out | 1/4" jacks | two mono jacks making a stereo pair; L alone for mono | documented; balance not stated |
| IO2 | Headphones (front) | out | stereo jack | | the outputs stay live with headphones in (documented) |
| IO3 | EXT IN: INST/LOWER, VOCAL/UPPER | in | 1/4" jacks | external audio for the voice modulator and the oscillator's external input; INST/LOWER alone for mono | documented |
| IO4 | MIC (front, EXTERNAL INPUT section) | in | jack | microphone for the voice modulator and external trigger | documented |
| IO5 | MIDI OUT, IN, REMOTE KBD IN | out; in; in | 5-pin DIN | MIDI; REMOTE KBD IN plays the arpeggiator and RPS | documented |
| IO6 | MEMORY CARD (front) | — | SmartMedia slot | S2M-5 (2 MB) or S4M-5 (4 MB) | documented |
| IO7 | AC inlet | in | mains cable | | documented; voltage by region, not stated in the text read |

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

The JP-8080. Everything up to the D/A is digital; the ESPs pass audio along a chain, the last one producing the output.
The converters are not named in the sources.

```mermaid
flowchart LR
  panel([sliders, knobs, buttons, LCD]):::ext -.-> mcu["H8/3002, 16 MHz"]:::dig
  midi([MIDI IN, REMOTE KBD IN, OUT]):::ext -.-> mcu
  rom["program, 1 MB"]:::dig -.-> mcu
  sram["256 KB SRAM, battery"]:::dig -.-> mcu
  mcu -.-> esp["5 x Roland ESP (TC170C140)"]:::dig
  eram["ESP delay RAM"]:::dig --> esp
  ins([EXT IN, MIC]):::ext --> adc["A/D"]:::conv --> esp
  esp --> dac["D/A"]:::conv --> outs([OUTPUT L, R; phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the ESP chain, stock firmware

The voice as Roland's manual describes it; how the work is split over the ESPs is in [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp)'s routing tables, not restated here.

```mermaid
flowchart LR
  subgraph ESP["ESP programs"]
    direction LR
    osc["osc 1: super saw, feedback, noise and others; osc 2 with ring, sync, X-mod, external in"]:::dig --> flt["filter: low, band, high pass, 12 or 24 dB"]:::dig --> amp["amp, tone control"]:::dig --> fx["multi-effect, delay; voice modulator (8080)"]:::dig
    lfo["2 LFOs, 3 envelopes"]:::dig -.-> osc
    lfo -.-> flt
  end
  in(["EXT IN, MIC"]):::ext --> fx
  mcu["H8/3002: voices, parameters"]:::dig -.-> ESP
  fx --> out(["OUTPUT"]):::ext
  class ESP box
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
| K1 | Oscillators | two per voice; the super saw is seven detuned saws, by the 39C3 work | digital (ESP) | documented; the super saw's make-up reported ([Hackaday](https://hackaday.com/2025/12/29/39c3-recreating-sandstorm)) |
| K2 | Filter, amp | multimode filter and amp envelope | digital (ESP) | documented |
| K3 | Effects | multi-effect, delay, tone control; the JP-8080 adds the voice modulator (a vocoder) and a distortion | digital (ESP) | documented; distortion reported ([Wikipedia](https://en.wikipedia.org/wiki/Roland_JP-8000)) |
| K4 | Sample rate | 88.2 kHz: the ESPs step 384 times a frame at 33.8688 MHz | digital | inferred from [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)'s constants |
| K5 | Analogue path | converters and output stages only | analogue | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi H8/3002 at 16 MHz; [The Usual Suspects](https://theusualsuspects.io/technical/je8086) call it an H8S | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)) |
| P2 | Sound chips | Roland ESP, made by Toshiba as TC170C140: four on the JP-8000, five on the JP-8080 | reported ([39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps), [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086devices.h)) |
| P3 | Program memory | 512 KB (JP-8000), 1 MB (JP-8080), at address 0 | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib)) |
| P4 | RAM | 256 KB SRAM at `200000`, kept by a backup battery | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)); the battery documented |
| P5 | Voices | 8 (JP-8000), 10 (JP-8080) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/je8086)) |
| P6 | Memory | JP-8000: 128 patches, 64 performances; JP-8080: 512 patches, 256 performances in ROM and RAM banks | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/rom.cpp)) |
| P7 | Display | 2 × 20 character LCD | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Hitachi H8/3002 | CPU: MIDI on its serial ports (REMOTE KBD IN on SCI1), sliders on its A/D, panel on ports A and B | — | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h)) |
| H2 | Roland ESP (TC170C140) × 4 or 5 | sound: each has a 16 KB host window; some have external delay RAM (two of the JP-8000's four, all five of the JP-8080's) | `400000`, `4000` apart | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086devices.h)) |
| H3 | Program ROM | 512 KB or 1 MB | `000000` | reported |
| H4 | SRAM, 256 KB | user memory, battery-backed | `200000` | reported |
| H5 | LCD controller | 2 × 20 display | `41C004` (JP-8080), `600004` (JP-8000) | reported |
| H6 | Key scanner (JP-8000) | keyboard and panel | `600000` | reported |

## Memory map

From [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp) (reported; read from the code, no schematic).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `000000`–`0FFFFF` | program ROM (up to `07FFFF` on the JP-8000) | reported |
| A2 | `200000`–`23FFFF` | battery SRAM; the JP-8080's system parameters at `217010` | reported |
| A3 | `2C0001` | JP-8080: one status byte, a bit per ESP | reported |
| A4 | `400000`–`413FFF` | ESP host windows (`400000`–`40FFFF` on the JP-8000) | reported |
| A5 | `41C000` | JP-8080: LCD | reported |
| A6 | `600000`–`600005` | JP-8000: key scanner and LCD | reported |
| A7 | `FFFFE0`–`FFFFE9`, `FFFFCB`, `FFFFD3`, `FFFFD6` | the H8's A/D, port 6 (slider multiplexer) and ports A and B (switches, LEDs) | reported |

## Sources

Roland's owner's manual for the sockets; [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib), [The Usual Suspects](https://theusualsuspects.io/technical/je8086) and the [39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps) for the chips. Full list in [sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md).
