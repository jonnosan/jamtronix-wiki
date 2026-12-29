# Roland D-110: hardware

The chip list is from Roland's D-110 service notes, first edition, June 1988 (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/roland/roland-d-110/)); the connectors from the
[owner's manual](https://static.roland.com/assets/media/pdf/D-110_OM.pdf); addresses from the
[MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp) and the code map published by
[yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md). Nothing here was
measured on a unit.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIX OUT L, R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | parts set to MIX, with the reverb (documented) |
| IO2 | MULTI OUT 1–6 | out | 1/4" jacks | six mono unbalanced jacks | one part each, dry (documented) |
| IO3 | PHONES | out | 1/4" stereo jack, front | stereo (two channels on one jack) | the Mix pair; outputs stay live (documented) |
| IO4 | MIDI IN, OUT, THRU | in; out; out | 5-pin DIN | MIDI | IN through a TLP552 opto-isolator (documented: service notes) |
| IO5 | MEMORY CARD | in/out | Roland card slot, front | M-256D (32 KB) or M-128D (16 KB) RAM card, or a ROM card | documented |
| IO6 | Power | in | IEC-style mains cord to an internal transformer | mains AC; 100, 117, 220 or 240 V versions | no DC input (documented: service notes) |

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

Digital up to the one DAC; analogue after it, where demultiplexers share the DAC among the outputs (inferred from the
parts list).

```mermaid
flowchart LR
  panel([16 keys, LCD, MIDI, card]):::ext -.-> cpu["8097BH, 12 MHz; IC19 EPROM 32 KB; IC17 SRAM 32 KB"]:::dig
  cpu -.-> la["MB87136A LA32"]:::dig
  ic15["IC15 tone ROM 128 KB"]:::dig -.-> cpu
  pcm["IC7, IC8 PCM ROMs 2 x 512 KB"]:::dig --> la
  la --> rev["HG61H20R36F reverb; IC6 program ROM; 4 DRAMs"]:::dig
  la --> dac["PCM54HP DAC"]:::conv
  rev --> dac
  dac --> demux["HD14051B, HD14053B demux and hold"]:::ana --> outs["output amplifiers"]:::ana --> jacks([MIX L, R, MULTI 1–6, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the LA32 and the reverb chip, stock firmware

The LA32 plays 32 partials, each a PCM wave or a synthesised wave with a filter and amplifier; the CPU builds them from
the tone tables and writes ramps to the chip ([munt/munt](https://github.com/munt/munt) for the MT-32's LA32, reported).
The reverb chip runs a fixed program from its own mask ROM, chosen by the CPU through two latches.

```mermaid
flowchart LR
  cpu["8097 program: parts, timbres, tones"]:::dig -.-> wg["LA32: wave generator, synth or PCM"]:::dig
  pcm["PCM ROM"]:::dig --> wg
  wg --> tvf["TVF, synth partials only"]:::dig --> tva["TVA"]:::dig --> mix["part mix, pan"]:::dig
  mix --> rev["reverb chip: program in IC6"]:::dig
  mix --> multi["dry part to a Multi out"]:::dig
  cpu -.-> rev
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11) adds note generators and modulation ahead of
the stock voice code; the LA32 and reverb paths are unchanged, though its Lab page drives the LA32 past the stock limits
(reported). [yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom) changes only the wave data.

```mermaid
flowchart LR
  midi([MIDI in, clock]):::ext -.-> arp["Rosetta: arpeggiator, step sequencer, chords, unison"]:::dig
  arp -.-> mod["mod matrix, wave sequencing, drift"]:::dig
  mod -.-> voice["stock voice code"]:::dig -.-> la["LA32"]:::dig
  flash["flash IC7, IC8, IC15: own samples"]:::dig --> la
  arp -.-> out([MIDI out of arp notes]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Oscillators | LA partials: synthesised square or saw waves, or PCM attacks and loops from 1 MB of ROM | digital (LA32) | documented; the PCM split reported ([yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom): IC8 drums, IC7 instruments) |
| K2 | Filter | TVF with resonance, on synthesised partials only | digital (LA32) | documented; synth-only reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11)) |
| K3 | Envelopes, LFO | pitch, TVF and TVA envelopes and an LFO, computed by the CPU and sent as ramps | digital (8097, LA32) | documented; the ramps reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| K4 | Effects | one digital reverb: rooms, halls, a plate and three delays, or off; on the Mix pair | digital (HG61H20R36F, IC6 program, DRAM) | documented |
| K5 | Converter, outputs | one PCM54 16-bit DAC, shared by demultiplexers among 8 jacks | converter, analogue | documented (parts); sharing inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Intel 8097BH (MCS-96), 12 MHz crystal; external bus 8 bits wide | documented (service notes); bus width reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| P2 | Program memory | 32 KB EPROM (IC19) | documented |
| P3 | RAM | 32 KB SRAM, battery backed (CR2032) | documented |
| P4 | Sound | LA32 (MB87136A): 32 partials, 8 parts plus rhythm; 128 preset tones, 63 rhythm tones | documented |
| P5 | Memory | 64 patches, 128 timbres, 64 user tones, one rhythm setup; a card doubles timbres and patches | documented |
| P6 | Display | 16 × 2 character LCD | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)) |
| P7 | Size | 482 × 286 × 44 mm, one rack unit | documented (service notes) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel 8097BH (IC18) | CPU | registers `0000`–`00FF` | documented; address reported |
| H2 | µPD27C256AD-20 (IC19) | program EPROM, 32 KB, socketed; some units carry a Mitsubishi M5M27C256K | CPU `1000`–`7FFF`, and bank page 0 | documented; socket and second maker reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)) |
| H3 | LH5310-DJ (IC15) | tone ROM, 128 KB mask: preset timbres, wave table, demo data; LH5310-97 before serial 927900 | bank pages `20`–`27` | documented; contents reported |
| H4 | HN62304BPC99 (IC7), HN62304BPD10 (IC8) | PCM wave ROMs, 512 KB each | LA32 bus | documented |
| H5 | MB87136APF (IC9) | LA32 sound chip | `0C00`–`0DFF` | documented; address reported |
| H6 | HG61H20R36F (IC5) | reverb chip | latches `0400`, `0800`; mode bits at `021A` | documented; addresses reported |
| H7 | HN623257PZ20 (IC6) | reverb program ROM, 32 KB mask | reverb chip only | documented |
| H8 | MN4264-12 (IC1–IC4) | reverb delay DRAM | reverb chip only | documented |
| H9 | HM62256LP-15 (IC17) | SRAM, 32 KB, battery backed | `C000`–`FFFF`, bank page `11` | documented; address reported |
| H10 | µPD65005G-062 (IC21), HG61H15B-72F (IC16) | gate arrays | — | documented; roles not stated |
| H11 | PCM54HP (IC116) | DAC | — | documented |
| H12 | HD14051BP (IC113), HD14053BP (IC114) | analogue demultiplexers | — | documented |
| H13 | TLP552 (IC119) | MIDI IN opto-isolator | — | documented |
| H14 | LCD module, 16 × 2 characters | display; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp) models its controller as an Oki MSM6222B (HD44780-compatible). The service manual's parts list doesn't name the module's controller | `0300` data, `0380` control | reported; the real part not confirmed |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp) and the 1.10 code
read by [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md) (reported).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `0000`–`00FF` | 8097 registers; the stack starts at `F9D0` | reported |
| A2 | `0100` | bank latch: page n puts bank-space `n × 4000` in the window | reported |
| A3 | `0200`, `021A`, `021C` | system output (LED, reverb program lines); key rows SC0, SC1 (read); an output latch (write) | reported |
| A4 | `0280` | written only while the LCD is set up | reported |
| A5 | `0300`, `0380` | LCD data, control | reported |
| A6 | `0400`, `0800` | reverb time, level and mode latches | reported |
| A7 | `0C00`–`0DFF` | LA32 registers; `0C00` read gives the partial that interrupted | reported |
| A8 | `1000`–`7FFF` | IC19 (file offset equals address) | reported |
| A9 | `8000`–`BFFF` | 16 KB bank window: page `00` IC19, `11` RAM, `20`–`27` IC15, `30`, `31` memory card | reported |
| A10 | `C000`–`FFFF` | fixed RAM | reported |
| A11 | `2000`–`2011` | interrupt vectors: serial (MIDI) `1DAC`, external (LA32) `3138`, TRAP `19D5`; reset at `2080` | reported |

## Sources

Roland's service notes for chips and parts; the owner's manual for ports; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)
and [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md) for addresses. Full list in [sources.md](https://wiki.jamtronix.com/d-110/sources/index.md).
