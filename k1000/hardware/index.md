# Kurzweil 1000 series: hardware

No schematic was read for this page. The chips and addresses come from
[yuyoi/Kurzweil-1000-Rosetta's notes](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md), from
the GX's chips and its code; the socket
and jumper facts from [K1000.net's upgrade page](https://www.k1000.net/upgrades/upgradeprocess1/). All reported.

## I/O

All rows: reported (the sources named above), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Audio out L, R | out | 2 × 1/4" jack | one stereo pair, two mono jacks; balancing not stated | one stereo output a module (reported: [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| IO2 | MIDI In, Out, Thru | in, out | 5-pin DIN | MIDI | Thru not confirmed |
| IO3 | Power | in | not stated | mains | |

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

Digital to the DAC; the DAC filters roll off at about 10.25 kHz on the PX, 12.5 kHz on the others (reported: owners, in
[yuyoi/Kurzweil-1000-Rosetta's notes](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)).

```mermaid
flowchart LR
  io([buttons, MIDI]):::ext -.-> cpu["MC68000P10"]:::dig
  pgm["PRO PGM EPROMs U21, U32"]:::dig -.-> cpu
  set["SETUP EPROMs U22, U33"]:::dig -.-> cpu
  cpu -.-> arn["Arnold 0, Arnold 1"]:::dig
  wav["wave ROMs U50-U61, 4 banks of 3"]:::dig --> mux["data mux: 3 bytes to 2 words"]:::dig --> arn
  arn --> dac["DAC"]:::conv --> flt["output filter"]:::ana --> out([L, R]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Arnold chips, stock firmware

The Arnold chips' insides are not known; the voice as the OS and the reviews describe it.

```mermaid
flowchart LR
  p["program: up to 4 layers"]:::dig -.-> k["keymap: key to soundfile entry"]:::dig -.-> s["soundfile: start, loop, end"]:::dig
  s -.-> a["Arnold: plays 12-bit samples; inside unknown"]:::dig
  m["OS: LFOs, ASRs, chorus, vibrato, tremolo as layers"]:::dig -.-> a
  a --> dac["DAC"]:::conv
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The OS is unchanged by [K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta); it writes new SETUP chips and
fills empty wave banks, so the same diagram holds with more soundfiles (reported; not yet tried on a unit).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Samples | 12-bit sign-magnitude words, two to every three bytes (one byte from each of chips X and Y, a nibble each from Z); base rate about 30.2 kHz | digital | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)) |
| K2 | Voices | 20 (24 on the PX), played by the two Arnold chips | digital | reported |
| K3 | Filters | none | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| K4 | Modulation | two LFOs and two ASRs a layer, two global LFOs and ASRs; chorus, vibrato, tremolo, phaser and Leslie made from layers | digital, in the OS | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| K5 | Effects | none beyond K4 | — | reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola MC68000P10 (10 MHz part) | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)) |
| P2 | Program memory | 128 KB program (two 27512) and a SETUP pair (two 27512; 32 KB parts on the original PX) | reported |
| P3 | RAM | two TC55257 (32 KB each), battery backed; user area 24 KB | reported |
| P4 | Sound engine | two custom "Arnold" chips; 20 voices (PX 24) | reported |
| P5 | Wave ROM | 12 sockets of 512 KB (27C040 class) for at most 6 MB; owners also fit 27C080 parts, closing JP05 (high sample-ROM address bits) if the unit then fails to boot | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md), [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |
| P6 | Display | LCD, HD44780-style command set | reported |
| P7 | Panel | 8 buttons on most modules; 23 on the GX and AX | reported |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC68000P10 | CPU | — | reported |
| H2 | 2 × 27C512 (U21 high, U32 low) | PRO PGM: the OS | `0x000000` | reported |
| H3 | 2 × 27C512 (U22 high, U33 low) | SETUP: programs, keymaps, soundfiles | `0x020000` | reported |
| H4 | Arnold 0 (U16), Arnold 1 (U29); custom, VC2708-0001 / KMS66000101A | sample playback | `0x400000`, `0x480000` | reported |
| H5 | 12 × 512 KB wave ROMs, U50–U61 | samples, banks at `0x800000`, `0xA00000`, `0xC00000`, `0xE00000` in the sound address space | — | reported |
| H6 | 2 × TC55257 | battery RAM | `0x800000` | reported |
| H7 | timer (U48) | timer | `0x500001` | reported |
| H8 | probably two 6850-type UARTs | MIDI, and one more | `0x580001`, `0x780001` | reported; the type inferred there |

## Memory map

The GX's PRO PGM V2.2 and SETUP V2.5, from
[yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md) (reported).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x01FFFF` | PRO PGM; stack `0x8003F0`, reset `0x404` | reported; code (2.1) |
| A2 | `0x008FFC` | the "EROM" object tag checked at boot | reported |
| A3 | `0x020000`–`0x03FFFF` | SETUP ("SROM") | reported |
| A4 | `0x400000`, `0x480000` | Arnold 0, Arnold 1: voice registers at `+0x000`, more at `+0x180`, `+0x200`, `+0x400` | reported |
| A5 | `0x500001`–`0x50000F` | timer: the level 2 interrupt at `0x21DE` reads its status at `0x500003` and a count at `0x500005`, and counts ticks | reported; code (2.1) |
| A6 | `0x580001`, `0x780001` | written `0x03` at start-up (UART reset) | reported |
| A7 | `0x600001`, `0x600003` | LCD data, command | reported |
| A8 | `0x680001` | output latch | reported |
| A9 | `0x700001` | front-panel buttons, active low | reported |
| A10 | `0x800000`–`0x80FFFF` | RAM; user area `0x808000`–`0x80DFFF`, cleared by a hard reset | reported |
| A11 | `0x880000` | read once at reset; purpose unknown | reported |

## Sources

Others' notes on the chips and firmware, and K1000.net's upgrade page; see [sources.md](https://wiki.jamtronix.com/k1000/sources/index.md).
