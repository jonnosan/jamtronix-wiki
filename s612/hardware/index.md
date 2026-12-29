# Akai S612: hardware

No schematic was read for this page. Chips, ports and addresses come from [MAME's x7000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)
by Devin Acker, which emulates the S612 with the S700 and X7000 (not yet working, by its own status); sockets and
figures from the owner's manual and reviews. A service manual exists ([Internet Archive](https://archive.org/details/AkaiS612ServiceManualPart1))
and was not read.

## I/O

All rows: documented (S612 owner's manual, D1: panel and connections), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Output | out | jack | mono, balancing not stated | the mix |
| IO2 | Voice out | out | jack (type not stated) | one voice in mono mode | the chosen channel's voice |
| IO3 | Mic in, line in | in | jacks | mono, balancing not stated | from records, tape, CD and the like |
| IO4 | Ext trigger | in | jack | footswitch | starts sampling |
| IO5 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | |
| IO6 | Disk drive | in, out | sockets for the MD280's two leads | data and DC power for the drive | plug or unplug only with the power off |
| IO7 | Cassette | in, out | Commodore-style connector, on early units only | data | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| IO8 | Mains | in | cable, voltage selector | AC | |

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

Digital from the input converter to the six DACs; the filters and mix are analogue; the panel's knobs and sliders are
analogue too, read by the program. No DSP (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)).

```mermaid
flowchart LR
  in([mic, line in]):::ext --> adc["12-bit ADC, AM2504 register"]:::conv --> dma
  pots([8 knobs and sliders]):::ext -.-> mux["ADC0809, 8 channels"]:::conv -.-> cpu
  keys([buttons, MIDI, disk, cassette]):::ext -.-> cpu["Z80, 4 MHz"]:::dig
  cpu -.-> dma["2 × 8237-type DMA"]:::dig
  cpu -.-> tim["8253 sample and filter timers"]:::dig
  ram["sample DRAM, 32 K words"]:::dig --> dma --> dac["6 × 12-bit DAC, envelope level"]:::conv
  tim -.-> dma
  tim -.-> flt["6 × MF6 low-pass"]:::ana
  dac --> flt --> mix["mix"]:::ana --> out([output, voice out]):::ext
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
    p["one sample, six voices"]:::dig -.-> v["voice start, pitch: timer rate"]:::dig
    k["knob readings: start, end, LFO, filter, decay"]:::dig -.-> v
    e["decay, LFO"]:::dig -.-> lv["envelope level, filter clock"]:::dig
    d["Quick Disk, cassette, MIDI"]:::dig -.-> p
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

None known. The [Front Panel Animator](https://soundgas.com/resources/akai-s612-front-panel-animator-fpa-info) board
changes what the knobs' converter sees, not the program (reported; inferred), and Hideaway Studio also make a filter
defeat module (reported: [Soundgas](https://soundgas.com/products/akai-s612-midi-front-panel-animator)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | six DMA channels, each paced by a timer, read the one sample to six DACs | digital, converter | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K2 | Envelope | decay only after release, as a level per voice | digital, converter | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K3 | Filter | MF6 switched-capacitor low-pass per voice, cut-off by a timer clock set from the FILTER knob | analogue, clocked digitally | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| K4 | LFO | vibrato with speed, depth and delay; also from the modulation wheel | digital | documented |
| K5 | Overdub | each overdub mixes into memory about 6 dB down; it can't be undone | digital | reported ([Electronics & Music Maker, Jan 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209)); documented |
| K6 | Scanning | one-shot, looping, alternating; automatic or manual splice (loop) points; reverse playback | digital | documented |
| K7 | Effects, oscillators | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80 at 4 MHz | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| P2 | Program memory | 8 KB, one EPROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| P3 | Sample memory | 32 K 12-bit words in one bank ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)); 128 KB by [Vintage Synth Explorer](https://vintagesynth.com/akai/s612) | reported |
| P4 | Sampling | 12-bit; 4, 8, 16 or 32 kHz, set by a key; 8, 4, 2 or 1 s | documented |
| P5 | Voices | six, of one sample | documented |
| P6 | Display | one digit for the MIDI channel and disk messages; LEDs | documented |
| P7 | Storage | MD280 Quick Disk drive (2U, with room for ten disks): one sample a side, save, load or verify in about 8 s. Commodore cassette: about 120 s | documented; reported ([Electronics & Music Maker, Jan 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209)) |
| P8 | Price | £799, the MD280 £199 (UK, early 1986); £899 list in June 1985 | reported ([Electronics & Music Maker, Jan 1986](https://www.muzines.co.uk/articles/akai-s612-update/9209), [International Musician, June 1985](https://www.muzines.co.uk/articles/akai-s612-midi-sampler/12539)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H2 | 8 KB EPROM | program | `0x0000`–`0x1FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H3 | 2 × 8237-type DMA (Am9517A) | voices | `0x2000`–`0x21FF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H4 | 4 × 8253 | filter clocks; sample clocks | `0x2200`–`0x25FF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H5 | ADC0809 | reads the eight knobs and sliders: tune, start or splice, end, LFO speed, depth, delay, filter, decay | `0x2600` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H6 | 8255 | the digit display and the buttons | `0x2700` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H7 | 6850 ACIA | MIDI | I/O `0x2704` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H8 | 2 × 74HC259 | LEDs, cassette motor and data, mute, overdub | `0x2E00`, `0x2F00` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H9 | AM2504; 6 × 12-bit DAC | input converter's register; output converters | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| H10 | Z80 SIO and logic | in the MD280 drive unit | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp); most of the board ignores the Z80's
memory/I-O distinction.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x1FFF` | program ROM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A2 | `0x2000`–`0x2FFF` | DMA, timers, knob converter, panel, envelope levels (`0x2800`–`0x2D00`, one page a voice), latches; repeated at `0x3000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A3 | `0x6000`–`0x7FFF` | 8 KB work RAM; the disk interface is decoded in this range too | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| A4 | `0x8000`–`0xFFFF` | a window on the sample DRAM: the high byte of a word by a memory read, the low four bits by an I/O read | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |

## Sources

The owner's manual; [MAME's x7000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp);
reviews on muzines. Full list in [sources.md](https://wiki.jamtronix.com/s612/sources/index.md).
