# Kurzweil K2000R, K2500R and K2600R: hardware

## I/O

K2600R unless marked; the K2000R and K2500R are similar.

All rows: documented (Kurzweil's K2600R and K2500R pages, K2600 Reference Guide), unless a row says otherwise.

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
  subgraph CPU["68301 program (K2000 2.0J, read in part)"]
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
| P2 | CPU (K2500, K2600) | a 68020-class part: the boot code of both OS uses `MOVEC` and `MOVES`; which part is not settled here | code |
| P3 | Program memory (K2000) | engine EPROMs HI and LO (TMS27C040, 512 KB each, at U6 and U3 in MAME's set) and setup EPROMs HI and LO (M27C1001, 128 KB each, at U5 and U2); the K2500 and K2600 use flash | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)); documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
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
| H4 | Mitsubishi M37450 | panel, keyboard and LED scanner, 16 KB internal ROM; 10 MHz; also LCD contrast and audio switching | serial link | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H5 | Hitachi HD6303 | loads the effects processor's programs | — | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H6 | DigiTech DSP256 | effects (K2000) | — | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H7 | NEC µPD72064 | floppy controller | `0x720000` | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H8 | 5380-type SCSI controller | SCSI | `0x780000` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H9 | Toshiba T6963C | LCD controller | `0x700000` | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| H10 | LCD module, Sanyo LM24014H | the 240 × 64 display | `0x700000`–`0x700003`, low byte lane | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| H11 | GAL at U35, engine board | the memory manager: its swap bit gives CPU block 0 to RAM and block 1 to the boot and setup EPROMs | `0x7E0000` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), after the service manual) |
| H12 | GALs `pseudo_v4d` (U11), `sndram_v1` (U50), `godot_v5` (U10) | glue logic; `godot` selects the ROMs | — | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |

## Memory map

K2000. The ranges are MAME's, which its driver takes from the K2000 service manual (reported: [MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)); the run-time placement of ROM and RAM was checked in the 2.0J code (code). Nothing was checked on a unit.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x1FFFFF` | engine ROM and work RAM, swapped by a control bit ([A8](#A8)): at reset the ROM is at `0x0`, so the reset vectors are read there; the running OS has work RAM at `0x0` and the program ROM at `0x100000`, where 2.0J is linked (2,085 absolute references in `0x100000`–`0x1FFFFF`, none in low memory) | code (the run-time placement); reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A2 | `0x280000`–`0x2BFFFF` | setup ROM, 256 KB (the two setup EPROMs interleaved): factory programs and setups, header `SROM` | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn), [MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A3 | `0x400000` | PRAM expansion; the 68301's registers are moved here | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp), [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A4 | `0x5F0000` | sample chip voice registers, 32 bytes a voice | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A5 | `0x600000`, `0x680000` | the two Hobbes chips | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A6 | `0x700000`–`0x7E0000` | LCD, floppy, SCSI and the control latch | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A7 | `0x800000`–`0xFFFFFF` | banked window on sample memory (inferred by the project) | reported ([rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn)) |
| A8 | `0x7E0000` | swap-bit control, written: bit 4 clear puts the ROM at `0x0` and RAM at `0x100000`, set swaps them | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A9 | `0x500000`–`0x5004FF` | Calvin's memory and control registers | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A10 | `0x700000`–`0x700003` | the LCD, on the low byte lane | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A11 | `0x780000`–`0x78FFFF` | RAM in MAME's map, where [H8](#H8) puts the SCSI controller; the boot expects the value 4 at `0x78000B` | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| A12 | `0x1052`, in the banked block | battery voltage and the scanner's software version, read | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |

## Interfaces

| ID | Item | What | Tag |
|---|---|---|---|
| N1 | MIDI | on the TMP68301's own serial port; not yet wired up in MAME | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| N2 | Debug port | the TMP68301's second serial channel (RXD2, TXD2) | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |
| N3 | CPU clock | open: MAME's machine set-up runs it at 12 MHz, a comment in the same driver says 16 MHz; not measured | reported ([MAME krz2000.cpp](https://github.com/mamedev/mame/blob/master/src/mame/kurzweil/krz2000.cpp)) |

## Sources

Kurzweil's manuals and support pages; the K2000 OS 2.0J code; MAME; [rommix0/kurzweil-k2000-reborn](https://github.com/rommix0/kurzweil-k2000-reborn), which also cites the K2000 service manual. Details in [sources.md](https://wiki.jamtronix.com/k2000/sources/index.md).
