# Korg DSM-1: hardware

## I/O

All rows: documented (owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Individual outs 1–16 | out | 1/4-inch jack | mono; balancing not stated | one per voice or sound |
| IO2 | Mix out | out | 1/4-inch jack | mono; balancing not stated | the mix |
| IO3 | Headphones | out | jack (front) | stereo | |
| IO4 | Audio in | in | jack (front) | mono | three-way gain switch, record level knob, trigger level knob |
| IO5 | Foot switch | in | jack (front) | switch, either polarity | plays one chosen note |
| IO6 | MIDI In, Out, Thru | in, out, thru | 5-pin DIN | MIDI | MIDI LED on the front |
| IO7 | HSI terminal | in, out | not stated | high-speed link to a host computer | protocol not documented |
| IO8 | Floppy drive | in, out | built in | 3.5-inch, 2HD | |
| IO9 | Mains | in | not stated | AC | |

All from the owner's manual (documented), except where marked.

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

Sampling, storage and the oscillators are digital; filters and amplifiers are analogue, one of each per voice (documented: 16 VCF and 16 VCA modules).

```mermaid
flowchart LR
  in([audio in]):::ext --> g["gain, level"]:::ana --> adc["A/D, 12-bit"]:::conv --> mem["wave memory, 1 M words, 4 banks"]:::dig
  mem --> osc["16 digital oscillators"]:::dig --> dac["D/A, 12-bit"]:::conv --> vcf["16 VCFs (NJM2069)"]:::ana --> vca["16 VCAs"]:::ana
  vca --> ind([16 outs]):::ext
  vca --> mix["mixer"]:::ana --> mo([mix, phones]):::ext
  cpu["CPU, HD64180/Z180 family (code)"]:::dig -.-> osc & vcf & vca
  rom["3 EPROMs, 160 KB"]:::dig -.-> cpu
  midi([MIDI, HSI, panel]):::ext -.-> cpu
  fdd([floppy]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Where the converters sit and how many there are is inferred from the specifications; no schematic of the DSM-1 was found.

### Logical: inside the CPU, stock firmware

Version 13, from the code; which chip sits in banks `0x20` and `0x40` is not known.

```mermaid
flowchart LR
  midi([MIDI in]):::ext -.-> asci["ASCI serial"]:::dig -.-> par["resident MIDI parser, SysEx header checks (IC45)"]:::dig
  par -.-> tab["parameter tables"]:::dig -.-> ram["work RAM"]:::dig
  panel([panel keys]):::ext -.-> latch["panel latch 0x8800"]:::dig -.-> app
  res["resident code, RST far-call thunks (IC45, common area 0)"]:::dig -.-> app["main program: modes, UI, MIDI monitor, remote edit (IC44, bank 0x10)"]:::dig
  res -.-> test["TEST overlay (IC45 upper half)"]:::dig
  app -.-> ram
  app -.-> io([floppy, converters, display: I/O ports]):::ext
  par -.-> tx["reply builder"]:::dig -.-> out([MIDI out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 12-bit at 16, 24, 32 or 48 kHz into one of four banks | converter, digital | documented |
| K2 | Harmonic synthesis | a wave built from up to 128 harmonics, computed off line into a bank | digital | documented |
| K3 | Oscillator | one per voice, from wave memory | digital | documented |
| K4 | Filter | one low-pass per voice; NJM2069 parts; 4-pole only, no resonance on the DSM-1 | analogue | documented (count); reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| K5 | Amplifier | one VCA per voice | analogue | documented |
| K6 | Envelopes, LFO | two envelopes; LFO for pitch and filter | digital (inferred) | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| K7 | Effects | none: the DSS-1's delays were dropped | — | reported ([Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 8-bit HD64180 / Z180 family: the code uses that family's extended opcodes (356 in IC45, 62 in IC44, 17 in IC9) and its on-chip register ports; the HD64180 and Z180 can't be told apart from code, so the exact part and speed grade are not determined. [polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html) names the HD64180 and a Z80 on the same page. The DSS-1 keyboard it was developed from has a µPD8085 main CPU and an HD63B03X instead (see [D1](#D1)) | code; code (negative: the part); reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html); [MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp) for the DSS-1) |
| P2 | Voices | 16 | documented |
| P3 | Sample resolution | 12-bit | documented |
| P4 | Sample memory | 4 banks; 16 s each at 16 kHz, 11 s at 24 kHz, 8 s at 32 kHz, 5.5 s at 48 kHz; one megaword in all | documented; reported ([Music Technology, January 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |
| P5 | Multitimbral | 4 timbres a combination; 32 combinations, 32 programs, 32 multisounds | documented |
| P6 | Split points | 16 a multisound, 64 a combination | documented |
| P7 | Display | 2 × 20 characters, backlit, contrast knob | documented; reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| P8 | Size, weight | 433 × 134 × 430 mm, 3U; 11 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD64180 / Z180 family; part not determined. Hitachi's HD64180 is the likelier for a 1987 Japanese design, Zilog's Z180 second source being later: history, not proof | CPU, with on-chip MMU, two ASCI serial channels, PRT timers, DMA controller and CSI/O | on-chip registers at I/O `0x00`–`0x3F` | code; inferred/reported (the maker) |
| H4 | EPROM IC45, 64 KB | boot and resident code: reset, MMU set-up, far-call thunks, MIDI parser and SysEx; the upper 32 KB is the TEST overlay with the version banner. The two halves differ | physical bank `0x00` (low half) | code |
| H5 | EPROM IC44, 64 KB | main program: modes, menus, MIDI monitor, remote edit, SYSTEM mode, fixed-point maths (`MLT`). 32 KB of content, the two halves identical | physical bank `0x10` | code |
| H6 | EPROM IC9, 32 KB | further code and data: content only at `0x4000`–`0x78FF`, the rest erased (`0xFF`); its role is not pinned | not known | code (extent); inferred (role) |
| H7 | gate array or latches | control, and the panel switches: written at boot at `0x8400`–`0x8403` and `0x8800`–`0x8803`; the panel read at `0x8800` (boot) and `0x8802` (main program) | memory `0x8400`–`0x8403`, `0x8800`–`0x8803` | code (the accesses); inferred (gate array, panel) |
| H8 | off-chip devices: floppy controller, converters, sample-address latches, display | reached by direct I/O ports above `0x3F`: IC45 uses ports in `0x54`–`0xFC`, IC44 in `0x45`–`0xF1`, IC9 in `0x40`–`0xC1`; which port is which device needs the schematic | I/O above `0x3F` | code (ports); inferred (devices) |
| H2 | NJM2069 × 8 | filters (two each) | — | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| H3 | Sony MP-F73W-00D | floppy drive | — | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)) |

The DSS-1's chips, for comparison only: nothing below has been checked on a DSM-1. [MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp) names them from a DSS-1 board.

| ID | DSS-1 part | Role | DSS-1 board | Tag |
|---|---|---|---|---|
| D1 | NEC µPD8085AC-2, 10 MHz crystal | main CPU: panel, display, disk, voices | KLM-780 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| D2 | Hitachi HD63B03X, 8 MHz | second CPU: MIDI, keyboard, the filter, VCA and envelope controls, the A/D select | KLM-781 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| D3 | 6 × 8253 | counter/timers on the voice board | KLM-782 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| D4 | NEC µPD765A, µPD8155, µPD8255 | floppy controller, display and panel ports, mode select | KLM-780 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| D5 | 2 × 27256, banked, and a 2764 | main CPU program, versions 31, 34 and 36 known; the HD63B03X runs from its own 16 KB EPROM (IC15) | KLM-780, KLM-781 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| D6 | NEC µPD70208 (V40) and NCR 53C80 | the CPU and SCSI controller of a Memory/SCSI retrofit board for the DSS-1, credited to Korg and Sound Logic | retrofit | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | word 0–261,885 in each of 4 banks | sample memory as SysEx addresses it | documented |

### CPU logical map

From the MMU set-up at IC45 `0x10F6`–`0x1105`, which writes CBR = `0x00`, BBR = `0x00`, CBAR = `0x81` and ICR = `0x1F` (code).

| ID | Range | MMU area | Contents | Tag |
|---|---|---|---|---|
| M1 | `0x0000`–`0x0FFF` | common area 0, fixed | resident ROM: reset (`DI; JP 0x1000`) and the RST far-call thunks | code |
| M2 | `0x1000`–`0x7FFF` | bank area, physical = logical + BBR × `0x1000` | a switched 28 KB ROM window | code |
| M3 | `0x8000`–`0x9FFF` | common area 1 (CBR = `0x00`) | memory-mapped latches ([H7](#H7)) | code; inferred (what they are) |
| M4 | `0xA000`–`0xFFFF` | common area 1 | work RAM: cleared `0xA000`–`0xFFB3` at boot; stack at `0xFFE0`; SysEx buffer near `0xECB0`; state at `0xDCxx`, `0xECxx`, `0xF2xx` | code |
| M5 | I/O `0x00`–`0x3F` | on-chip | the CPU's own registers (ICR = `0x1F`) | code |

### Banks

| ID | BBR | Holds | Tag |
|---|---|---|---|
| N1 | `0x00` | IC45 low half, the resident code | code |
| N2 | `0x10` | IC44, the main program, entered at logical `0x1003` (a jump table); its main loop at IC44 `0x142B` | code |
| N3 | `0x20`, `0x40` | further ROM pages (IC45's upper half, IC9) and the sample WAVE RAM; which is which needs the schematic | code (the BBR values); inferred (the chips) |

The RST thunks set BBR before a far call: RST 18 → `0x20`, RST 20 → `0x00`, RST 28 → `0x10`, RST 30 → `0x40`. CBAR (port `0x3A`) is rewritten while running (IC45 `0x7D3D`, `0xFCD7`) to resize the bank window, for example for bulk sample or DMA moves (code).

### On-chip registers used

| ID | Block | Ports | Tag |
|---|---|---|---|
| R1 | ASCI serial, two channels | CNTLA0 `0x00`, CNTLB0 `0x02`, STAT0 `0x04`, TDR0 `0x06`, RDR0 `0x08`; both channels set up with CNTLB = `0x07`. One carries MIDI at 31,250 baud; the other is a second MIDI port or a host or debug link | code (set-up); inferred (which is MIDI) |
| R2 | PRT timers | TCR `0x10`; ITC `0x34`, used often | code |
| R3 | DMA controller | SAR0 `0x20`, DSTAT `0x30`, DMODE `0x31`, DCNTL `0x32` | code |
| R4 | CSI/O | CNTR `0x0A` | code |
| R5 | MMU | CBR `0x38`, BBR `0x39`, CBAR `0x3A` | code |
| R6 | control | OMCR `0x3E`, ICR `0x3F` | code |

### DSS-1, for comparison

The DSS-1's main CPU map, from
[MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp), for comparison only:

| ID | DSS-1 range | Contents | Tag |
|---|---|---|---|
| A2 | `0x0000`–`0x7FFF` | program ROM, two 32 KB banks switched by a write to `0xC800` | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| A3 | `0x8000`–`0x9FFF` | program ROM, not banked (the 2764) | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| A4 | `0xA000`–`0xBFFF`, `0xE000`–`0xFFFF` | RAM | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| A5 | `0xC000`–`0xC7FF` | µPD8155 (RAM and ports) and µPD8255 | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| A6 | `0xD000`–`0xD0FF` | six 8253 timers, the sample-DMA address latches and the voice gate arrays | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| A7 | `0xD400`, `0xD800` | latches to and from the second CPU | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |
| A8 | `0xDC00`–`0xDC01` | floppy controller | reported ([MAME korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The CPU's exact part and speed grade, HD64180 or Z180: read the chip |
| Q2 | Which chip (IC45's upper half, IC9, wave RAM) sits in banks `0x20` and `0x40` |
| Q3 | Which I/O port is which device: floppy controller, converters, display, sample-address latches |

## Sources

The Version 13 code ([sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md#firmware-builds-read)); the owner's manual's specifications; [polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html) and a [Music Technology review](https://www.muzines.co.uk/articles/this-years-model/2225). No service manual was found ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html) asks for one). Details in [sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md).
