# Akai X7000 and S700: hardware

No schematic was read for this page. Chips, ports and addresses come from [MAME's x7000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)
by Devin Acker, which emulates the S612, S700 and X7000 together (not yet working, by its own status); the sockets
and figures from the S700 manual and reviews.

## I/O

All rows: documented (S700 operator's manual, D1: front and rear panels), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Line out | out | jack, front and rear | mono, balancing not stated | the mix |
| IO2 | Voice out | out | 13-pin DIN | the six voices separately | for Akai's AX60, AX73, VX90, or a breakout cable |
| IO3 | Mic in, line in | in | 2 × jack | mono each, balancing not stated | also audio trigger |
| IO4 | Rec/PB trigger | in | jack | footswitch or audio | |
| IO5 | Program up | in | jack | footswitch | |
| IO6 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | |
| IO7 | Disk drive | in, out | 2.8" slot | Quick Disk | |
| IO8 | Mains | in | cable | AC, voltage by switch | |
| IO9 | Keyboard, wheels (X7000) | — | 61 keys, velocity; pitch and modulation wheels | — | no aftertouch (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)) |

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

Digital up to the six DACs; filters and mix analogue. No DSP (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)).

```mermaid
flowchart LR
  in([mic, line in]):::ext --> adc["12-bit ADC, AM2504 register"]:::conv --> dma
  kb([X7000 keys and wheels]):::ext -.-> sub["µPD78C11 keyboard CPU"]:::dig -.-> cpu
  keys([panel, MIDI, Quick Disk]):::ext -.-> cpu["Z80, 4 MHz"]:::dig
  cpu -.-> dma["2 × 8237-type DMA"]:::dig
  cpu -.-> tim["8254 sample and 8253 filter timers"]:::dig
  ram["sample DRAM, 3 to 8 banks"]:::dig --> dma --> dac["6 × 12-bit DAC, envelope level"]:::conv
  tim -.-> dma
  tim -.-> flt["6 × MF6 low-pass"]:::ana
  dac --> flt --> mix["mix"]:::ana --> out([line out, voice out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Z80, stock firmware

```mermaid
flowchart LR
  subgraph CPU["Z80 program"]
    direction LR
    p["32 programs, 6 or 16 samples, 6 voices"]:::dig -.-> v["voice start, bank, pitch"]:::dig
    e["release envelopes, LFO, velocity to filter"]:::dig -.-> lv["envelope level, filter clock"]:::dig
    d["Quick Disk, MIDI"]:::dig -.-> p
  end
  midi([notes in]):::ext -.-> p
  v -.-> hw["DMA, timers, bank select"]:::dig
  lv -.-> hw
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
| K1 | Voices | six DMA channels, each paced by a timer channel, read 12-bit words to a DAC | digital, converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K2 | Banks | each voice has its own bank select (3 bits), and so plays from one 64 K-word bank | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K3 | Envelope | a level per voice, through a latch | digital, converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K4 | Filter | MF6 switched-capacitor low-pass per voice, −12 dB per octave, no resonance; cut-off by a timer clock, with velocity and key tracking | analogue, clocked digitally | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700)) |
| K5 | LFO | one, delayed, pitch only | digital | documented |
| K6 | Envelopes | release only, for amplitude and filter | digital | reported ([polynominal.com](https://www.polynominal.com/akai-s700)) |
| K7 | Overdub | the recording is mixed with what is already in memory | digital | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K8 | Effects, oscillators | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80 at 4 MHz | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), [polynominal.com](https://www.polynominal.com/akai-s700) (Z80A)) |
| P2 | Program memory | 16 KB, one EPROM (a TMM27128 by [polynominal.com](https://www.polynominal.com/akai-s700)) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| P3 | Sample memory | 3 banks of 64 K 12-bit words, 8 with the ASK70 ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)). Estimated 288 KB, 768 KB with the board ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s700)); 256 KB, about 512 KB with it ([polynominal.com](https://www.polynominal.com/akai-s700)); 448 KB ([Wikipedia](https://en.wikipedia.org/wiki/Akai_X7000)) | reported |
| P4 | Sampling | 12-bit, 4 to 40 kHz; bandwidth 1.6 to 16 kHz; 8 to 0.8 s a sample | documented |
| P5 | Voices, samples, programs | 6 voices; 6 samples, 16 with the ASK70; 32 programs | documented |
| P6 | Display | LCD, one line of 16 characters, backlit; contrast knob on the back | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s700), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| P7 | Storage | 2.8" Quick Disk, 128 KB over both sides, one spiral track, about 2,000 passes | documented |
| P8 | Size | S700: 2U rack, about 7 kg | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s700)) |
| P9 | Options | ASK70 memory board; a battery backup for memory, named SXM007X | documented (ASK70); reported ([polynominal.com](https://www.polynominal.com/akai-s700)) |
| P10 | Price | X7000 £999.99 in the UK in 1987 | reported ([Sound On Sound, Jan 1987](https://www.muzines.co.uk/articles/akai-x7000-sampling-keyboard/1493)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H2 | NEC µPD78C11 (mask ROM 044, 4 KB) | X7000 only: scans the keyboard and reads the wheels | read at `0x4F00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H3 | 16 KB EPROM | program | `0x0000`–`0x3FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H4 | 2 × 8237-type DMA (Am9517A) | voices 1–4, 5–6 | `0x5000`–`0x51FF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H5 | 2 × 8254, 2 × 8253 | sample clocks; filter clocks | `0x5200`–`0x55FF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H6 | Fujitsu MB87013, 8251 | Quick Disk controller and serial | `0x4A00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H7 | 8279 | panel keys and LEDs | `0x4B00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H8 | 6850 ACIA | MIDI | I/O `0x4E00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H9 | HD44780-type | LCD controller (type guessed in MAME) | I/O `0x4900` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H10 | AM2504; 6 × 12-bit DAC | input converter's register; output converters (BA9221 by [polynominal.com](https://www.polynominal.com/akai-s700)) | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp), which notes that most of the
board ignores the Z80's memory/I-O distinction.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x3FFF` | program ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A2 | `0x4900`–`0x4FFF` | LCD, Quick Disk, panel, data wheel, envelope latch, MIDI, X7000 keyboard | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A3 | `0x5000`–`0x57FF` | DMA, timers, voice and CPU bank selects | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A4 | `0x6000`–`0x7FFF` | 8 KB work RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A5 | `0x8000`–`0xFFFF` | a window on the sample DRAM: the high byte of each word by a memory read, the low four bits by an I/O read | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

## Sources

The S700 manual; [MAME's x7000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp). No
service manual was found for the S700 ([polynominal.com](https://www.polynominal.com/akai-s700) says none is
available). Full list in [sources.md](https://wiki.jamtronix.com/x7000/sources/index.md).
