# MIDItemp MP-44: hardware

Everything here is from the [Music Technology review](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)
of December 1990 and an owners' thread on the [VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152) (read
through a search summary: the forum refuses scripts). No service manual, schematic, board photo or chip list was found.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN 1–4 | in | 5-pin DIN, rear | MIDI | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| IO2 | MIDI OUT 1–4 | out | 5-pin DIN, rear | MIDI | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| IO3 | Footswitch | in | 6.3 mm jack, rear | switch | starts songs, steps Jobs, calls the next loaded song (reported: [Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| IO4 | Floppy drive | in, out | built in, 3.5-inch | double-sided double density; reads Atari ST and PC disks; about 20 KB a second | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| IO5 | Mains | in | fixed cable | AC | internal supply, so no DC polarity applies; power switch on the front (reported: [Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

No audio in or out: the unit only moves MIDI.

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

The unit makes no sound: solid arrows carry MIDI data, dotted arrows control.

### Physical: chips and sockets

All digital. No chip is identified; the boxes are the functions the review describes, and their split into chips is
inferred.

```mermaid
flowchart LR
  ins([MIDI IN 1-4]):::ext --> cpu["CPU, not identified"]:::dig
  cpu --> outs([MIDI OUT 1-4]):::ext
  ep["EPROM, socketed"]:::dig -.-> cpu
  bram["battery RAM: matrix programs"]:::dig -.-> cpu
  ram["song RAM, 247 KB to 4 MB"]:::dig --> cpu
  cpu --> ram
  fd([floppy drive]):::ext --> cpu
  cpu --> fd
  panel([keys, LCD 2 x 20, footswitch]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

The data path the review describes for one input, as one box per stage; how the program does it is not known.

```mermaid
flowchart LR
  subgraph CPU["CPU program, not read"]
    direction LR
    rx["input port"]:::dig --> flt["filters"]:::dig --> rt["route: standard, multi, manifold"]:::dig --> vel["velocity, split, transpose"]:::dig --> tx["output ports"]:::dig
    seq["sequencer, 64 tracks"]:::dig --> tx
    rx --> seq
  end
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
| K1 | Matrix | 4 × 4, built on MIDItemp's PMM-88 patchbay; two banks of 128 programs | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| K2 | Real-time processor | filters, velocity, splits, transpose per input | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| K3 | Sequencer | SMF play and record, 384 ppqn, up to 64 tracks as memory allows | digital | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| K4 | Sound generation | none | — | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | a 6502 family CPU; the part not identified | code (6502 code and vectors) |
| P2 | Program memory | one EPROM in a socket; a 27C256 (32 KB) by the label of the v1.09 image in a public EPROM collection | reported ([VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152)); the type inferred |
| P3 | Song memory | 247 KB, about five or six songs; expandable to 4 MB, by what means not stated | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P4 | Matrix memory | battery-backed RAM, two banks of 128 programs | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P5 | Display | 2 × 20 characters, backlit LCD | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P6 | Controls | MATRIX MODE and SEQ MODE (blue), cursor up and down, EXIT/LOAD and ENTER/SAVE (grey), ten number keys | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P7 | Case | 1U, 19-inch, black; runs hot round the display and supply | reported ([Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | EPROM, 27C256 by its image's label | program | — | reported ([VOGONS forum](https://www.vogons.org/viewtopic.php?p=790152): socketed); the type inferred |

No other chip has been named in anything found.

## Memory map

From the 1.09 code; no schematic was found, so the decode's exact edges are not known.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x7FFF` | RAM and I/O: the per-port MIDI state at `0x19E9` and `0x1A7E`, the NMI and IRQ handlers at `0x16A0` and `0x16C2` | code; inferred (the split) |
| A2 | `0x8000`–`0xFFFF` | the 27C256 program, reset vector `0x80A3` | code |
| A3 | about `0xBA00`–`0xC0FF` | I/O decoded over part of the ROM window: the program writes there (a 6502 write to ROM would do nothing): the MIDI output buffers at `0xBE00`–`0xBEC0`, a 16-register part at `0xBA80`–`0xBA8F`, and more at `0xBB00`, `0xBC00`, `0xC004`, `0xC086` | code; inferred (the edges and roles) |

## Sources

A review and an owners' thread; details in [sources.md](https://wiki.jamtronix.com/mp-44/sources/index.md).
