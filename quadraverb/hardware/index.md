# Alesis QuadraVerb Plus: hardware

From the [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) (it covers the QuadraVerb and the Plus; its schematic is of main board revision F) and from the Plus OS EPROM, read off
line after undoing the reversed address lines of the dumps. The effects chip has its own page, [sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md).

## I/O

All rows: documented (QuadraVerb owner's manual: back panel and specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT LEFT | in | 1/4" | mono (balanced/unbalanced not stated) | 1 MΩ stereo |
| IO2 | INPUT RIGHT | in | 1/4" | mono (balanced/unbalanced not stated) | Use for mono (500 kΩ) |
| IO3 | OUTPUT LEFT | out | 1/4" | mono (balanced/unbalanced not stated) | |
| IO4 | OUTPUT RIGHT | out | 1/4" | mono (balanced/unbalanced not stated) | Use for mono |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI THRU/OUT | out, thru | 5-pin DIN | MIDI | One jack for both |
| IO7 | BYPASS | in | not stated | footswitch | |
| IO8 | PROGRAM ADVANCE | in | not stated | footswitch (momentary) | |
| IO9 | POWER | in | not stated | 9 V AC power | External adapter |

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

Board revision F, from the [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf). The input is summed to mono for the effects; the direct signal stays analogue and stereo. One D/A does both outputs and the A/D's comparisons. Boards A to E have a different input filter and an extra VCA on the effects.

```mermaid
flowchart LR
  i([INPUT L, R]):::ext --> pre["buffers, INPUT knob"]:::ana --> sum["mono sum, 20 kHz filter"]:::ana --> ad["A/D: comparator + PCM54, 16-bit"]:::conv --> fx["DASP 24 effects chip"]:::dig
  fx <--> mem["delay DRAM, 64K x 20 bits"]:::dig
  fx --> da["D/A: PCM54, 16-bit"]:::conv --> sh["2 sample-and-holds, filters"]:::ana --> out["summers, OUTPUT knob"]:::ana --> o([OUTPUT L, R]):::ext
  pre -->|"direct, stereo"| vca["VCA, CEM3381"]:::ana --> out
  ctl([MIDI, buttons, footswitches]):::ext -.-> cpu["CPU, 80C31"]:::dig
  rom["program EPROM, 64 KB"]:::dig -.-> cpu
  ram["battery RAM, 32 KB"]:::dig -.-> cpu
  cpu -.->|"96-instruction program, single values"| fx
  cpu -.->|"5-bit latch"| vca
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the effects chip, stock firmware

One of eight configurations at a time; each is a program for the chip ([sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md)). The direct signal joins in the analogue output stage.

```mermaid
flowchart LR
  in["input"]:::dig --> c1["1: 3-band EQ, pitch, delay, reverb"]:::dig --> mix["mix with the direct signal"]:::dig
  in --> c2["2: Lezlie, delay, reverb"]:::dig --> mix
  in --> c3["3: 11-band graphic EQ, delay"]:::dig --> mix
  in --> c4["4: 5-band EQ, pitch, delay or 8 taps"]:::dig --> mix
  in --> c5["5: 3-band EQ, chorus, larger reverb"]:::dig --> mix
  in --> c6["6: ring modulator, delay, reverb"]:::dig --> mix
  in --> c7["7: 5 resonators, delay, reverb"]:::dig --> mix
  in --> c8["8: sampler, 1.55 s"]:::dig --> so["sampling output"]:::dig
  n["MIDI notes"]:::dig -.->|"pitch"| c7 & c8
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**Configuration 8, the sampler**: the unit's only sound source. It holds one recording.

```mermaid
flowchart LR
  in["input"]:::dig -->|"record"| m["sample, up to 1.55 s"]:::dig --> p["playback: start, length, loop, pitch"]:::dig --> o["output"]:::dig
  t["trigger: input level, front panel or MIDI note"]:::dig -.-> p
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
| K1 | Sound source | a sample recorded from the input (configuration 8) into the whole delay memory, played with linear interpolation ([sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md)); lost with another configuration or at power-off | digital, effects chip and its memory | documented; code; inferred (the loss) |
| K2 | Resonators | five, tuned by held MIDI notes | digital, effects chip | documented; code |
| K3 | EQ | 3 or 5 parametric bands, or 11 graphic bands | digital, effects chip | documented |
| K4 | Pitch, chorus, Lezlie, ring modulator | one of them, set by the configuration | digital, effects chip | documented |
| K5 | Delay | mono, stereo or ping-pong; up to 1.5 s; eight taps in configuration 4 | digital, effects chip | documented |
| K6 | Reverb | larger in configuration 5, where fewer effects share the chip | digital, effects chip | documented |
| K7 | Modulation | LFOs and MIDI sources; the CPU rewrites single values of the running program | digital, CPU | documented; code |
| K8 | Conversion | 16-bit; one PCM54 shared by the A/D and both outputs, 41,666.67 Hz | converter | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/dasp24.md)) (the rate) |
| K9 | Direct level | a five-bit latch written by the CPU at `0x0600` sets the direct signal's VCA. The effects level is a multiplication inside the effects chip | analogue; digital | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); code; reported ([Lemus](https://github.com/lemus-dev/lemus/blob/al-fx-quadgt-v0.1.7/machines/qv/docs/research.md)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | 80C31 (8051 family) using 128 bytes of internal RAM; 12 MHz, half the 24 MHz crystal | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); code |
| H2 | Program memory | a 64 KB EPROM (27C512) as the whole code space; reset at `0x0000` is `LJMP 0x00E0` | code |
| H3 | Texts | the display texts are plain ASCII in the EPROM | code |
| H4 | Sound engine | the DASP 24: a 384-byte program (96 instructions) at external `0x0000`–`0x017F`, copied in per configuration and then changed byte by byte ([sound-chip.md](https://wiki.jamtronix.com/quadraverb/sound-chip/index.md)) | code; documented |
| H5 | MIDI I/O | MIDI on the serial port; interrupt `0x0023`, 4 KB receive buffer, 256-byte transmit buffer | code |

## Chips

| ID | Part | Role | Address / bus | Tag |
|---|---|---|---|---|
| C1 | 27C512 EPROM | the Plus OS: the whole 8051 code space, U19 | 8051 code space `0x0000`–`0xFFFF` | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); code |
| C2 | 80C31 MCU | runs the OS; MIDI on its serial port; drives the effects chip and the display; U21 | — | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); code |
| C3 | Alesis DASP 24 | the effects engine, U11 | external `0x0000`–`0x0180` | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); code |
| C4 | 32 KB static RAM with battery (62256 or 58256 type) | programs, settings, edit buffer, MIDI buffers; U18 | external `0x8000`–`0xFFFF` | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf); code |
| C5 | 2 × 16 character LCD | display | external `0x0200` command, `0x0201` data | documented; code |
| C6 | 5 × 64K × 4 DRAM (4464 type) | the effects chip's delay memory, U12–U16 | on the effects chip only | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |
| C7 | PCM54 | 16-bit D/A, also the A/D's reference, U10 | on the effects chip | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |
| C8 | CEM3381 | dual VCA for the direct signal, U5 | latch `0x0600` | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |
| C9 | 24 MHz crystal | clocks the effects chip; halved for the CPU; Z1 | — | documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) |

## Memory map

The 8051 has two separate address spaces: the 64 KB code space (the EPROM) and the external data space (effects chip, display, latches
and RAM). Addresses are for 2.03 with the address lines in the right order.

| ID | Space | Address | Contents | Tag |
|---|---|---|---|---|
| A1 | code | `0x0000` | reset → `0x00E0` | code |
| A2 | code | `0x0023` | serial interrupt | code |
| A3 | code | `0x03C9` | button scan | code |
| A4 | code | `0x35E1` | page table by configuration | code |
| A5 | code | `0xB91E` | MIDI dispatcher; Note On at `0xB9B8`, SysEx at `0xBC34` | code |
| A6 | code | `0xC0EF` | diagnostics | code |
| A7 | code | `0xD021` | resonator pitch table (61 × 2 bytes; [midi-undocumented.md](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md) N4) | code |
| A8 | code | `0xD2FE`–`0xFFFD` | 90 factory programs; checksum at `0xFFFE` | code |
| A9 | external | `0x0000`–`0x0180` | effects chip: program `0x0000`–`0x017F`, control register `0x0180` | code |
| A10 | external | `0x0200`, `0x0201` | LCD command, data | code |
| A11 | external | `0x0400`, `0x0600`, `0x0800` | output latches: LEDs; the direct signal's level in the low five bits of `0x0600` | code; documented |
| A12 | external | `0x8100`, `0xA000`–`0xAFFF` | MIDI transmit buffer, receive buffer | code |
| A13 | external | `0x8300`–`0x837F`, `0x8380`–`0x83A7` | edit buffer; the eight taps | code |
| A14 | external | `0x83B2`, `0x83C0`, `0x83C2` | current program, section, page | code |
| A15 | external | `0x83E0`–`0x83FF` | display text | code |
| A16 | external | `0x8500`–`0x8589` | MIDI settings and program table | code |
| A17 | external | `0x8900` | edits kept during compare | code |
| A18 | external | `0xCE00`–`0xFFFF` | the 100 programs | code |

The resonator pitch table at `0xD021` is described in [midi-undocumented.md](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md) (N4).

## CPU port pins

From every instruction reached from the reset and interrupt vectors in 2.03. A few computed jumps may hide a little code.
**No port pin is free.**

| ID | Pins | Use | Tag |
|---|---|---|---|
| Q1 | P0, P2 | the external bus (code EPROM, RAM, LCD, effects chip, latches) | code |
| Q2 | P1.0–P1.7 | the button matrix: columns driven on the high four bits (`7F BF DF EF`), rows read on the low four (scan at `0x03C9`) | code |
| Q3 | P3.0, P3.1 | the serial port: MIDI | code |
| Q4 | P3.2 | input: the audio-threshold comparator (U22 pin 7), a timed capacitor charge read as a level | code; documented: [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf) §4.4 |
| Q5 | P3.3 | input, read only: probably the piezo key-force sensor (Z2), which works the same way | code; inferred |
| Q6 | P3.4, P3.5 | two switch inputs, edge-detected (at `0x03EF`); [Lemus](https://github.com/lemus-dev/lemus) puts the footswitches here | code; reported ([Lemus](https://github.com/lemus-dev/lemus)) |
| Q7 | P3.6, P3.7 | write and read strobes of the external bus | code |

The service manual is written for the QuadraVerb; the Plus board is assumed to be the same [inferred].

## Sources

The [service manual](http://quadraverb.nl/manuals/Quadraverb%20service%20manual.pdf), the firmware builds and the manuals are listed in [sources.md](https://wiki.jamtronix.com/quadraverb/sources/index.md).
