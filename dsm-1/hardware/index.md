# Korg DSM-1: hardware

## I/O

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
  cpu["CPU (HD64180 or Z80, reported)"]:::dig -.-> osc & vcf & vca
  midi([MIDI, HSI, panel]):::ext -.-> cpu
  fdd([floppy]):::ext -.-> cpu
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

Where the converters sit and how many there are is inferred from the specifications; no schematic of the DSM-1 was found.

### Logical: inside the CPU, stock firmware

The program is not known; one box.

```mermaid
flowchart LR
  p["DSM-1 program (not read)"]:::dig
  m([MIDI, HSI, panel, disk]):::ext -.-> p
  p -.-> v["voices"]:::dig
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
| P1 | CPU | 8-bit HD64180 by one statement, Z80 by another, on the same page | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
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
| H1 | HD64180 or Z80 | CPU | — | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| H2 | NJM2069 × 8 | filters (two each) | — | reported ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html)) |
| H3 | Sony MP-F73W-00D | floppy drive | — | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)) |

## Memory map

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | word 0–261,885 in each of 4 banks | sample memory as SysEx addresses it | documented |

The CPU's own memory map is not known: no schematic or firmware was read.

## Sources

The owner's manual's specifications; [polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html) and a [Music Technology review](https://www.muzines.co.uk/articles/this-years-model/2225). No service manual was found ([polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html) asks for one). Details in [sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md).
