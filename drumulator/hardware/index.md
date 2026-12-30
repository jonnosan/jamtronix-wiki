# Drumulator: hardware

From E-mu's Drumulator service manual, version 1.0 of 11 April 1983 with ECOs to March 1984
([manuals.fdiskc.com](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)), unless a row says otherwise. The scans have no text layer; they were read by OCR.

## I/O

All rows: documented (Drumulator service manual 1.0), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mix out | out | 1/4" jack | mono unbalanced | MIX VOLUME sets it; the channel outputs are not affected |
| IO2 | Channel outputs, eight | out | 1/4" jack | mono unbalanced | bass, snare/rim, hi and mid toms, low tom, clave/cowbell, claps, open/closed hi-hat, ride; a 1 kΩ resistor in each |
| IO3 | Met/Trig out | out | 1/4" jack | metronome or programmed trigger pulses | level independent of the metronome volume |
| IO4 | CLK/CASS IN, OUT | in; out | RCA phono | cassette data, 24-a-quarter-note clock; RS-232 input in computer mode | ECO 057 changed the outputs to suit other makers' gear |
| IO5 | Gate A–D | in | 1/4" jack | positive pulse, threshold 1.5 V | play buttons A–D |
| IO6 | Footswitches: Run/Stop, Repeat | in | 1/4" jack | momentary | |
| IO7 | Mains | in | cable; 115/230 V switch on the board | 115 or 230 V AC, 50/60 Hz, 42 W | |
| IO8 | MIDI In | in | 5-pin DIN | MIDI | retrofits only (reported: [HKA Design](https://hkadesign.org.uk/d8km.html)); OS 3.00 reads it bit by bit, with no UART (reported: [Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |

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

One converter is shared by eight channels in turn, then split again by sample-and-holds; after that, filters and the mixer are analogue.

```mermaid
flowchart LR
  panel([buttons, slider, gates, footswitches]):::ext -.-> cpu["Z80, 2.5 MHz; Z80 CTC; 8 KB EPROM"]:::dig
  tape([CLK/CASS in]):::ext -.-> cpu
  cpu -.-> rf["register-file controller: 2114 RAM, adders, microcode PROM"]:::dig
  rf -.-> rom["sound ROM: 4 x 16 KB"]:::dig
  rom --> dac["companding converter (6072)"]:::conv
  cpu -.-> lvl["level RAM, log PROM, level converter"]:::conv
  dac --> lvl
  lvl --> sh["demultiplexer, 8 sample-and-holds"]:::ana
  sh --> flt["fixed filters; SSM2044 on the toms; none on ride, hi-hat"]:::ana --> mix["mixer"]:::ana --> out([mix, channel outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the register-file controller, stock firmware

The controller runs a fixed microcode; the Z80 writes a channel's start and length into it to make a sound.

```mermaid
flowchart LR
  subgraph RF["register-file controller (microcode PROM)"]
    direction LR
    req["input register: written by the Z80"]:::dig -.-> regs["16 registers: size and location for 8 channels"]:::dig
    regs -.-> add["adder: count size down, address up"]:::dig
    add -.-> mar["memory address register"]:::dig
  end
  cpu["Z80 program"]:::dig -.-> req
  mar -.-> rom["sound ROM"]:::dig
  rom --> dac["converter"]:::conv
  class RF box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None as firmware. The [D8KM board](https://hkadesign.org.uk/d8km.html) puts eight kits in one flash chip and a modified P3.00 program for each kit, because sample
lengths, addresses and channels are fixed in the program; a microcontroller on it reads the panel to switch kits and turns MIDI clock into the external clock (reported).
Earlier switcher boards held three kits (reported: [HKA Design](https://hkadesign.org.uk/d8km.html)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Controller | 19 registers of 16 bits: 16 in two 2114s, an input register, a sum register and a memory address register. Each channel's turn takes five state cycles; eight turns make a sample period | digital (discrete, microcode PROM) | documented |
| K2 | Playback | for each channel: if size is not zero, count it down and step the address; at the end the address rests on a zero sample | digital | documented |
| K3 | Sample rate | five states of about 1.2 µs (the 833 kHz clock) for each of eight channels: about 48 µs, so about 20.8 kHz, the same for every sound | digital | inferred |
| K4 | Converter | one companding converter (a 6072) for all channels | converter | documented |
| K5 | Level | 4-bit levels per channel in two 74LS670s, turned into decibel steps by a log PROM, applied by a CMOS multiplying converter | converter | documented |
| K6 | Channel separation | a DMX-88 demultiplexer into eight sample-and-holds, TL084 buffers | analogue | documented |
| K7 | Fixed filters | five-pole Chebyshev low-pass on snare/rim, bass, claps and cowbell/clave; ride and hi-hat unfiltered | analogue | documented |
| K8 | Tom filters | SSM2044 on the two tom channels, swept by an attack-release transient the Z80 starts by pulling a line low for about 5 ms; both set to 1.2 kHz by trimmers | analogue | documented |
| K9 | Mixer | the eight channels summed to the mix output | analogue | documented |
| K10 | Metronome | a 2 ms one-shot pulse; several for an accent, many for a beep | analogue | documented |
| K11 | Tuning, oscillators, LFO, effects | none; no per-sound tuning | — | documented; reported ([Electronics & Music Maker, June 1983](https://www.muzines.co.uk/articles/e-mu-drumulator/6047)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Z80, 2.5 MHz, from a 5 MHz crystal through a counter | documented |
| P2 | Program memory | one 2764 EPROM (8 KB), socket 12K | documented |
| P3 | RAM | two 2114 (scratchpad); two 6116, battery-backed with a lithium cell, in 28-pin sockets | documented |
| P4 | Sound engine | E-mu's register-file controller and one shared companding converter; no sound chip | documented |
| P5 | Sound memory | four 93128 mask ROMs, 16 KB each (64 KB), in sockets that take 27128 EPROMs; all of 1E is the ride | documented |
| P6 | Sounds | 12: bass, snare, rim, high, mid and low tom, clave, cowbell, claps, open and closed hi-hat, ride | documented |
| P7 | Memory | 36 segments (six banks of six), 8 songs (64 from P2.00), 10,088 notes | documented |
| P8 | Tempo | 40–240 beats a minute; 24 clocks a quarter note | documented |
| P9 | Display | four multiplexed LED digits in two pairs, MODE/STEP and VALUE/SEG., and lamps, high-voltage drivers | documented (service manual; the pairs from its front panel legend, page 73) |
| P10 | Built | over 10,000 in two years | reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Drumulator)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Z80 | CPU | — | documented |
| H2 | Z80 CTC | display and key scan interrupt, sequencer timing, slider reading (a one-shot gating the 833 kHz clock), sync and cassette edges (also pad and computer modes) | not stated; vectors at `0x003A` in OS 3.00 (reported: [Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) | documented |
| H3 | 2764 (12K) | program | not stated | documented |
| H4 | 2 × 2114 (14J, 15J) | scratchpad RAM | not stated | documented |
| H5 | 2 × 6116 | battery-backed RAM; selected only while power is good (4023 gate) | not stated | documented |
| H6 | 74LS138 | I/O write decode | — | documented |
| H7 | 74LS273, ULN2803, 74LS145 | display latch and drivers | — | documented |
| H8 | 74LS42 | key group select | — | documented |
| H9 | 2 × 2114, 74LS374 ×4, 74LS377 ×2, 74LS283 ×2, microcode PROM | register-file controller | not on the CPU's bus | documented |
| H10 | 4 × 93128 (1E, 3E, 4E, 5E) | sound ROM | not on the CPU's bus | documented; sockets 3E–5E reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)) |
| H11 | 6072, 2 × 74LS670, log PROM, multiplying converter | converter and levels | — | documented |
| H12 | DMX-88, TL084 ×2, SSM2044 ×2 | demultiplexer, buffers, tom filters | — | documented |
| H13 | CA3086 | power-good detector: holds reset and blocks RAM writes | — | documented |
| H14 | LM323; ±15 V regulators (a 7915 named) | +5, +15, −15 V | — | documented |

## Memory map

Not given in the service manual. The debug tests name the RAM chips but no addresses (documented); the D8KM
manual's wiring names signals, not addresses (reported: [HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf)).
The rows below are from OS 3.00: the program read here (code), and the notes of the
[Lemus emulator](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md), which runs OS 3.00 on a model of the board (reported).

| ID | Address | What | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x1FFF` | program EPROM (8 KB); reset at `0x0000` | code |
| A2 | `0x0000`, `0x0008`, `0x0038` | reset, `RST 08` and `RST 38` entries | code |
| A3 | `0x003A` | the interrupt vector table (48 bytes), copied to RAM at `0x6000` at boot; interrupt mode 2 | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |
| A4 | `0x6000`–`0x63FF` | RAM: the vector table copy, working values, the stack (top `0x6400`); the range fits the two 2114s' 1 KB (inferred) | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |
| A5 | I/O `0x1A` | the sound controller's input register: register address and level | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |
| A6 | I/O `0x28`, bit 4 | the serial input line read bit by bit in MIDI mode | reported ([Lemus](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)) |
| A7 | I/O `0x01`, `0x03` | used by the boot code read here; not identified | code |

The CTC's port addresses and the battery RAM's addresses are not known here.

## Sources

E-mu's Drumulator service manual (theory of operation, specifications, signal names, debug package, ECOs); the
[HKA Design D8KM](https://hkadesign.org.uk/d8km.html) page and manual; the OS 3.00 program image, read off line;
[Lemus's firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md). Full list in [sources.md](https://wiki.jamtronix.com/drumulator/sources/index.md).
