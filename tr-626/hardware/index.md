# Roland TR-626 and TR-505: hardware

From Roland's [TR-626 service notes, Sep 1987](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)
and [TR-505 service notes, June 1986](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf) unless a
row says otherwise. Both point to the [TR-707](https://wiki.jamtronix.com/tr-707/hardware/index.md) service notes for how the multiple address counter
works.

## I/O

TR-626 (documented: [service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf); the count of
jacks reported by [Music Technology, Nov 1987](https://www.muzines.co.uk/articles/roland-tr626/2125)):

All rows: documented (TR-626 service notes; the count of jacks reported by Music Technology, Nov 1987), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | L, R/MONO | out | 1/4" jack | mono unbalanced each | 6.0 V p-p at most; R alone gives the mono mix |
| IO2 | Individual outputs, eight | out | 1/4" jack | mono unbalanced each | 2.0 V p-p at most; one per voice channel (inferred from the eight-channel output selector in the service notes); whether a plugged jack takes its sounds out of the mix is not stated |
| IO3 | Phones | out | stereo jack | stereo (two channels on one jack) | |
| IO4 | MIDI IN, MIDI OUT | in; out | 5-pin DIN | MIDI | no MIDI THRU |
| IO5 | TAPE IN/OUT | in/out | jack | 600 baud data; out level -7 dBm | save, verify, load |
| IO6 | TAPE SYNC IN, OUT | in; out | jack | FSK sync tone, through the BU3904S | |
| IO7 | TRIGGER OUT | out | jack | +5 V pulse, about 18 ms | fired by the rim shot track |
| IO8 | START/STOP | in | jack | footswitch (DP-2) | |
| IO9 | Memory card slot | — | card | M-128D RAM card, 16 KB | memory banks 2 and 3 |
| IO10 | DC 9V | in | jack | 9 V DC, 50 mA (450 mW), from a BOSS PSA adaptor; polarity not stated | or six AA (UM-3) cells, about 16 hours |

TR-505 (documented: [service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)):

All rows: documented (TR-505 service notes), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO11 | L, R/MONO | out | 1/4" jack | mono unbalanced each | 6.5 V p-p at most, 47 kΩ |
| IO12 | Phones | out | stereo jack | stereo (two channels on one jack) | |
| IO13 | MIDI IN, MIDI OUT | in; out | 5-pin DIN | MIDI | |
| IO14 | TAPE (SAVE/LOAD) | in/out | jack | 600 baud data | |
| IO15 | START/STOP | in | jack | footswitch (DP-2) | read on CPU port 26 |
| IO16 | DC 9V | in | jack | 9 V DC (7.2–10.35 V), 30 mA, BOSS PSA adaptor; polarity not stated | or six AA cells, about 30 hours |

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

The TR-626. Samples are read digitally, one channel at a time, through one ladder DAC; from there on, the
demultiplexer, sample-and-holds, envelope VCAs and mixer are analogue. The TR-505 is the same without the MB671189,
with a 128 KB ROM and no individual outputs.

```mermaid
flowchart LR
  panel([keys, knobs, LCD, MIDI, tape]):::ext -.-> cpu["HD6301Y CPU, program inside"]:::dig
  cpu -.-> ga["MB671189 gate array: per-channel clocks, upper address bits"]:::dig
  ga -.-> mac["MB63H114 address counter, 8 channels"]:::dig
  mac -.-> rom["sound ROM, 256 KB"]:::dig
  rom --> dac["ladder DAC (RA3, IC16)"]:::conv
  dac --> sh["4051 demultiplexer, 8 sample-and-holds"]:::ana
  cpu -.-> env["level DAC, envelope CVs (4051)"]:::ana
  env -.-> vca["8 VCAs"]:::ana
  sh --> vca --> mix["mixer, op-amps"]:::ana --> out([L, R/mono, 8 outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the HD6301Y, stock firmware

The program is not dumped, so the CPU is one box. What the documents say it does: it writes the channel, the sound
and (TR-626) the pitch to the gate array, and a level for the envelope of that channel.

```mermaid
flowchart LR
  subgraph CPU["HD6301Y program (not dumped)"]
    direction LR
    seq["patterns, tracks, accent, flam, shuffle"]:::dig -.-> trig["channel, sound, pitch, level"]:::dig
  end
  midi([MIDI, tape sync, footswitch]):::ext -.-> seq
  trig -.-> voice["gate array and address counter"]:::dig
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. The [HKA Design TR-626 expansion](https://hkadesign.org.uk/tr626expansion.html) and
[TR-505 expansion](https://hkadesign.org.uk/tr505expansion.html) replace the sound ROM with switchable banks; the program
is untouched (reported).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voice channels | eight; each plays one sound at a time, so sounds in one group cut each other. TR-626 groups, as measured by [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/blob/main/instruments/ostrich-7765/analysis/TR-626.md): hi-hats; the four cymbals; six toms and two congas; two bass drums; clap, mute conga, shaker, claves; snares 1–2 and timbales; tambourine, cowbell, agogos; rim shot and snare 3 | digital (MB63H114) | documented (eight channels); groups reported |
| K2 | Sample addressing | the CPU latches a channel and sound into the gate array; a start pulse sets that channel's 13-bit counter running; it stops at the end of its 8 KB block. Long cymbals take more blocks, with the low address bits taken from the gate array | digital (MB671189, MB63H114) | documented |
| K3 | Pitch (TR-626) | the gate array gives each channel's counter its own clock; changing the interval changes the pitch. At pitch 0 a sample lasts 40 µs (25 kHz) | digital (MB671189) | documented |
| K4 | Sample format | 8-bit linear PCM, unsigned, 25 kHz; some sounds stored as byte-interleaved pairs; the TR-505's cymbal data has address line 0 inverted | digital | reported ([HKA Design](https://hkadesign.org.uk/tr626expansion.html); [HKA Design, TR-505](https://hkadesign.org.uk/tr505expansion.html)) |
| K5 | Converter | one resistor-ladder DAC, time-shared by the eight channels | converter | documented |
| K6 | Envelopes | a level CV from the CPU is routed by a 4051 to each channel's envelope generator and VCA | analogue | documented |
| K7 | Mix | fixed pan per sound, summed by op-amps (M5218L) to L and R; the TR-626 also sends each channel to its own jack | analogue | documented; pan reported ([ostrich-7765](https://github.com/Helge666/ostrich-not-emu/blob/main/instruments/ostrich-7765/analysis/TR-626.md)) |
| K8 | Filters, LFO, effects | none | — | documented |

## Specifications

| ID | Item | TR-626 | TR-505 | Tag |
|---|---|---|---|---|
| P1 | CPU | Hitachi HD63701Y0P (one-time PROM) or HD6301Y0 (mask ROM); E clock 1 MHz | Hitachi HD6301Y0 (Roland part R15179247), program in mask ROM, 4 MHz crystal | documented; TR-505 part reported ([Polynominal](https://www.polynominal.com/roland-tr505/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| P2 | Program memory | inside the CPU | inside the CPU, 16 KB | documented; size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| P3 | RAM | MB8464A, 8 KB, battery-backed | TC5517APL, 2 KB, battery-backed | documented; TR-505 part reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| P4 | Sound engine | 8 channels, MB63H114 address counter, MB671189 gate array, 256 KB sound ROM (µPD23C2001C) | 8 channels, MB63H114, 128 KB sound ROM (TC531000P) | documented; TR-505 ROM part reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| P5 | Sounds | 30 | 16 | documented |
| P6 | Memory | 48 preset and 48 user patterns, 6 tracks of 999 bars in all; two more banks on an M-128D card | 48 preset and 48 user patterns, 6 tracks of 423 bars in all | documented |
| P7 | Tempo | 40–240 | 40–240 | documented |
| P8 | Size, weight | 400 × 194 × 56 mm, 1.3 kg with cells | 305 × 175 × 75 mm, about 0.83 kg with cells | documented |
| P9 | Noise | below -78 dBm (IHF-A) | below -80 dBm (IHF-A) | documented |

## Chips

TR-626 (documented: service notes parts list):

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD63701Y0P (15179270, 15179268) or HD6301Y0D09P (15179271), IC5 | CPU with the program inside | — | documented |
| H2 | µPD23C2001C, IC15 | sound mask ROM | not on the CPU bus | documented |
| H3 | MB8464A-15LL, IC2 | 8 KB static RAM | not found | documented |
| H4 | MB63H114PF, IC14 | multiple address counter, 8 channels; 3.2 MHz clock on pin 37 | — | documented |
| H5 | MB671189PF, IC13 | gate array: counter start pulses, counter clocks, upper sound-ROM address bits | written from CPU port 5 | documented |
| H6 | µPD65006GF, IC1 | gate array (address decoding beside the RAM) | — | documented; role inferred from the block diagram |
| H7 | BU3904S, IC10 | Roland FSK modulator and demodulator (tape sync) | — | documented |
| H8 | TC4051 (IC18, IC19), HD14053 | demultiplexers for samples and envelope CVs | — | documented |
| H9 | RGSD16L104G (RA3) | ladder network of the DAC | — | documented |
| H10 | M5218L, BA6993, M51958AL, PC-900 | op-amps, comparator, reset, MIDI-in optocoupler | — | documented |
| H11 | M2B-C200 | 3 V lithium cell | — | documented |

TR-505 (documented: [service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf) unless stated):

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H12 | HD6301Y0A (IC3) | CPU, single-chip mode; ports 2, 5 and 6 drive the channel selector, sound select, start trigger and level data | — | documented; mode reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| H13 | MB63H114 (IC9) | multiple address counter, 1.6 MHz crystal | — | documented |
| H14 | TC531000P | 128 KB sound mask ROM with a non-standard pinout | — | reported ([HKA Design](https://hkadesign.org.uk/tr505expansion.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |
| H15 | TC5517APL | 2 KB RAM, battery-backed | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)) |

## Memory map

Not found. Both CPUs hold their program internally; the TR-505's runs in single-chip mode
(reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)), and the TR-626's
external RAM and card are reached through the µPD65006 gate array, whose decoding is not given.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | CPU address space | not found | — |
| A2 | TR-626 sound ROM | 256 KB: factory sounds from `0x00000` to `0x3E000` (open high conga at `0x00000`, crash at `0x10000`, low timbale at `0x3C000`), in pin order with address lines 6 and 8 swapped | reported ([HKA Design](https://hkadesign.org.uk/tr626expansion.html)) |
| A3 | TR-505 sound ROM | 128 KB: 16 sounds from timbale at `0x00000` to closed hi-hat at `0x1E000` | reported ([HKA Design, TR-505](https://hkadesign.org.uk/tr505expansion.html)) |

## Sources

The two service notes (specifications, parts lists, block diagrams, circuit descriptions, CPU port tables, test
program, MIDI implementations); [HKA Design](https://hkadesign.org.uk/tr626expansion.html) and
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp) for the sound ROMs. Details in
[sources.md](https://wiki.jamtronix.com/tr-626/sources/index.md).
