# Akai S950: hardware

No schematic was read for this page. Chips, ports and addresses come from [MAME's s900 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)
by Devin Acker, which covers the S950 too (not yet working, by its own status); sockets and figures from the operator's
manual and reviews. The voice hardware is the [S900's](https://wiki.jamtronix.com/s900/hardware/index.md) without the crossfade ROMs (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)).

## I/O

All rows: documented (operator's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Outputs 1–8 | out | 8 × jack | mono each; balancing not stated | assignable per keygroup |
| IO2 | Left, right | out | 2 × jack | mono each; balancing not stated | voices 1–4 left, 5–8 right |
| IO3 | Mono mix | out | jack | mono, balancing not stated | |
| IO4 | Voice out | out | 13-pin DIN | the voices, for Akai's synths | reported ([polynominal.com](https://polynominal.com/akai-s950)) |
| IO5 | Mic, line in | in | 2 × jack, front | mono each, balancing not stated | |
| IO6 | Record trigger | in | jack | footswitch | |
| IO7 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | |
| IO8 | RS-232 | in, out | not stated | RS-232; shares the MIDI port's ACIA | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| IO9 | Floppy drive | in, out | 3.5" slot | DD and HD disks | |
| IO10 | Option slot | in, out | rear | IB-105: Atari/Supra hard disk, optical and coaxial digital audio in; or IB-109: SCSI | |
| IO11 | Mains | in | cable | AC, voltage by region | |

Reviewers differ on the outputs: the manual lists eight individual outputs; one review says only the left and right
groups are available (reported: [Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)).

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

Digital from the input converter to the eight DACs; the filters and the mix are analogue. No DSP (reported:
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)).

```mermaid
flowchart LR
  in([mic, line, digital in]):::ext --> adc["12-bit ADC or IB-105 digital input"]:::conv --> dma
  keys([panel, MIDI, RS-232, floppy, SCSI]):::ext -.-> cpu["NEC V30, 8 MHz"]:::dig
  cpu -.-> bank["bank registers, 4 windows"]:::dig -.-> ram["DRAM, 512 K words, more on boards"]:::dig
  cpu -.-> dma["3 × µPD71071 DMA"]:::dig
  cpu -.-> tim["sample and filter timers"]:::dig
  ram --> dma --> dac["8 × 12-bit DAC, envelope level"]:::conv
  tim -.-> dma
  tim -.-> flt["MF6 low-pass filters"]:::ana
  dac --> flt --> mix["outputs and mix"]:::ana --> out([8 outputs, L, R, mix]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the V30, stock firmware

As on the S900, the program schedules voices and does sample arithmetic only off line: timestretch, resampling and
crossfade looping rewrite memory rather than run in real time (inferred).

```mermaid
flowchart LR
  subgraph CPU["V30 program"]
    direction LR
    p["programs, keygroups, 8 voices"]:::dig -.-> v["voice start, pitch"]:::dig
    e["two envelopes, LFO, warp"]:::dig -.-> lv["envelope level, filter clock"]:::dig
    o["timestretch, resample, crossfade loop: off line"]:::dig -.-> p
  end
  midi([notes in]):::ext -.-> p
  v -.-> hw["DMA and timers"]:::dig
  lv -.-> hw
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[S950FX](https://s950fx.com) boots from floppy and passes the line input through the converters at the set rate and
filter, with no time limit (reported).

```mermaid
flowchart LR
  lin([line in]):::ext --> adc["ADC at the set rate"]:::conv --> buf["S950FX: straight through"]:::dig --> dac["DAC, filter"]:::conv --> mix([mix out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | eight DMA channels, each paced by a timer, to eight DACs | digital, converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K2 | Amplitude envelope | a level per voice scales its DAC | converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K3 | Filter | MF6 switched-capacitor low-pass, two poles, no resonance, with key tracking and its own envelope | analogue, clocked digitally | reported ([polynominal.com](https://polynominal.com/akai-s950)); documented (the envelope) |
| K4 | Velocity crossfade | none: the S900's crossfade ROMs are not in the S950 driver, and the function is gone | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| K5 | Timestretch | off line, up to 999%; a reviewer thought it works like a harmoniser | digital | documented; reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| K6 | Processing | 16-bit processing of 12-bit samples | digital | documented |
| K7 | Effects, oscillators | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V30, 8 MHz ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); [polynominal.com](https://polynominal.com/akai-s950) calls it an 8-bit NEC CPU | reported |
| P2 | Program memory | 64 KB: two 32 KB EPROMs, low and high byte, IC12 and IC11 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| P3 | Sample memory | 750 KB (512 K words); 2.25 MB (1,536 K words) with two EXM006 boards | documented; words reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| P4 | Memory the OS accepts | any multiple of 512 K words up to 7,680 K words | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| P5 | Sampling | 12-bit, 7.5 to 48 kHz; bandwidth 3 to 19.2 kHz | documented |
| P6 | Sample time | 9.89 s at the top rate to 63.3 s at the lowest, unexpanded | documented |
| P7 | Limits | 99 samples; programs 99 in the specification, 198 in the manual's overview | documented |
| P8 | Display | LCD, 2 lines of 40 characters, backlit | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
| P9 | Floppy | 3.5", 800 KB DD or 1.6 MB HD as formatted | documented; sizes reported ([MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)) |
| P10 | Size, weight | 3U rack, 482.6 × 132.6 × 410 mm, 10.8 kg | documented |
| P11 | Options | EXM006 memory (up to two), IB-105 hard disk and digital interface, IB-109 SCSI, ME35T trigger-to-MIDI unit (driven from UTILITY) | documented; IB-109 reported ([polynominal.com](https://polynominal.com/akai-s950)) |
| P12 | Third-party upgrades | a 750 KB memory card from MU-TEC; a 16-bit board, Marion MS9C | reported ([MusicRadar](https://www.musicradar.com/news/akai-s950-review), [polynominal.com](https://polynominal.com/akai-s950)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V30 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H2 | 2 × 32 KB EPROM | program | `0x80000`, mirrored to `0xFFFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H3 | 3 × NEC µPD71071 | DMA: recording, disk and SCSI share one; voices 1–4, 5–8 | I/O `0x80`, `0xA0`, `0xC0` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H4 | 3 × 8254, 3 × 8253 | sample clocks (one channel also clocks MIDI); filter clocks | I/O `0x10`–`0x3F` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H5 | 8259 | interrupts | I/O `0xE0` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H6 | 6850 ACIA | MIDI and RS-232 | I/O `0x50`–`0x57` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H7 | NEC µPD72066 | floppy controller, DD and HD | I/O `0x00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H8 | Fujitsu MB89352-type (type guessed in MAME) | SCSI, on the IB-109 | I/O `0x58`, `0x5C` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H9 | 8255; HD44780-type | panel keys; LCD controller | I/O `0x60`; `0x48` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H10 | 12-bit ADC; 8 × 12-bit DAC | converters; DAC named BA9221 by [polynominal.com](https://polynominal.com/akai-s950) | ADC I/O `0x180` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), not checked against a schematic.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x3FFFF` | four 64 KB windows into DRAM, each set by a bank register; repeated at `0x40000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A2 | `0x80000`–`0xFFFFF` | the 64 KB ROM, repeated | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A3 | I/O `0x1C0` | the four bank registers; banks address up to 16 MB (24 bits) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A4 | I/O `0x1A0` | digital audio interface (IB-105), not emulated | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A5 | I/O `0x58`–`0x5F` | hard-disk interface: SCSI on the IB-109, Atari on the IB-105 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A6 | I/O `0x08` | media control: floppy motor, data rate, DMA target (recording, digital in, floppy, hard disk) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |

## Sources

The operator's manual; [MAME's s900 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp);
[Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16). Full list in
[sources.md](https://wiki.jamtronix.com/s950/sources/index.md).
