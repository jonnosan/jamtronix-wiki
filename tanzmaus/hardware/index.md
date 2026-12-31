# MFB Tanzmaus: hardware

The sockets and voices are from the [Tanzmaus user manual](https://images.static-thomann.de/pics/atg/atgdata/document/manual/tanzmaus_en.pdf)
(©2015). Every chip is from one owner's board photo as transcribed by
[francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/pcb-visual-analysis.md)
(reported; its author says the notes were made with AI help and may hold errors); none was checked by us.

## I/O

All rows: documented (Tanzmaus user manual, p. 6–7), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Power | in | DC jack | 12 V DC, 500 mA, from the supplied adaptor; polarity not stated | ON/OFF switch |
| IO2 | MIDI In | in | 5-pin DIN | clock, notes, CCs, program change, SysEx | |
| IO3 | MIDI Out | out | 5-pin DIN | notes, clock, Song Position, program change; incoming clock passed on with clock thru | |
| IO4 | Main out | out | 6.3 mm stereo jack | the mix; the tom's pan works only in stereo | |
| IO5 | Instrument outs, five | out | 3.5 mm mono | BD, SD, CP, TT, SP1; a plugged one leaves the main mix | rim shot and SP2 only on the main out |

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

The five drums are analogue (documented). The rest is as reported from the board photo: the STM32 runs the panel
through shift registers, reads MIDI through an optocoupler, keeps the samples in two SPI DataFlash chips, and plays
them through its own 12-bit DAC into an OTA stage (reported, the DAC use itself inferred by that project).

```mermaid
flowchart LR
  panel([keys, knobs, lights]):::ext -.-> sr["74HCT165, 74HC595 shift registers"]:::dig -.-> mcu["STM32F303CCT6"]:::dig
  midi([MIDI In]):::ext -.-> opto["H11L1 optocoupler"]:::dig -.-> mcu
  mcu -.-> flash["AT45DB321E, AT45DB081E DataFlash"]:::dig
  flash -.-> mcu
  mcu --> dac["MCU's 12-bit DAC"]:::conv
  dac --> ota["LM13700 OTA, TL064 op-amps"]:::ana
  mcu -.-> drums["five analogue drums"]:::ana
  drums --> mix["level knobs, mixer"]:::ana
  ota --> mix --> out([main out, five outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the STM32F303, stock firmware

What the OS does, from the manual; the program has not been read by us.

```mermaid
flowchart LR
  subgraph CPU["STM32F303 program (not read by us)"]
    direction LR
    seq["patterns, accents, flams, per-step sounds"]:::dig -.-> trig["triggers, sound settings"]:::dig
    lfo["five LFO tracks"]:::dig -.-> trig
    smp["sample playback"]:::dig
  end
  midi([MIDI]):::ext -.-> seq
  trig -.-> voice["analogue drums"]:::ana
  smp --> out(["SP1, SP2 to the mix"]):::ext
  class CPU box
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
| K1 | Bass drum | attack, decay, pitch (envelope), tune, noise, noise decay; Data: drive; 16 attack transients on Snd | analogue | documented |
| K2 | Snare | tune, noise, noise decay; Data: pitch envelope; 8 transients | analogue | documented |
| K3 | Clap, rim shot | the clap: decay, filter; Data: transient level; 16 transients. The rim shot has a level knob and a track, and no parameters in the manual's list | analogue | documented |
| K4 | Tom | tune, pitch, attack, decay (to a held tone); Data: pan; 8 transients | analogue | documented |
| K5 | Samples | SP1 and SP2: tune, decay; Data: attack; 16 samples each on Snd; each has an ALT track with its own settings | sample playback (the MCU's DAC, reported) | documented; DAC reported |
| K6 | LFOs | five LFO tracks (BD, CP, TT, SP1, SP2): pitch (the clap's tone colour), 12 speeds, four waves (sine and saw, up and down) | digital (inferred) | documented |
| K7 | Levels | a level knob per instrument and Master Level, not stored | analogue | documented |
| K8 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Instruments | five analogue (BD, SD, RS, CP, TT), two sample (SP1, SP2) with ALT variants: nine tracks, plus five LFO tracks | documented |
| P2 | Patterns | 64: four banks of 16; bank 1 MFB's | documented |
| P3 | Steps | up to 16 per half, 32 with the A/B halves | documented |
| P4 | Scale | 32nds, 16th triplets, 16ths, 8th triplets, 8ths | documented |
| P5 | Tempo | about 30–180 BPM on the Tempo knob; no readout | documented |
| P6 | Accent | four levels per step | documented |
| P7 | Samples | 32 slots: 4 of 0.5 s, 8 of 1 s and 4 of 2 s per instrument, at 44.1 kHz | reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md)) |

## Chips

All rows: reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/pcb-visual-analysis.md), from a board photo), unless a row says otherwise.

| ID | Part | Role | Address |
|---|---|---|---|
| H1 | STMicroelectronics STM32F303CCT6, LQFP48 | the CPU: Cortex-M4F, 256 KB flash, sequencer, panel, MIDI on a USART, sample playback | flash from `0x08000000` |
| H2 | 8 MHz ceramic resonator | the CPU's clock source | — |
| H3 | Adesto AT45DB321E (32 Mbit) | SPI DataFlash, sample storage | SPI |
| H4 | Adesto AT45DB081E (8 Mbit) | SPI DataFlash, sample storage | SPI |
| H5 | 74HCT165, 74HC595, several | key inputs and light outputs | — |
| H6 | H11L1 | MIDI In optocoupler | — |
| H7 | LM13700, TL064 | OTA and op-amps in the audio path | — |
| H8 | 79M05, 1117-type regulators | the 5 V and 3.3 V supplies | — |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x08000000` on | the CPU's flash: the OS image as the update file carries it starts here (109,325 bytes for 1.63; its reset vector, `0x08012FC5`, points into the image from this base), its vector table at offset `0x1E0`; a separate loader the file doesn't carry | code (1.63); reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md): the loader); code (the base: the image's pointers agree with it) |
| A2 | the DataFlash chips | the samples, by their size: both banks of 16 slots fill about 3.2 MB | reported |

## Sources

The manual, and [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs) for the chips.
Details in [sources.md](https://wiki.jamtronix.com/tanzmaus/sources/index.md).
