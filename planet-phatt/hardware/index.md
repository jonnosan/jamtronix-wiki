# E-mu Planet Phatt and Carnaval: hardware

No schematic or service manual was found. The connectors and figures are from the
[Planet Phatt manual](https://www.polynominal.com/Emu-planet-phatt/emu-planet-phatt.pdf) (documented); the CPU, EPROMs
and bus from [MAME's emu68k driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), which runs
the Planet Phatt, Carnaval and Orbit on one machine model, and the voice chips and DACs from
[polynominal.com's Carnaval page](https://www.polynominal.com/emu-carnaval/index.html) (reported). The
[Orbit 9090](https://wiki.jamtronix.com/orbit-9090/hardware/index.md) folder has the shared board read from its code and a board photo.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN L, R | out | 2 × 1/4" jack | two mono unbalanced jacks making a stereo pair; R alone is mono | +4 dBV max, 1 kΩ (documented) |
| IO2 | SUB 1 L, R | out; in | 2 × 1/4" TRS | mono unbalanced send on the tip, return into Main on the ring, each | documented |
| IO3 | SUB 2 L, R | out; in | 2 × 1/4" TRS | as SUB 1 | documented |
| IO4 | Headphones (front) | out | 1/4" jack | stereo | documented |
| IO5 | MIDI IN, OUT, THRU | in; out; thru | 5-pin DIN | MIDI | documented |
| IO6 | Power | in | mains inlet, type not stated | 100–250 V AC, 50/60 Hz, 25 W | documented |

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

Digital up to the DACs, analogue after. The voice chips are the Orbit's (inferred: same hardware).

```mermaid
flowchart LR
  srom["sample ROM, 8 MB"]:::dig --> g["E-mu voice chips (as the Orbit's G and H)"]:::dig --> dac["6 × AD1861, 18-bit"]:::conv --> an["output stages"]:::ana
  an --> m([MAIN L, R; phones]):::ext
  an --> s([SUB 1, SUB 2]):::ext
  ctl([MIDI, buttons, wheel]):::ext -.-> io["I/O: an MFP in MAME's model"]:::dig -.-> cpu["68000, 10 MHz"]:::dig
  rom["2 × 27C2001, 512 KB"]:::dig -.-> cpu
  ram["battery RAM"]:::dig -.-> cpu
  cpu -.-> lcd["2 × 16 LCD"]:::dig
  cpu -.-> g
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice chips, stock firmware

One voice of 32, from the manual's signal flow: each preset has a primary and a secondary layer.

```mermaid
flowchart LR
  s["sample: pitch, start, reverse"]:::dig --> f["filter: 17 types, Z-plane among them"]:::dig --> a["amplifier"]:::dig --> p["pan"]:::dig --> o["Main, Sub 1 or Sub 2"]:::dig
  l["2 LFOs"]:::dig -.-> s
  l -.-> f
  e["envelopes: volume, auxiliary"]:::dig -.-> a
  e -.-> f
  k["key, velocity, MIDI controllers"]:::dig -.-> f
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
| K1 | Sound source | 16-bit samples from ROM, played at 39 kHz; no sample RAM | digital | documented |
| K2 | Filter | one per layer, 17 types (low-, high- and band-pass, Z-plane sweeps, vowels, phaser) | digital | documented; the list reported ([polynominal.com](https://www.polynominal.com/emu-carnaval/index.html)) |
| K3 | Envelopes, LFOs | volume and auxiliary envelopes, two LFOs, MIDI-syncable | digital | documented |
| K4 | Chorus | a second detuned voice | digital | documented |
| K5 | Beats | 100 drum patterns in ROM, 28 user Songs, tempo 1–255 or MIDI clock, X-Factor | software on the CPU | documented |
| K6 | Effects | none | — | documented ([Sound On Sound](https://www.soundonsound.com/reviews/emu-carnaval-latin)) |
| K7 | Conversion | six 18-bit DACs | converter | documented (18-bit outputs); the part reported |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68000 at 10 MHz (MC68HC000FN10 by polynominal.com) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp); [polynominal.com](https://www.polynominal.com/emu-carnaval/index.html)) |
| P2 | Program memory | two 27C2001 EPROMs, 256 KB each, high and low bytes, 512 KB at address 0 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P3 | RAM | battery-backed, at the top of the address space; MAME maps 16 KB at 0xFFC000, the Orbit's code uses 64 KB from 0xFF0000 | reported; the Orbit's code |
| P4 | Sample ROM | 8 MB, not expandable (Carnaval: 297 samples) | reported ([polynominal.com](https://www.polynominal.com/emu-carnaval/index.html)) |
| P5 | Voices | 32, 16-part multitimbral; 640 presets, 384 in ROM and 256 user | documented |
| P6 | Outputs | 6: Main stereo and two stereo Sub pairs; 18-bit, 39 kHz playback | documented |
| P7 | Display | 2 × 16 characters, backlit | reported ([Sound On Sound](https://www.soundonsound.com/reviews/emu-carnaval-latin)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 68000 (MC68HC000FN10) | CPU | — | reported |
| H2 | 2 × 27C2001 (Carnaval: ST M27C2001) | program, high and low bytes | 0x000000–0x07FFFF | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| H3 | HD44780-type LCD controller | display | 0x600080–0x600083 | reported (MAME) |
| H4 | I/O: modelled by MAME as an MC68901 MFP; an E-mu chip that is MFP-like but not a plain 68901, as on the Orbit | MIDI, timers, buttons | 0x600100–0x60012F | reported (MAME); code (the offsets the code uses do not fit a 68901) |
| H5 | Voice chips: the Orbit's pair, the G-chip (sample addresses, 32 voices) and the H-chip (filter, level) | sample playback and filters | 0x800000 (MAME: writes ignored) | reported; code (the diagnostics test a G-chip and an H-chip) |
| H6 | 6 × AD1861 | DACs | — | reported ([polynominal.com](https://www.polynominal.com/emu-carnaval/index.html)) |

## Memory map

From [MAME's phatt map](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) (reported). The
[Orbit's map](https://wiki.jamtronix.com/orbit-9090/hardware/index.md#memory-map), read from its OS, is far more detailed and very probably applies
to the same board (inferred).

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | 0x000000–0x07FFFF | program EPROMs | reported |
| A2 | 0x600080–0x600083 | LCD | reported |
| A3 | 0x600100–0x60012F | I/O chip, odd bytes; `0x600112` read at reset for the diagnostics test | reported; code |
| A4 | 0x800000–0x8003FF | the first voice chip, writes ignored in MAME | reported |
| A5 | 0xFFC000–0xFFFFFF | RAM in MAME's model; the code keeps the device ID at `0xFFFFC84B`, the module type at `0xFFFFD0FC` and the current beat at `0xFFFFC9EE`, and sets the stack at `0xFFFFFE` | reported; code |

## Sources

The manual, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) and
[polynominal.com](https://www.polynominal.com/emu-carnaval/index.html); full list in [sources.md](https://wiki.jamtronix.com/planet-phatt/sources/index.md).
