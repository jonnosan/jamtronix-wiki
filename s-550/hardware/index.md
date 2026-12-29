# Roland S-550 and S-330: hardware

## I/O

S-550, from its owner's manual; the S-330 differences follow.

All rows: documented (S-550 owner's manual, D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIX OUT | out | 1/4" jack | mono unbalanced | all voices |
| IO2 | Individual outputs 1–8 | out | 1/4" jack | mono unbalanced each | voices assigned to outputs in 24 ways |
| IO3 | Input | in | 1/4" jack, front | mono; LINE/MIC switch | for sampling |
| IO4 | Headphones | out | 1/4" jack, front | stereo (two channels on one jack) not stated | |
| IO5 | Recording start | in | 1/4" jack | footswitch | starts sampling |
| IO6 | MIDI IN, OUT, THRU | in, out, thru | 5-pin DIN | MIDI | |
| IO7 | RGB | out | 8-pin DIN | TTL RGB, 200 lines, separate syncs, 100 Ω | Roland's RGB-25N cable to a monitor; a GBS-8200 converter feeds a VGA monitor ([llamamusic.com](https://llamamusic.com/s50s550/DIY_page.html)) |
| IO8 | Composite (monochrome) | out | RCA | composite video | a TV or computer monitor |
| IO9 | EXT CTRL | in | 9-pin, front | mouse (MU-1) or RC-100 remote | an MSX-type controller port by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp); another maker's mouse can short it ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html)) |
| IO10 | SCSI | in, out | DB-25 | SCSI, the unit fixed at ID 7 | only with the HD5-IF option board; up to 4 devices |
| IO11 | Disk drive | in, out | built in | 3.5" double-density (720 KB) | |
| IO12 | Mains | in | IEC | AC | 32 W |

The S-330 has a 1U panel with an LCD, two RGB/monochrome monitor connectors, no LINE/MIC switch and no SCSI
(documented: [S-330 owner's manual](https://cdn.roland.com/assets/media/pdf/S-330_OM.pdf),
[supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)).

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

All sound is digital from the input converter to the output converters. Chips as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp) models the S-550 (reported).

```mermaid
flowchart LR
  i([input]):::ext --> adc["A/D"]:::conv --> wave["RF5C36 sampler chip"]:::dig
  ram["wave RAM"]:::dig <--> wave
  wave --> tvf["MB654419U + TVF16: filters"]:::dig --> dac["D/A, BU3905 outputs"]:::conv --> o([mix, 8 outputs]):::ext
  cpu["8095 (MCS-96), 12 MHz"]:::dig -.-> wave & tvf
  fd([floppy]):::ext -.-> fdc["WD1772"]:::dig -.-> cpu
  m([MIDI, mouse]):::ext -.-> cpu
  cpu -.-> vdp["TMS3556 video"]:::dig -.-> mon([monitor]):::ext
  scsi(["SCSI (HD5-IF)"]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The S-330 uses Roland's SA-16 in place of the RF5C36 and has no SCSI (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)).

### Logical: inside the sampler chip, stock firmware

```mermaid
flowchart LR
  subgraph S["sampler chip and filter, as the OS sets them"]
    direction LR
    w["wave segments, 12-bit"]:::dig --> p["pitch: loop, start, end"]:::dig --> f["TVF, LFO, envelope"]:::dig --> a["TVA, envelope"]:::dig
  end
  os["system program from disk"]:::dig -.-> p & f & a
  a --> out([outputs]):::ext
  class S box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known for the S-550 or S-330. The related W-30 has owner-written programs loaded from disk ([hsiboy/roland-w30-tools](https://github.com/hsiboy/roland-w30-tools)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 12-bit at 30 or 15 kHz; on the S-550 four wave banks of 7.2 s at 30 kHz (28.8 s), on the S-330 two (14.4 s) | converter, digital | documented |
| K2 | Voices | 16, in up to eight parts on eight MIDI channels | digital | documented |
| K3 | Tones and patches | S-550: 64 tones, 32 patches; S-330: 32 tones, 16 patches. A sub-tone reuses another tone's wave with its own settings | digital | documented |
| K4 | Filter | time-variant filter (TVF) with key follow, envelope and LFO | digital (MB654419U and TVF16 by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)) | documented; reported |
| K5 | Amplifier | time-variant amplifier (TVA), 8-stage envelope | digital | documented |
| K6 | Wave editing | truncate, mix, combine, digital filter, loop, wave draw with the mouse | digital (software) | documented |
| K7 | Outputs | mix out plus eight individual outputs | converter, analogue | documented |
| K8 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | S-550: Intel 8095-90 (MCS-96), 24 MHz crystal ÷ 2; S-330: 8095-90 (an N8097-90 noted on the board) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)); code (the boot ROM names an i8096) |
| P2 | Program memory | a 16 KB boot ROM, two identical PROMs on the S-550, each holding the whole 16 KB; the system program comes from disk | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp), which loads both chips at the same place); code (the image reads as one program from `0x0000`) |
| P3 | Sound engine | Roland sampler chip: RF5C36 (part 15229840) in the S-550, SA-16 (15229874) in the S-330 | reported ([MAME's roland_sa16.cpp](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_sa16.cpp)) |
| P4 | Resolution, rates | 12-bit; 30 kHz and 15 kHz | documented |
| P5 | Polyphony | 16 voices | documented |
| P6 | Display | S-550: a 16-character panel display (its uPD7537C controller not dumped); S-330: a character LCD (HD44780). Full editing needs a monitor | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp)) |
| P7 | Hard disk | S-550 only, with HD5-IF: up to 80 MB formatted per drive | documented ([supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)) |
| P8 | CD-ROM | S-550 only: Roland's CD-5 (a Sony CDU-6111 mechanism) is the only drive known to work | documented ([supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)) |

## Chips

From [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp); addresses are the CPU's 64 KB map.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Intel 8095-90 | CPU (MCS-96), MIDI through its serial port | — | reported |
| H2 | WD1772 | floppy controller | S-550 `0xC800`–`0xC807` | reported |
| H3 | TI TMS3556 | video (monitor) | S-550 `0xD000`–`0xD004`; S-330 the same | reported |
| H4 | Roland RF5C36 / SA-16 | sampler chip, on the high byte of `0xC000`–`0xFFFF` | `0xC000`–`0xFFFF` | reported |
| H5 | Fujitsu MB654419U + TVF16 | filters, eight outputs | S-550 `0xF000`–`0xF01F` | reported |
| H6 | BU3905 | output demultiplexer | S-550 `0xE800`–`0xE81F` | reported |
| H7 | Fujitsu MB89352 | SCSI controller, on the HD5-IF board | S-550 `0xF800`–`0xF81F` | reported |
| H8 | NEC uPD7537C | S-550 panel display controller (not dumped) | — | reported |
| H9 | Hitachi HD44780 | S-330 LCD controller | S-330 `0xC300`–`0xC302` | reported |

## Memory map

The CPU's map as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp) models it (reported, read from the driver, not a schematic).

| ID | Range | S-550 | S-330 | Tag |
|---|---|---|---|---|
| A1 | `0x0000`–`0x1FFF` | boot ROM, or banked RAM | boot ROM, or one of seven 8 KB RAM blocks, chosen at `0xC600` | reported |
| A2 | `0x2000`–`0x3FFF` | boot ROM | boot ROM | reported; code (the vectors at `0x2000` and reset at `0x2080`) |
| A3 | `0x4000`–`0x7FFF` | common RAM | common RAM | reported; code (the interrupt handlers' place) |
| A4 | `0x8000`–`0xBFFF` | banked RAM | banked RAM | reported |
| A5 | `0xC000`–`0xFFFF` | I/O, with the sampler chip on the high byte | I/O and the sampler chip | reported |

The wave RAM is the sampler chip's own memory, not in the CPU's map (reported).

## Sources

The S-550 and S-330 owner's manuals and Roland's supplemental notes; [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp) for the chips. Details in [sources.md](https://wiki.jamtronix.com/s-550/sources/index.md).
