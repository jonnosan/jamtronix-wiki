# Alesis QSR: hardware

The connectors are from the QSR reference manual (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)). No QSR service manual was used.
The CPU, chips and addresses are the QS7's from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp)
and the QS6.1's from [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md),
assumed for the QSR, which is described as the QS7 and QS8 without keys ([Vintage Synth Explorer](https://www.vintagesynth.com/alesis/qsr), reported; the shared board inferred); where the QSR must differ
(no keyscan chip, its own panel, two card slots, the digital output) it says so.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN L, R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | one plug gives mono (documented) |
| IO2 | AUX L, R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | effect sends or dry sounds (documented) |
| IO3 | PHONES | out | 1/4" stereo jack, front | stereo (two channels on one jack) | documented |
| IO4 | DIGITAL OUT | out | optical | Alesis ADAT optical: Main and Aux on channels 1–4 | not affected by VOLUME (documented) |
| IO5 | 48 KHZ IN | in | BNC | word clock from an ADAT BRC | with Clock set to an external rate (documented) |
| IO6 | MIDI IN, OUT, THRU | in; out; out | 5-pin DIN | MIDI | OUT can be set to a second THRU (documented) |
| IO7 | SERIAL PORT | in/out | 8-pin mini-DIN | MIDI data at PC 38.4 k, PC 31.25 k or Mac 1 MHz rates | documented; pins reported ([peatlabs/project-q](https://github.com/peatlabs/project-q/blob/main/serial/README.md)) |
| IO8 | PCMCIA EXPANSION CARD A, B | in/out | PCMCIA slots, front | QCards (ROM), SRAM and Flash cards, up to 8 MB each | documented |
| IO9 | POWER | in | mains | AC | polarity not applicable (documented) |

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

Digital up to the DACs and the optical output, analogue after the DACs. The converters are not named in the sources
used.

```mermaid
flowchart LR
  panel([keys, VALUE knob, LCD]):::ext -.-> cpu["H8/510, 20 MHz crystal; 512 KB EPROM; 128 KB battery SRAM"]:::dig
  io([MIDI, serial port]):::ext -.-> cpu
  cpu -.-> sg["SG ASIC: 64 voices, 48 kHz"]:::dig
  rom["sound ROM 16 MB"]:::dig --> sg
  cards([PCMCIA A, B]):::ext --> sg
  sg --> fx["FX ASIC: 4 buses, 7.056 MHz"]:::dig
  cpu -.-> fx
  fx --> dac["DACs"]:::conv --> outs["output stages"]:::ana --> jacks([MAIN, AUX, PHONES]):::ext
  fx --> opt([DIGITAL OUT, ADAT]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the SG and FX chips, stock firmware

As emulated by [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)
(reported): a program has four sounds, each a voice on the SG.

```mermaid
flowchart LR
  cpu["H8/510 program: envelopes, LFOs, mod matrix"]:::dig -.-> osc["SG: sample playback, 2.14 fixed-point pitch"]:::dig
  rom["sound ROM, card"]:::dig --> osc
  osc --> lpf["one-pole low-pass"]:::dig --> pan["level, 7-step pan"]:::dig
  pan --> mix["main mix"]:::dig
  pan --> send["4 effect sends"]:::dig --> fx["FX: uploaded microcode, reverb, delay, chorus, Leslie, drive"]:::dig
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
| K1 | Oscillators | 64 voices playing 16-bit samples from 16 MB of ROM and up to two 8 MB cards | digital (SG ASIC) | documented; voice count reported |
| K2 | Filter | one-pole low-pass per voice | digital (SG) | reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61)) |
| K3 | Envelopes, LFOs, modulation | pitch, filter and amplitude envelopes, LFOs, tracking generators and a mod matrix, run by the CPU | digital (H8/510) | documented; split reported |
| K4 | Effects | four buses into one effects chip, configurations from the QuadraVerb 2 family | digital (FX ASIC) | documented; QuadraVerb 2 link reported ([Vintage Synth Explorer](https://www.vintagesynth.com/alesis/qsr)) |
| K5 | Converter, outputs | analogue Main, Aux and phones; ADAT optical | converter, analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi H8/510 (HD6415108), 20 MHz crystal, 10 MHz internal clock | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp), QS7; [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61), QS6.1) |
| P2 | Program memory | 512 KB EPROM, 16-bit | reported (the same) |
| P3 | RAM | 128 KB, battery backed | reported ([alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| P4 | Sound | 64 voices, 16 parts; 16 MB ROM at 48 kHz; 512 preset and 128 user programs, 400 preset and 100 user mixes | documented |
| P5 | Size | one rack unit | reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Hitachi HD6415108 (H8/510) | CPU, with two serial units (MIDI, host serial port), timers, A/D | on-chip I/O `00FE80`–`00FF1F` | reported; code (the QSR's 1.02 sets both serial units to 31.25 kbaud at `00FEC8` and `00FED0`, in maximum mode) |
| H2 | EPROM, 512 KB | program; dumps are 16-bit word-swapped | `000000`–`07FFFF`, mirrored at `080000` | reported; code (the QSR 1.02 dump is swapped: [J1](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#J1)) |
| H3 | SRAM, 128 KB | user bank, edit buffers, OS state | `100000`–`11FFFF` | reported |
| H4 | Alesis SG ASIC | 64-voice sound generator and sound-ROM reader | `00FFA0`–`00FFAF` | reported |
| H5 | Alesis FX ASIC | effects, 128-step microcode per sample, 256 K words of delay | `00FFB0`–`00FFBF` | reported |
| H6 | Alesis keyscan ASIC | key velocity scanner, keyboards only; very probably absent on the QSR | `00FF90` | reported; QSR inferred |
| H7 | HD44780 | LCD controller | `00FF80`–`00FF81` | reported |

## Memory map

Of the QS6.1 1.01, from [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)
(reported); the QSR's is assumed to match (inferred).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `000000`–`07FFFF` | program EPROM; the reset vector at `000000` | reported |
| A2 | `080000`–`0FFFFF` | EPROM mirror, past page 0's I/O | reported |
| A3 | `00FE80`–`00FF1F` | H8/510 on-chip I/O | reported |
| A4 | `00FF80`–`00FFBF` | LCD, keyscan, SG, FX | reported |
| A5 | `100000`–`11FFFF` | battery SRAM | reported |
| A6 | sound space `000000`–`7FFFFF` | internal sound ROM; cards at `800000` (A) and `C00000` (B) | reported |

## Sources

The reference manual for ports; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp) and
[alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md) for chips and addresses. Full list in [sources.md](https://wiki.jamtronix.com/qsr/sources/index.md).
