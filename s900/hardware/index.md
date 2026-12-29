# Akai S900: hardware

No schematic was read for this page. Chips, ports and addresses come from [MAME's s900 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)
by Devin Acker, which emulates the machine (not yet working, by its own status); the sockets and figures from the
operator's manual.

## I/O

All rows: documented (the operator's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Outputs 1–8 | out | 8 × jack | mono each; balancing not stated | one per voice or keygroup assignment |
| IO2 | Stereo L, R | out | 2 × jack | mono each; balancing not stated | voices 1–4 left, 5–8 right |
| IO3 | Mix | out | jack | mono, balancing not stated | |
| IO4 | Voice out | out | 13-pin DIN | the voices, for Akai's synths | |
| IO5 | Mic in / playback trigger | in | jack | mono, balancing not stated | |
| IO6 | Line in / playback trigger | in | jack | mono, balancing not stated | |
| IO7 | Rec trigger | in | jack | footswitch | |
| IO8 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | |
| IO9 | RS-232 | in, out | DB-25 female | RS-232, DCE | [midi-documented.md](https://wiki.jamtronix.com/s900/midi-documented/index.md#rs-232) |
| IO10 | Floppy drive | in, out | 3.5" slot | double-density disks | |
| IO11 | Drum trigger inputs | in | 8, on the optional board | trigger pulses | ASK90 option |
| IO12 | Mains | in | cable, voltage by region | AC | |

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

Recording, storage and playback are digital; the filters and the mix after the converters are analogue. No DSP: each
voice is a DMA channel paced by its own timer (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)).

```mermaid
flowchart LR
  in([mic, line in]):::ext --> adc["12-bit ADC"]:::conv --> dma
  keys([panel, MIDI, RS-232, floppy]):::ext -.-> cpu["NEC V30, 8 MHz"]:::dig
  cpu -.-> dma["3 × µPD71071 DMA"]:::dig
  cpu -.-> tim["sample and filter timers, 8254 and 8253"]:::dig
  ram["sample and program DRAM"]:::dig --> dma
  dma --> xf["crossfade ROMs and adders"]:::dig --> dac["8 × 12-bit DAC, envelope level"]:::conv
  tim -.-> dma
  tim -.-> flt["8 × MF6-50 low-pass"]:::ana
  dac --> flt --> mix["outputs and mix"]:::ana --> out([8 outputs, L, R, mix]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the V30, stock firmware

The program does no sample arithmetic in real time; it sets up timers, DMA, envelope levels and filter clocks (inferred
from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)).

```mermaid
flowchart LR
  subgraph CPU["V30 program"]
    direction LR
    p["programs, keygroups, 8 voices"]:::dig -.-> v["voice start, pitch: timer rate"]:::dig
    e["amplitude and filter envelopes, LFO"]:::dig -.-> lv["envelope level, filter clock"]:::dig
    d["disk, MIDI, RS-232 handlers"]:::dig -.-> p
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

Two third-party systems boot from floppy in place of Akai's (reported; [boot-and-firmware.md](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#firmware-update)):

```mermaid
flowchart LR
  lin([line in]):::ext --> adc["ADC at the set rate"]:::conv --> buf["S900FX: straight through, no time limit"]:::dig --> dac["DAC, filter"]:::conv --> mix([mix out]):::ext
  so["SuperOS-900: timestretch, chops, portamento, live MIDI control of parameters"]:::dig -.-> dac
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | eight; each is a DMA channel reading 16-bit words from DRAM to its own DAC, paced by a timer channel | digital, converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K2 | Pitch | the timer's rate: the sample is replayed faster or slower | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K3 | Amplitude envelope | an 8-bit level written per voice sets the DAC's output gain | digital, converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K4 | Velocity crossfade | the soft and loud sample are read from two DRAM banks in one cycle; three 2764 lookup ROMs and adders mix them by a 4-bit fade position | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K5 | Filter | MF6-50 switched-capacitor low-pass per voice, cut-off set by a timer clock; no resonance. MAME counts nine MF6-50s, input filter included | analogue, clocked digitally | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)); no resonance documented |
| K6 | Recording | 12-bit converter read by DMA, paced by a timer | converter, digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| K7 | LFO, envelopes, warp | in the program | digital | documented (as parameters); inferred (in software) |
| K8 | Effects, oscillators | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V30, 8 MHz (16 MHz crystal ÷ 2) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| P2 | Program memory | 32 KB: two 16 KB EPROMs (27128), low and high byte, IC12 and IC11 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), [R-Massive](https://zine.r-massive.com/akai-s900-archive/)) |
| P3 | Sample memory | 750 KB (manual); 768 KB of 896 KB (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_S900)); 464 KB of samples (reported: [SuperOS303](https://superos303.com/doc/s900)); sample dumps take up to 475,020 words | documented; reported |
| P4 | Sound engine | 12-bit samples by DMA to eight DACs; no DSP | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| P5 | Sampling rate | 7.5 to 40 kHz | documented |
| P6 | Sample time | 11.75 s at the top rate to 63.3 s at the lowest | documented |
| P7 | Limits | 32 samples, 32 programs, 64 keygroups (reported: [Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) | reported |
| P8 | Display | LCD, 2 lines of 40 characters | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| P9 | Floppy | 3.5" double density, 800 KB as formatted | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)) |
| P10 | Size, weight | 3U rack, 482.6 × 132.6 × 410 mm, 10.8 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V30 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H2 | 2 × 27128 | program EPROMs | `0x80000`, mirrored to `0xFFFFF`, at reset | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H3 | 3 × NEC µPD71071 | DMA: one for recording and disk, two for voices 1–4 and 5–8 | I/O `0x80`, `0xA0`, `0xC0` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H4 | 3 × 8254, 3 × 8253 | sample clocks; filter clocks | I/O `0x10`–`0x3F` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H5 | 8259 | interrupts (voice end of loop) | I/O `0xE0` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H6 | 6850 ACIA | MIDI, on the non-maskable interrupt | I/O `0x50` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H7 | 8251 | RS-232, clocked by a sample-timer channel | I/O `0x58` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H8 | NEC µPD7265 | floppy controller | I/O `0x00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H9 | 8255 | panel keys | I/O `0x60` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H10 | HD44780-type | LCD controller (type guessed in MAME) | I/O `0x48` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H11 | 12-bit ADC; 8 × 12-bit DAC | converters (DAC two's complement) | ADC I/O `0x180` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H12 | 3 × 2764 | velocity crossfade tables, IC73–IC75 | not on the CPU's bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| H13 | MF6-50 (nine) | switched-capacitor filters | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp), not checked against a schematic.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0xFFFFF` | DRAM, the whole 1 MB address space | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A2 | `0x80000`–`0xFFFFF` | at reset the 32 KB ROM, repeated, lies over the top half; a write to the media-control port (I/O `0x08`, bit 3) switches it out | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A3 | I/O `0x40` | drum trigger board (not emulated) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A4 | I/O `0x68`–`0x6B` | data-wheel counter and other inputs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |
| A5 | I/O `0x78` | envelope levels, voice in address bits 7–9 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)) |

## Sources

The operator's manual; [MAME's s900 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp). A
service manual with a CPU addendum is held by [R-Massive's S900 archive](https://zine.r-massive.com/akai-s900-archive/)
and was not read. Full list in [sources.md](https://wiki.jamtronix.com/s900/sources/index.md).
