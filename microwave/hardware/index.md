# Waldorf Microwave: hardware

Microwave I: from Waldorf's service documentation and digital-board schematic, scanned as one file ([polynominal.com](https://www.polynominal.com/site/studio/gear/synth/waldorf_microwave/waldorf_microwave-service-manual.pdf)).
Microwave II/XT/XTk: no service manual was found; chips and addresses are from [The Usual Suspects' Xenia notes](https://theusualsuspects.io/technical/xenia) and
[Gearmulator's xtLib](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib), the sockets from Waldorf's [manual](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Microwave I: Left, Right | out | 1/4" jacks | two mono jacks making a stereo pair | documented; balance not stated |
| IO2 | Microwave I: single outputs 1–4 | out | 1/4" jacks | mono; voices 1–4 one each | documented (service voice test) |
| IO3 | Microwave I: MIDI In, Out | in; out | 5-pin DIN | MIDI | documented (service MIDI test); a Thru not stated |
| IO4 | Microwave I: card slot | — | cartridge | RAM card for sounds and multis | documented |
| IO5 | Microwave I: mains | in | not stated | internal supply with a 7805 for +5 V | documented; voltage not stated |
| IO6 | Microwave II: Main Out Left/Stereo, Right/Mono | out | 1/4" jacks | stereo pair; Right alone gives mono | documented |
| IO7 | Microwave II: Sub Out Left/Stereo, Right/Mono | out | 1/4" jacks | second stereo pair | documented |
| IO8 | Microwave II: MIDI In, Thru, Out | in; out | 5-pin DIN | MIDI | documented |
| IO9 | Microwave II: power | in | DC jack with cable clip | 12 V DC, 900 mA, from the supplied adapter | polarity not stated; documented |
| IO10 | XT, XTk: Analog In | in | 1/4" jack | external audio into the mixer, filters and effects; needs a note held | documented |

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

Microwave I: digital up to the wave converters, then analogue filters and VCAs, one per voice.

```mermaid
flowchart LR
  panel([6 keys, dial, LCD]):::ext -.-> cpu["68000, 32 MHz crystal; 2 x 27512 EPROM"]:::dig
  midi([MIDI, card]):::ext -.-> cpu
  ram["55257 static RAM, battery"]:::dig -.-> cpu
  cpu -.-> asic["Waldorf ASIC: wave playback"]:::dig
  asic --> dac["wave D/A"]:::conv
  dac --> vcf["CEM filter and VCA, 8 voices"]:::ana --> outs([Left, Right, singles 1-4]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Microwave II/XT/XTk: everything up to the D/A is digital.

```mermaid
flowchart LR
  panel([encoders, buttons, LCD, LEDs]):::ext -.-> pic["PIC: LCD, LEDs, buttons"]:::dig
  pic -.-> mcu["MC68331"]:::dig
  midi([MIDI In, Out, Thru]):::ext -.-> mcu
  flash["512 KB flash, MX29F400"]:::dig -.-> mcu
  mcu -.-> dsp["DSP56303, 10.24 MHz crystal"]:::dig
  xp["voice expansion: 2 more DSP56303"]:::dig -.-> dsp
  ain([Analog In, XT]):::ext --> adc["A/D"]:::conv --> dsp
  dsp --> dac["D/A, 2 stereo pairs"]:::conv --> outs([Main, Sub]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56303, stock firmware

The Microwave II's voice as the manual describes it. For the Microwave I, the ASIC's inside is not published: one box.

```mermaid
flowchart LR
  subgraph DSP["Microwave II DSP program"]
    direction LR
    wav["2 wavetable oscillators, 8-bit waves"]:::dig --> mix["mixer with noise, ring mod, external in"]:::dig --> flt["2 filters"]:::dig --> amp["amp, pan"]:::dig --> fx["effects"]:::dig
    mod["envelopes, LFOs, mod matrix"]:::dig -.-> wav
    mod -.-> flt
  end
  mcu["68331: parameters over the host port"]:::dig -.-> DSP
  fx --> out(["Main, Sub"]):::ext
  asic["Microwave I ASIC: unknown inside, reads waves"]:::dig
  class DSP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) (Microwave II, XT, XTk) changes the 68331 side and the voice: a second wavetable for oscillator 2, phase and amplitude modulation beside FM, nine warp shapes, aliasing and interpolation settings, effect modulation destinations and MPE input (reported). Its own block diagram is not published.

```mermaid
flowchart LR
  w1["osc 1 wavetable, warp"]:::dig --> xm["X-Mod: FM, PM, AM"]:::dig
  w2["osc 2: own wavetable, warp"]:::dig --> xm
  xm --> flt["filters"]:::dig --> fx["effects, modulatable"]:::dig
  mpe(["MPE input"]):::ext -.-> w1
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Microwave I oscillators | two wave oscillators per voice reading wavetables (81 selectable in OS 2.0, waves numbered up to 505, user waves 246–367), played by the ASIC | digital (Waldorf ASIC) | documented (SysEx 2.00; the ASIC on the schematic) |
| K2 | Microwave I filter, VCA | Curtis CEM filter chips, per voice; the newer analogue board uses the CEM 3387 | analogue | documented |
| K3 | Microwave II oscillators | two wavetable oscillators; waves of 128 8-bit samples, 64 waves to a table | digital (DSP56303) | documented; wave format reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| K4 | Microwave II filters, effects | two filters, then effects, all in the DSP | digital (DSP56303) | documented |
| K5 | Sample rate | Microwave II: 40 kHz | digital | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Microwave I: Motorola 68000 (32 MHz crystal on the digital board); Microwave II: MC68331 (CPU32 core) | documented (I, schematic); reported (II: [The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| P2 | DSP | Microwave I: none, a Waldorf ASIC; Microwave II: one DSP56303, three with the voice expansion | documented (I); reported (II: [The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| P3 | Program memory | Microwave I: two 27512 EPROMs, 128 KB, low and high byte; Microwave II: 512 KB flash, top boot block | documented (I); reported (II) |
| P4 | RAM | Microwave I: 55257 static RAMs (32 KB each); Microwave II: 128 KB at `000000` for the CPU | documented (I); reported (II: [The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| P5 | Voices | Microwave I: 8; Microwave II: 10, 30 with the voice expansion | documented (I, service voice test); reported (II) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Motorola 68000 | Microwave I CPU | — | documented |
| H2 | 27512 × 2 | Microwave I program, low and high EPROM, socketed | not stated | documented |
| H3 | 55257 | Microwave I static RAM | not stated | documented |
| H4 | Waldorf ASIC | Microwave I wave generation | not stated | documented |
| H5 | CEM 3387 | Microwave I filter, newer analogue board | — | documented |
| H6 | MC68331 | Microwave II CPU: OS, MIDI on its serial port, panel, flash, DSP boot | — | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| H7 | DSP56303 | Microwave II sound; host port to the 68331 | `FE000` (main), `FC000`, `FD000` (expansion) | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| H8 | MX29F400TTC-70 | Microwave II flash, 512 KB: a 256 KB OS image, DSP code and presets | `100000` | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |
| H9 | PIC (part not given) | Microwave II LCD, 13 LEDs, 7 buttons | on the 68331's serial ports | reported ([The Usual Suspects](https://theusualsuspects.io/technical/xenia)) |

## Memory map

Microwave II only, from [The Usual Suspects](https://theusualsuspects.io/technical/xenia) and [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib) (reported; read from the code, no schematic). No memory map of the Microwave I was found.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | `000000`–`01FFFF` | RAM, 128 KB; at boot the flash image is copied into RAM | reported |
| A2 | `100000`–`13FFFF` | flash, the firmware region; the 68331 boots from `100100` | reported |
| A3 | `FC000`, `FD000` | host ports of the expansion DSPs, probed at boot | reported |
| A4 | `FE000` | host port of the main DSP | reported |
| A5 | DSP P `000000`–`01FFFF` | program memory, 128 K words; external SRAM for X and Y from `020000` | reported |

## Sources

Waldorf's service documentation for the Microwave I; [The Usual Suspects](https://theusualsuspects.io/technical/xenia) and [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib) for the Microwave II. Full list in [sources.md](https://wiki.jamtronix.com/microwave/sources/index.md).
