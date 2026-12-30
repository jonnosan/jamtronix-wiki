# Roland U-220 and U-110: hardware

No schematic was read for this page. The U-220's board and memory map come from its emulator's authors, who read the
firmware and measured a unit ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md));
the U-110's map is from Roland's service notes as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)
carries it, and its board from [Helge666/ostrich220's copy of emu110's notes](https://github.com/Helge666/ostrich220/blob/main/analysis/SYSTEM-DESIGN.md).
All reported.

## I/O

All rows: reported (the sources named above), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIX OUT L, R | out | 2 × 1/4" jack | mono unbalanced each, a stereo pair | U-220 |
| IO2 | DIRECT OUT 1, 2 (L, R each) | out | 4 × 1/4" jack | dry parts; an unplugged jack passes its sound on to MIX | U-220 (reported) |
| IO3 | Outputs (U-110) | out | six individual outputs and a stereo mix | the output mode (0–49) assigns the parts | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)); connector count not checked |
| IO4 | PHONES | out | jack | stereo | |
| IO5 | MIDI In, Out, Thru | in, out | 5-pin DIN | MIDI | |
| IO6 | PCM card slots | in | SN-U110 card | ROM cards: two on the U-220, four on the U-110 | |
| IO7 | Power | in | not stated | mains | |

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

The U-220. Digital up to the PCM56P DAC; analogue output stage after it.

```mermaid
flowchart LR
  io([12 keys, MIDI]):::ext -.-> cpu["P8098, 12 MHz"]:::dig
  eprom["128 KB program EPROM"]:::dig -.-> cpu
  cpu -.-> ga["MB623157 gate array: chip selects, banking, keys, LCD"]:::dig
  cpu -.-> lp["MB87419 + MB87420 (LP), 32 voices"]:::dig
  wav["wave ROMs A-F, 6 x 512 KB; 2 card slots"]:::dig --> lp
  lp --> fx["TC23SC140AF effects DSP, 2 DRAMs"]:::dig
  fx --> dac["PCM56P"]:::conv --> out([MIX, DIRECT 1, 2]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the LP, stock firmware

The LP plays and pitches samples; the firmware runs the envelopes through the chip's interrupt, and on the U-220 the
effects DSP mixes and pans (reported: [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)).

```mermaid
flowchart LR
  w["wave ROM or card: 8-bit delta samples"]:::dig --> lp["LP voice: pitch, loop, level ramp"]:::dig
  cpu["8098: envelopes on the PCM interrupt, voice allocation"]:::dig -.-> lp
  lp --> mix["TC23SC140AF: per-voice gain and bus: dry, reverb, chorus, Direct 1, 2"]:::dig
  mix --> rv["reverb, delay, chorus"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. Custom cards ([u110-romhex-studio](https://github.com/yuyoi/u110-romhex-studio)) add sounds without a
firmware change.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 32 on the LP pair; sample rate 32 kHz (32.768 MHz ÷ 1024) on the U-220 | digital | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| K2 | Samples | 8-bit "float" delta coding expanded to 16 bits | digital | reported |
| K3 | Envelopes, LFOs | in the firmware, written to the LP as target and rate; U-110 chorus and tremolo are LFOs run on two spare envelope slots | digital | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/README-ANALYSIS.md)) |
| K4 | Filter | none | — | reported |
| K5 | Effects | U-220: reverb, delay, chorus in IC25, whose program nobody has documented (the 1.02 code loads it at start-up from the EPROM at `0x1A000`: code); U-110: chorus and tremolo only | digital | reported |
| K6 | Output | PCM56P DAC; a gentle high shelf and little image filtering, measured | converter, analogue | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | U-220: Intel P8098, 12 MHz, 8-bit bus; U-110: N8097BH, 12 MHz | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)) |
| P2 | Program memory | U-220: 128 KB (HN27C101 EPROM for 1.01, LH530847 mask ROM for 1.02); U-110: 64 KB (LH531467 mask ROM on a 27C512 footprint) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp)) |
| P3 | RAM | U-220: HM62256, 32 KB, battery-backed | reported |
| P4 | Sound | Roland LP (MB87419 + MB87420); U-220 six 512 KB wave ROMs, U-110 four | reported |
| P5 | Display | U-220: 24 × 2 backlit LCD; U-110: 2-line LCD | reported |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel P8098 (U-220), N8097BH (U-110) | CPU, MCS-96 | — | reported |
| H2 | 128 KB EPROM or mask ROM, IC8 (U-220); 64 KB, IC9 (U-110) | program | `0x2000`–`0xFFFF` fixed; the upper half through a window | reported |
| H3 | MB623157 (IC12, U-220) | gate array: address latch, chip selects, banking, LCD bus, keys, LED | `0x1000`, `0x1001` | reported |
| H4 | MB87419 + MB87420 (IC17, IC18) | PCM sound chip ("LP"), own 32.768 MHz crystal (34.816 MHz on the U-110) | window bank `0x60` | reported |
| H5 | 6 × 512 KB wave ROMs (IC19–IC24, A–F); E and F hold the SN-U110-08 and -09 cards | samples | PCM chip's bus | reported |
| H6 | TC23SC140AF-007 (IC25), 2 × M5M4464 | effects DSP and its delay memory; 256 program words of 24 bits | window bank `0x40` | reported |
| H7 | HM62256 (IC10) | battery RAM: patches, timbres, rhythm, setup | window banks `0x00`–`0x0F`, `0x1002`–`0x1FFF` | reported |
| H8 | PCM56P | DAC | — | reported |

## Memory map

U-220 1.02, from [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md) (reported):

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x2000`–`0xFFFF` | the EPROM's lower 64 KB; reset at `0x2100`, start-up `0x25BC`, main loop `0x27E7` | reported |
| A2 | `0x1000` | selects what the window `0x0800`–`0x0FFF` shows: `00`–`0F` RAM pages, `10` LCD, `30` keys, `40` effects DSP, `60` PCM chip, `70` a data card, `80`–`9F` the EPROM's upper half in 2 KB pages | reported |
| A3 | `0x1002`–`0x1FFF` | RAM pages `0E`, `0F`, fixed | reported |
| A4 | `0x080D`, `0x080E` (bank `30`) | key matrix, active low; bits 6 and 7 of `0x080E` are the card slots' detect lines | reported |

U-110, from Roland's service notes via [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_u20.cpp) (reported):

| ID | Range | Contents | Tag |
|---|---|---|---|
| A5 | `0x0000`–`0x0FFF`, `0x2000`–`0x20FF`, `0x4000`–`0xFFFF` | program; `0xE000`–`0xFFFF` program or external memory by bank select | reported |
| A6 | `0x1080`–`0x10FF`, `0x1100`, `0x1200`, `0x1300` | reverb (chorus) RAM, LCD, LEDs, switch scan | reported |
| A7 | `0x1400`–`0x1FFF` | the PCM chip ("piano"), external, TVF and output blocks | reported |
| A8 | `0x2100`–`0x3FFF` | battery-backed RAM | reported |

## Sources

Others' reading of the firmware and service notes, cited row by row; see [sources.md](https://wiki.jamtronix.com/u-220/sources/index.md).
