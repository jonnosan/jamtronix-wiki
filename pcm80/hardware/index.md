# Lexicon PCM 80: hardware

The architecture and the memory map are from the PCM 80 **service manual** (Lexicon part number 070-10348); the
host ROM contents are read from the image. The PCM 80 is a multi-processor design on a host board and a DSP board.

## I/O

All rows: documented (the User Guide's I/O specifications), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Analog inputs L, R | in | 2 × XLR / 1/4" TRS combo | mono balanced each | 100 kΩ balanced, 50 kΩ unbalanced |
| IO2 | Analog outputs L, R (XLR) | out | 2 × XLR | mono balanced each | 125 Ω per side, max +18 dBu |
| IO3 | Analog outputs L, R (jack) | out | 2 × 1/4" TRS | mono balanced each | |
| IO4 | Digital in | in | RCA | digital stereo (S/PDIF) | 44.1 / 48 kHz |
| IO5 | Digital out | out | RCA | digital stereo (S/PDIF) | |
| IO6 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO7 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO8 | MIDI THRU | thru | 5-pin DIN | MIDI | |
| IO9 | FOOTSWITCH | in | 1/4" TRS | footswitch (two momentary) | |
| IO10 | FOOT CONTROLLER | in | 1/4" TRS | expression pedal | 100 Ω–10 kΩ |
| IO11 | Memory card slot | in, out | PCMCIA (68-pin, Type I) | SRAM memory card | Front panel, up to 1 MB |
| IO12 | Mains | in | IEC | mains power | 100–240 V |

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

Analogue only before the A/D and after the D/A; every effect is digital. The LexiChip-2 sits on the converters and the DSP56002 on the digital sockets; the Tacochip swaps sound between them once a sample. That the analogue sound passes through the LexiChip-2 is inferred from the service manual's clock list. More in [sound-chip.md](https://wiki.jamtronix.com/pcm80/sound-chip/index.md).

```mermaid
flowchart LR
  ain([Analog inputs L, R]):::ext --> pre["gain switch, INPUT knob"]:::ana --> ad["A/D, 18-bit"]:::conv
  din([S/PDIF in]):::ext --> rx["digital receiver"]:::dig
  ad --> lex["LexiChip-2"]:::dig
  rx --> dsp["DSP56002"]:::dig
  lex <--> taco["Tacochip"]:::dig <--> dsp
  lex <--> lm["DRAM, 256K x 18"]:::dig
  dsp <--> dm["DRAM, 256K x 18, or SIMMs"]:::dig
  lex --> da["D/A, 18-bit"]:::conv --> out["output stage, mute relays"]:::ana --> aout([Analog outputs L, R]):::ext
  dsp --> tx["digital transmitter"]:::dig --> dout([S/PDIF out]):::ext
  ctl([MIDI, panel, pedals]):::ext -.-> cpu["host CPU, V40"]:::dig
  rom["ROM, 256 KB; card slot"]:::dig -.-> cpu
  cpu -.->|"program, parameters"| dsp
  cpu -.->|"microcode"| z80["Z80"]:::dig -.-> lex
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the effects engine, stock firmware

Ten algorithms in two families. The DSP56002 runs one of five programs, with interpolating delay voices in it ([sound-chip.md](https://wiki.jamtronix.com/pcm80/sound-chip/index.md)). The LexiChip-2's microcode has not been read, so which chip runs which other block is not known.

**4-voice algorithms** (Concert Hall, Plate, Chamber, Inverse, Infinite): delays beside the reverb.

```mermaid
flowchart LR
  in["analogue + digital input levels"]:::dig --> dl["4 delay voices: level, feedback, pan"]:::dig --> mix["FX Mix"]:::dig
  in --> rv["reverb"]:::dig --> pd["2 post delays"]:::dig --> mix
  mix --> w["FX Width"]:::dig --> hc["high cut, FX Adjust"]:::dig --> o["dry/wet, to the D/A"]:::dig
  in -->|"dry"| o
  m["patches: LFO, envelopes, MIDI"]:::dig -.-> dl & rv
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**6-voice algorithms** (Glide>Hall, Chorus+Rvb, M-Band+Rvb, Res1>Plate, Res2>Plate): a special effect before or beside the reverb.

```mermaid
flowchart LR
  in["input pans"]:::dig --> v["6 voices: glide, chorus, band filter or resonator"]:::dig --> mix["FX Mix"]:::dig
  v -->|"Glide, Res1, Res2"| rv["hall or plate reverb"]:::dig
  in -->|"Chorus, M-Band"| rv
  rv --> mix --> o["dry/wet, to the D/A"]:::dig
  in -->|"dry"| o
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
| K1 | Sound source | none: it processes its inputs. The resonator algorithms ring at a set pitch when sound excites them | — | documented |
| K2 | Input | analogue gain, then the A/D; digital input mixed in after it, each with its own level | analogue, converter, digital | documented |
| K3 | Reverb | five stereo types, one per algorithm | digital, chip not traced | documented |
| K4 | Delays, chorus, glide | four or six voices, each with level, delay, feedback and pan; up to 42 s of stereo delay with SIMMs in some algorithms | digital, chip not traced | documented |
| K5 | Filters | high cut on the output; a filter for each voice in M-Band+Rvb | digital, chip not traced | documented |
| K6 | Modulation | the V40 has a 1 ms LFO interrupt and works out the patches | digital, V40 | documented (the interrupt); inferred (the patches) |
| K7 | Conversion | 18-bit A/D and D/A at 44.1 or 48 kHz | converter | documented |
| K8 | Output | balanced drivers; relays mute at power on and off | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Host CPU | **NEC V40 (µPD70208), 8 MHz** (a 16 MHz crystal, halved): an 8086-family part, 16-bit real-mode x86 with an 8-bit external bus, plus an on-chip interrupt controller, DMA, three timers and an async serial port. It runs the UI, the MIDI serial port, the footswitch/pedal and S/PDIF, and downloads the DSP-side code at boot | documented: service manual; code |
| H2 | DSP engine | Lexicon's proprietary **LexiChip-2** and **Tacochip** ASICs plus a **Motorola DSP56002**; a **Zilog Z80** slave processor does housekeeping for the LexiChip-2 | documented: service manual |
| H3 | Host program memory | one **256 KB ROM** (a 27C020 EPROM): the V40 program plus the downloaded DSP56002 code and the Z80/LexiChip microcode | documented: service manual; code |
| H4 | Host RAM | **256 KB DRAM** working memory (V40 auto-refresh) and **32 KB battery-backed NVRAM** for user data and the error log | documented: service manual |
| H5 | Slave RAM | **8 KB** SRAM on the Z80 slave bus | documented: service manual |
| H6 | Audio | 18-bit A/D (CS5389) and D/A (AD1865, after an SM5813 8× digital filter); S/PDIF coax in/out (44.1 / 48 kHz); relays mute the outputs at power on/off | documented: service manual |
| H7 | Analogue I/O | 2 × balanced combined XLR / 1/4" TRS inputs; 2 × 1/4" TRS and 2 × XLR balanced outputs; FOOTSWITCH (TRS, two switches) and FOOT CONTROLLER (TRS pedal) jacks | documented |
| H8 | Expansion | a PCMCIA Type I SRAM card slot (64 KB–1 MB) for user storage and software updates; 30-pin true-parity SIMMs of 1M, 4M or 16M × 9, in pairs, that replace the DSP56002's on-board delay memory | documented: service manual |

## Chips

| ID | Part | Role | Designator / address | Tag |
|---|---|---|---|---|
| C1 | NEC V40 (µPD70208) | host CPU | U46 | documented: service manual |
| C2 | LexiChip-2 | reverb/effects DSP ASIC | U19 on the DSP board | documented: service manual |
| C3 | Zilog Z80 | slave processor, loads and changes the LexiChip-2's microcode | U34, with 8 KB SRAM U33 on the `$A0000` bus | documented: service manual |
| C4 | Motorola DSP56002 | DSP at 40 MHz, reached through its host port; S/PDIF audio and part of the effects | U13, at `$90000` | documented: service manual; code |
| C5 | Tacochip | Lexicon ASIC: two memory banks swapped every sample, passing sound between the LexiChip-2 and the DSP56002 | U12 on the DSP board | documented: service manual |
| C6 | NVRAM (battery-backed SRAM, 32 KB) | user registers, setups and the error log; 3 V lithium backup | U38, at `$B0000` | documented: service manual |
| C7 | Program EPROM (27C020 / 27C2001, 256 K×8) | host ROM; a 27C040 (512 K×8) may be fitted, its lower half mapping to `$40000` | U39, at `$C0000` | documented: service manual |
| C8 | DRAM (two 44256, 256K × 4) | V40 working RAM | U51, U52, at `$00000` | documented: service manual |
| C11 | DRAM (two 256K × 18, HM514280 type) | delay memory: one for the DSP56002 (U2), one for the LexiChip-2 (U14) | on the DSP board | documented: service manual |
| C12 | CS5389, SM5813, AD1865 | A/D; digital filter; stereo D/A | U7, U12 and U11 on the host board | documented: service manual |
| C13 | CS8412, CS8402 | S/PDIF receiver and transmitter | U19, U22 on the host board | documented: service manual |
| C9 | GAL20V8 | address decode for the host memory map | U49 | documented: service manual |
| C10 | Crystals | 16 MHz (V40), 25.8 MHz (LexiChip), plus Y2 12.28 MHz and Y3 11.28 MHz (the 44.1 / 48 kHz audio clocks) | — | documented: service manual |

## Memory map

The host V40 address space, decoded by the GAL20V8 (U49). From the service manual's "Host Memory"; the reset-vector
contents were confirmed against the ROM image.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `$00000`–`$3FFFF` | **DRAM, 256 KB** — the V40's working RAM (auto-refresh) | documented: service manual |
| A2 | `$40000`–`$7FFFF` | ROM / SRAM expansion (reserved) | documented: service manual |
| A3 | `$80000`–`$8FFFF` | **PCMCIA memory card** — a 64 KB window; the page (up to 1 MB) is selected by Control Register 3 | documented: service manual |
| A4 | `$90000`–`$90007` | **DSP56002 host port** (8 locations) | documented: service manual |
| A5 | `$A0000`–`$A1FFF` | **Z80 slave memory bus** (8 KB) | documented: service manual |
| A6 | `$B0000`–`$B7FFF` | **battery-backed NVRAM, 32 KB** — user registers, setups and the error log | documented: service manual |
| A7 | `$B8000`–`$BFFFF` | SRAM expansion (32 KB) | documented: service manual |
| A8 | `$C0000`–`$FFFFF` | **ROM, 256 KB** — the program EPROM (U39). The reset vector at ROM offset `0x3FFF0` is `EA 00 00 00 C0` = `JMP C000:0000`, so the V40 starts at the bottom of the ROM window | documented: service manual; code (the reset bytes) |

### Interrupts (V40 on-chip)

| ID | Line | Source | Tag |
|---|---|---|---|
| A9 | NMI | digital-audio-receiver error | documented: service manual |
| A10 | INTP0 | 1 ms LFO tick | documented: service manual |
| A11 | INTP1 | **MIDI** (the async serial port) | documented: service manual |
| A12 | INTP2 | display | documented: service manual |
| A13 | INTP3 | DSP56002 DMA done | documented: service manual |
| A14 | INTP4 | DSP (Z80 or 56002) | documented: service manual |
| A15 | INTP5 | patch calculation | documented: service manual |
| A16 | INTP7 | front-panel process | documented: service manual |

The V40's three on-chip timers serve the MIDI UART clock, a 2 ms display tick and a 1 ms tick; one DMA channel
serves the DSP56002 host port [documented: service manual].

## Sources

The PCM 80 service manual (Lexicon part number 070-10348) and the host ROM image. Details in [sources.md](https://wiki.jamtronix.com/pcm80/sources/index.md).
