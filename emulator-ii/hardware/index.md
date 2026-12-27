# Emulator II: hardware

The digital side is from the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) driver, a skeleton that
runs no sound; it names each chip with its board position. The sound side is from reviews. E-mu's service manual and
schematics are on the [Internet Archive](https://archive.org/details/e-mu_Emulator_II_Service_Manual) but were not read for this page.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Channel outputs 1–8 | out | jacks | analogue audio, mono; balanced or not not stated | one per voice (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii); [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| IO2 | Mix output | out | jack | analogue audio | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| IO3 | Sample input | in | jack | analogue audio, mono; gain stepped 0, 20 or 40 dB plus a level control | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| IO4 | MIDI | in, out | 5-pin DIN | MIDI | THRU not stated (documented: [owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| IO5 | SMPTE | in, out | not stated | time code | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii)) |
| IO6 | Computer port | in, out | not stated | RS-232 on early units, RS-422 on most | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |
| IO7 | Click in | in | not stated | pulses, 24, 48 or 96 to the quarter note | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| IO8 | Pedal, footswitch | in | jacks | control | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| IO9 | Floppy drives, one or two | in, out | built in | 5.25-inch, double-sided double-density | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| IO10 | Hard disk (EII+HD) | in, out | built in, in place of the second floppy | 20 MB; a review mentions 60 MB on later machines | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| IO11 | Mains | in | not stated | AC; export 220–240 V units had a different, failure-prone supply | reported ([Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |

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

Digital up to the eight voice converters, analogue after: a resonant filter and amplifier for each voice. Converter parts are not stated in the sources read.

```mermaid
flowchart LR
  keys([keys, sliders, wheels]):::ext -.-> scan["scanner Z80A, ADC0809"]:::dig
  scan -.->|"PIO"| cpu["main Z80A, CTC, PIO"]:::dig
  disk([floppy, hard disk]):::ext -.-> sio["Z80 SIO/2"]:::dig -.-> cpu
  midi([MIDI, RS-422]):::ext -.-> usart["SCN2651"]:::dig -.-> cpu
  cpu -.-> pit["three 8254-2 timers"]:::dig
  dma["Z80 DMA"]:::dig --> ram["paged sample RAM"]:::dig
  cpu -.-> dma
  ram --> dac["8 voice converters, expanding"]:::conv
  pit -.-> dac
  dac --> vcf["8 × SSM2045 filter, VCA"]:::ana --> out([8 outputs, mix]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The chips are those of [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp); that the timers pace the voices, and how samples reach the converters, are inferred. The filter part is reported by [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator) (citation needed there) and [gearnews](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/).

### Logical: inside the Z80, stock firmware

Not read. One box for each processor.

```mermaid
flowchart LR
  s["scanner program: not read"]:::dig -.-> m["main program, loaded from disk: not read"]:::dig
  m -.-> v["voices: pitch, envelopes, LFO, filter"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sample format | 8 bits, companded; E-mu's encoding gives an apparent 14-bit resolution. Wikipedia names it DPCM with mu-255 companding | digital | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| K2 | Voices | eight; velocity and positional crossfades use two voices for one note | digital | reported ([Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| K3 | Filter | analogue low-pass, four-pole, resonant, with keyboard tracking and its own envelope | analogue | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii); [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| K4 | Amplifier | ADSR envelope | analogue | reported ([Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| K5 | LFO | with delay and per-key rate variation, to pitch and filter | not stated | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| K6 | Oscillators, effects | none | — | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80A at 4 MHz (20 MHz crystal ÷ 5), with a second Z80A for the panel | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| P2 | Program memory | an 8 KB boot ROM (a 2764); the operating system loads from disk into RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); documented (loading from disk) |
| P3 | Sample memory | 512 KB; 1 MB on the EII+ | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii); [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator)) |
| P4 | Sound engine | sample playback, eight voices, no sound chip | reported |
| P5 | Sample rate | 27,777 Hz; the manual prints 27,500 Hz; a pre-release review gave 30 kHz | reported ([EII+ owner's manual, restoration notes](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13); [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EMULATOR2_FORMAT.md); [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| P6 | Sample time | about 17.6 s on the base model | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii)) |
| P7 | Keyboard | 61 keys, velocity and aftertouch | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator-ii)) |
| P8 | Display | backlit LCD | reported ([Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |
| P9 | Sequencer | eight tracks | documented ([owner's manual](https://www.manualslib.com/manual/630424/E-Mu-EiiPlus.html?page=13)) |
| P10 | Built | about 3,000 in three years | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| P11 | Price | $7,995; the EII+ $9,995; in the UK £7,250 with one drive and £7,500 with two, before VAT | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); [Electronics & Music Maker, Nov 1984](https://www.muzines.co.uk/articles/emulator-ii/7998)) |

## Chips

Board positions as MAME gives them.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80A (IC21) | main CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H2 | Z80A (IC66) | scanner: keys, sliders and wheels | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H3 | Z80 CTC (IC60), Z80 PIO (IC24) | main CPU's timers and the parallel link to the scanner | I/O `0x28`, `0x30` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H4 | Z80 DMA | moves sample data, with its own page registers | I/O `0x20` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H5 | Z80 SIO/2 (IC126) | disk drives | I/O `0x38` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H6 | SCN2651 | serial: MIDI and/or the computer port (which, not stated) | I/O `0x00`–`0x07` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); inferred (use) |
| H7 | Three 8254-2 (IC1, IC2, IC3), 10 MHz | nine counters, named for channels 0–2, 3–5 and 6–7 | I/O `0x08`, `0x10`, `0x18` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)); inferred (the voices' sample clocks) |
| H8 | Z80 CTC (IC45), Z80 PIO (IC46), ADC0809 | the scanner's timers, link and converter for sliders and wheels | scanner I/O `0x60`, `0x50`, `0x34` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H9 | Two 74S472 PROMs (IC135, IC137) | a microcontroller of E-mu's; not dumped | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| H10 | SSM2045, one per voice | filter | — | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); [gearnews](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |

## Memory map

From the [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp) driver, which may not be complete.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0xFFFF` (main CPU) | two 32 KB windows into a 512 KB paged space; after reset both show page 0 until a page register is written | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A2 | page space `0x00000`–`0x01FFF` | boot ROM, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A3 | page space `0x02000`–`0x027FF` | RAM, 2 KB; the rest of the page space is not mapped by MAME | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A4 | I/O `0x68`–`0x6B` | four page registers, 4 bits each: two for the CPU's windows, two for the DMA's | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A5 | scanner `0x0000`–`0x1FFF` | scanner ROM, 8 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A6 | scanner `0x8000`–`0x87FF` | scanner RAM, 2 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |
| A7 | scanner I/O `0x38` | key matrix read, row chosen through the PIO | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp)) |

## Sources

[MAME's emu2 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu2.cpp), reviews and the owner's manual; details in [sources.md](https://wiki.jamtronix.com/emulator-ii/sources/index.md).
