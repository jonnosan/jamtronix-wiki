# Access Virus TI: hardware

No service manual or schematic was found. What is here is what the OS 5.1.7.00 update package shows: the DSP's memory
and I/O, read from its code. That the control MCU is 8051-family, and its side of the link to the DSP, are reported by
[redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex). The part numbers usually
given for the MCU and the DSPs are not confirmed here.

## I/O

All rows: code (the OS 5.1.7.00 DSP code), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | USB | in and out | not stated | two virtual MIDI cables: MIDI data, and the panel's echo for the editor ([N3](https://wiki.jamtronix.com/virus-ti/midi-documented/index.md#N3)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)); whether it powers the unit not stated |
| IO2 | Audio outputs | out | not stated | from the DSP's ESAI audio port ([A4](#A4)) | the sockets not stated |

Other sockets (MIDI, inputs, power) are not stated in the sources used here.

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

As far as the update package shows it. The DSP family is from the code; converters and output stages are not named in
the sources.

```mermaid
flowchart LR
  usb([USB]):::ext -.-> mcu["8051-family control MCU, its OS in its own flash"]:::dig
  mcu -.->|"HDI08 host port: boot stream, parameters"| dsp["DSP56300-family DSP"]:::dig
  sram["unified external SRAM from 0x40000: engine code, wavetables"]:::dig --> dsp
  dsp -.->|"USB-MIDI packets, status"| mcu
  dsp -->|"ESAI audio port"| outs([audio outputs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP56300, stock firmware

The TI's DSP program (OS 5.1.7.00) has 384 functions and 10,433 instructions. A little start-up and fast-handler code
sits in internal program RAM; the synthesis engine itself runs from external memory ([A1](#A1), [A2](#A2)). How its
code divides into oscillators, filters and effects was not mapped.

```mermaid
flowchart LR
  subgraph DSP["DSP program, OS 5.1.7.00"]
    direction LR
    init["vectors, start-up, fast handlers: internal P RAM"]:::dig -.-> eng["synthesis engine and wavetables: external SRAM; blocks not mapped"]:::dig
  end
  mcu["control MCU: boot stream and parameters over the host port"]:::dig -.-> DSP
  eng --> out(["ESAI: audio outputs"]):::ext
  class DSP box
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
| K1 | Synthesis engine | DSP code in unified external SRAM from `0x40000`, with its wavetables; its blocks not mapped | digital (DSP) | code |
| K2 | Converters, analogue path | not named in the sources used | — | — |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 8051-family control MCU, an ST uPSD3212CV; its code not read (not in the update package) | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| P2 | DSP | DSP56300 family, the code read; two DSP56367 in the TI, two DSP56321 in the TI2 | code; the part numbers reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex), [Gearmulator](https://github.com/dsp56300/gearmulator)) |
| P3 | Program memory | the MCU's OS in the MCU's own flash, not in the update package; the DSP program is a 1 MiB boot image sent through the host port at boot ([T3](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T3), [B1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#B1)); where the unit stores it was not examined | code (the package and boot image); that the MCU sends it inferred |
| P4 | DSP RAM | unified external SRAM for P, X and Y from `0x40000`; the image fills it up to `0x6F8BC` | code |
| P5 | Display | the package's display images are 128 × 40 at one bit a pixel | code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8051-family MCU | panel, MIDI and USB, presets, DSP boot | DSP mailboxes in its XDATA ([A5](#A5)) | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| H2 | DSP56300-family DSP | sound; HDI08 host port to the MCU, ESAI audio port | host port X:`FFFFC0`–`FFFFC7` | code |

## Memory map

The DSP's map is for the TI and TI2 image of OS 5.1.7.00.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | P internal `0x0`–`0x124B` | interrupt vectors, start-up code and fast handlers; the start-up code at P:`0xD0C` sets the address attribute registers and jumps to P:`0x51F8F` | code |
| A2 | unified external P, X, Y `0x40000`–`0x6F8BC` | the synthesis engine's code and the wavetables, loaded by X and Y writes of the boot stream | code |
| A3 | X and Y internal | state at `0x16`, `0x50`, `0xC00`, `0xB0E` and `0x1E70` | code |
| A4 | X I/O `0xFFFF80`–`FFFFFF` | the HDI08 host port at `FFFFC0`–`FFFFC7`, the ESAI audio port at `FFFFB0`–`FFFFBF`, DMA, PLL, bus control and address attribute registers at `FFFFD8`–`FFFFFF` | code |
| A5 | control MCU's XDATA | DSP mailboxes at `0x0000` and `0x0100`, an inbound parameter ring at `0x0D00` | reported ([redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |

The classic Virus C's DSP program shares this start-up and host-port code; how the two engines differ is on the [classic Virus page](https://wiki.jamtronix.com/virus/hardware/index.md#D5) (code).

## Sources

No schematic or service manual; the DSP's map from the update package's code; the MCU side from
[redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex). Full list in [sources.md](https://wiki.jamtronix.com/virus-ti/sources/index.md).
