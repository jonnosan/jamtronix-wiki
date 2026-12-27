# Kurzweil K2000R, K2500R and K2600R: hardware

## I/O

K2600R unless marked; the K2000R and K2500R are similar.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mix L, R | out | 1/4-inch jacks | balancing not stated | |
| IO2 | Separate outputs (A–D pairs on the K2000) | out | 1/4-inch jacks | balancing not stated | close to the 18-bit DACs |
| IO3 | Headphones | out | jack | stereo | |
| IO4 | MIDI In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | |
| IO5 | SCSI | in, out | two 25-pin | SCSI-1 and SCSI-2, 8-bit single-ended; default ID 6 | |
| IO6 | Floppy drive | in, out | built in | 3.5-inch, 720 KB or 1.44 MB, DOS format | |
| IO7 | Sampling option | in, out | not stated; coaxial and optical digital out on the K2500 | analogue in, S/PDIF | SMP-R (K2000), SMP-2X (K2600) |
| IO8 | Mains | in | not stated | AC | |

From the K2600R and K2500R pages of [Kurzweil's site](https://kurzweil.com/k2600r/) and the K2600 Reference Guide (documented).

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

K2000. Everything is digital up to the DACs: a sample-fetching chip reads ROM and RAM, two DSP chips make the voices, and a separate effects processor follows.

```mermaid
flowchart LR
  rom["sample ROM 8 MB, ROM blocks"]:::dig --> sam["Calvin or Janis: sample fetch"]:::dig
  ram["sample RAM, SIMMs"]:::dig --> sam
  sam --> hob["2 × Hobbes: oscillators, DSP"]:::dig --> fx["DigiTech DSP256 effects"]:::dig --> dac["DACs"]:::conv --> out([mix, separate outs]):::ext
  cpu["TMP68301"]:::dig -.-> sam & hob
  scan["M37450 scanner"]:::dig -.-> cpu
  panel([keys, buttons, wheel]):::ext -.-> scan
  hd["HD6303 effects loader"]:::dig -.-> fx
  scan -.-> hd
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

From [MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp) and [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn) (reported). The K2500 and K2600 have 48 voices and, optionally, the KDFX effects; their chips were not found in public sources.

### Logical: inside the TMP68301, stock firmware

```mermaid
flowchart LR
  subgraph CPU["68301 program (not read)"]
    direction LR
    o["object database: programs, keymaps, samples"]:::dig -.-> v["voice set-up for Hobbes"]:::dig
    s["sequencer, MIDI, SysEx"]:::dig -.-> v
    d["disk, SCSI"]:::dig -.-> o
  end
  m([MIDI, scanner]):::ext -.-> s
  v -.-> h["Hobbes microcode, voices"]:::dig
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The OS supplies the Hobbes chips' microcode and per-tick coefficients (reported: [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)).

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 24 (K2000) or 48 (K2500, K2600); up to four oscillators a layer, 96 or 192 in all | digital | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| K2 | Synthesis | V.A.S.T.: 31 algorithms of DSP functions per layer | digital | documented; reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| K3 | Playback rate | up to 96 kHz; the K2500 and K2600 can skip samples to double the upward range | digital | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)) |
| K4 | Effects | K2000: DigiTech-based processor, mono; K2500, K2600: KDFX option | digital | documented; reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| K5 | Outputs | 18-bit DACs (K2600) | converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU (K2000) | Toshiba TMP68301 (68000 core with timers, serial ports and decoders); 16 MHz by the driver's notes, 12 MHz by its machine set-up | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| P2 | CPU (K2500, K2600) | not found | — |
| P3 | Program memory (K2000) | engine EPROMs HI and LO (512 KB each in MAME's set) and setup EPROMs; the K2500 and K2600 use flash | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)); documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| P4 | Object RAM | K2000 about 120 KB, 760 KB with PRAM; K2500 256 KB, 1,280 KB with PRAM; K2600 486 KB, 1,506 KB with PRAM | documented ([Kurzweil K2500R page](https://kurzweil.com/k2500r/)); reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| P5 | Sample ROM | K2000 8 MB, more with ROM blocks; K2600 12 MB to 44 MB | reported ([Wikipedia](https://en.wikipedia.org/wiki/Kurzweil_K2000), [Vintage Synth Explorer](https://www.vintagesynth.com/kurzweil/k2600)) |
| P6 | Sample RAM | up to 64 MB (K2000), 128 MB (K2500, K2600) in 72-pin SIMMs (K2600) | documented ([Kurzweil K2600R page](https://kurzweil.com/k2600r/)); reported ([Wikipedia](https://en.wikipedia.org/wiki/Kurzweil_K2000)) |
| P7 | Display | 240 × 64 dots, 8 lines of 40 characters | documented |
| P8 | Batteries | three AA cells keep the object RAM; low below about 3.2 V | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Toshiba TMP68301 | CPU (K2000) | internal registers at `0xFFFC00`, moved by the start-up code | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H2 | VLSI "Calvin" (early) or "Janis" (later and all K2500/K2600) | sample fetch and addressing | `0x500000` (Calvin, by MAME) | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H3 | 2 × VLSI "Hobbes" | voice DSP | `0x600000`, `0x680000` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H4 | Mitsubishi M37450 | panel, keyboard and LED scanner, 16 KB internal ROM | serial link | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H5 | Hitachi HD6303 | loads the effects processor's programs | — | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H6 | DigiTech DSP256 | effects (K2000) | — | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H7 | NEC µPD72064 | floppy controller | `0x720000` | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H8 | 5380-type SCSI controller | SCSI | `0x780000` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H9 | Toshiba T6963C | LCD controller | `0x700000` | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |

## Memory map

K2000, from code read by others; nothing checked here.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x1FFFFF` | engine ROM and battery RAM, swapped by a control bit; the OS is linked at `0x100000` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A2 | `0x280000` | setup ROM: factory programs and setups, header `SROM` | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A3 | `0x400000` | PRAM expansion; the 68301's registers are moved here | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A4 | `0x5F0000` | sample chip voice registers, 32 bytes a voice | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A5 | `0x600000`, `0x680000` | the two Hobbes chips | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A6 | `0x700000`–`0x7E0000` | LCD, floppy, SCSI and the control latch | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A7 | `0x800000`–`0xFFFFFF` | banked window on sample memory (inferred by the project) | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |

## Sources

Kurzweil's manuals and support pages; MAME; [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn), which also cites the K2000 service manual. Details in [sources.md](https://wiki.jamtronix.com/k2000/sources/index.md).
