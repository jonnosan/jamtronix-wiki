# Roland MKS-80: hardware

From Roland's MKS-80/MPG-80 service notes, second edition (April 1985) with the Rev 5 part and later bulletins, as
scanned on the [Internet Archive](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd), and the
[owner's manual](https://cdn.roland.com/assets/media/pdf/MKS-80_OM.pdf) (documented, unless a row says otherwise). The
scans were read through their OCR text; some IC numbers are hard to read and are marked so.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Output | out | 1/4" jack with a 0/−15/−30 dB switch; XLR | mono unbalanced (jack); XLR balanced, 600 ohms (inferred from the XLR) | documented |
| IO2 | Headphones | out | jack, front | stereo, 8 ohms | documented |
| IO3 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | Out repeats In and adds the unit's messages (documented) |
| IO4 | Programmer connector | in, power out | 6-pin DIN | MPG-80 data as SysEx; about 8 V DC to the MPG-80 | documented |
| IO5 | Memory cartridge | — | slot | M-64C, 8 KB; a sense line tells the CPU one is in | documented |
| IO6 | Switches | — | front and rear | Memory Area (INT, A, B), Protect, Save/Load Mode (MIDI, cartridge), MIDI Function (I, II, III), Input Selector (MIDI, programmer) | documented |
| IO7 | Mains | in | cable | 100–117 or 220–240 V AC, 35 W | documented |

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

Digital control on three CPUs, analogue voices with VCOs.

```mermaid
flowchart LR
  midi([MIDI In, programmer]):::ext -.-> m["CPU board: master P8051-319, PROM A, battery RAM"]:::dig
  panel([panel, LCD, cartridge]):::ext -.-> m
  m -.-> u["upper module board: slave P8051-319, PROM B, DAC"]:::dig
  m -.-> l["lower module board: slave P8051-319, PROM B, DAC"]:::dig
  u -.-> uv["4 voices: VCOs, VCF, VCA"]:::ana
  l -.-> lv["4 voices: VCOs, VCF, VCA"]:::ana
  uv --> o["output board"]:::ana
  lv --> o
  o --> out([Output, Headphones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the module board CPU, stock firmware

The slave CPU turns its section's tone into control voltages; no program was read, so the blocks are the service
notes' description.

```mermaid
flowchart LR
  rx["data from the master"]:::dig -.-> slave["slave P8051-319: envelopes, LFO, CVs"]:::dig
  slave -.-> dac["DAC, sample-and-holds"]:::conv
  dac -.-> vco["VCOs"]:::ana
  dac -.-> vcf["VCF, VCA"]:::ana
  vco --> vcf
  vco -.-> cmp["comparator, auto-tune"]:::ana
  cmp -.-> slave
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
| K1 | VCOs | two a voice, 16 in all; Rev 4 CEM3340 (levels evened in the next stage), Rev 5 Roland IR3R03; cross-mod and sync | analogue | documented |
| K2 | Filter | 24 dB resonant low-pass, IR3109 on Rev 4, IR3R05 on Rev 5; a non-resonant high-pass added over the Jupiter-6's module | analogue | documented |
| K3 | VCA | Rev 4 a separate VCA chip (CEM3360 by others' account), Rev 5 inside the IR3R05; a low-boost circuit in the second VCA | analogue | documented; CEM3360 reported ([subidiom](https://subidiom.com/mks80)) |
| K4 | Envelopes, LFOs | two ADSRs, two LFOs, made by the slave CPU as CVs | digital (8051) | documented (parameters); inferred (where computed) |
| K5 | Auto-tune | the slave picks one VCO through a multiplexer, reads it through a comparator, corrects its CV through the DAC | digital, converter | documented |
| K6 | Effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | P8051-319 master on the CPU board; one P8051-319 slave on each module board | documented |
| P2 | Program memory | PROM A, 8 KB 2764, CPU board; PROM B, 8 KB 2764, each module board (IC4) | documented |
| P3 | RAM | TC5517 2 KB static RAMs, battery backed | documented |
| P4 | Sound engine | eight voices, 16 VCOs, two sections of four (upper and lower) | documented |
| P5 | Display | LCD with an electroluminescent backlight, 73 V rms at about 500 Hz from an inverter on the CPU board; contrast knob | documented |
| P6 | Size, weight | 430 × 400 × 88 mm (2U), 8 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | P8051-319 | master CPU, CPU board | — | documented |
| H2 | 2764 / 27C64 (PROM A; the "-681" part) | master program | — | documented |
| H3 | TC5517APL, TC5517AP | battery RAM | — | documented |
| H4 | P8051-319 (IC5) | slave CPU, each module board | — | documented |
| H5 | 2764 / 27C64 (PROM B, IC4; "-680", Rev 5 "-684") | slave program | — | documented |
| H6 | DAC (IC10) and sample-and-holds | CVs, each module board | — | documented |
| H7 | CEM3340 or IR3R03 | VCOs | — | documented |
| H8 | IR3109 or IR3R05 | VCF (and VCA on Rev 5) | — | documented |
| H9 | bus buffer (IC9), 74-series latches | cartridge bus, LED latch | — | documented |

## Memory map

From PROM A 5's code: each CPU runs its 2764 as program space `0x0000`–`0x1FFF`, with no banking. The master's external
data space, reached with port P2 as the high byte:

| ID | Address | Use | Tag |
|---|---|---|---|
| M1 | `0x003F` | MIDI channel switch, read at start-up into RAM `0x59` | code |
| M2 | `0xA0xx` | mode switches, read at start-up into RAM `0x29` (SW-1 JIG among them, by inference) | code; the JIG bit inferred |
| M3 | `0x40xx`, `0x42xx` | display and latches, written with a strobe on P2.0 | code |
| M4 | `0x80xx` | output latch, FF at reset, then the panel lights each timer tick | code |
| M5 | `0x44xx`, `0x45xx` | working buffers | code |

The RAM and the cartridge (through the IC9 buffer) are in the same space; their addresses are not mapped yet.

## Sources

The service notes and owner's manual. Full list in [sources.md](https://wiki.jamtronix.com/mks-80/sources/index.md).
