# Roland Alpha Juno-1 and Alpha Juno-2: hardware

The JU-1 facts are from the [JU-1/HS-10 service notes](https://archive.org/details/Roland_JU-1_HS-10_Service_Notes_1985)
(December 1985: specifications, parts list, schematics, circuit description; documented). The JU-2's service notes were not
found; its differences come from [MAME's alphajuno driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)
(a skeleton by AJR with no sound; reported) and the [HS-80 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-80_OM.pdf).

## I/O

All rows: documented ([HS-10 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-10_OM.pdf), panel description), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Output jacks | out | two 1/4" jacks | stereo pair; one jack alone is mono | the chorus makes the stereo pair (inferred); level −3 dBm (service notes) |
| IO2 | Headphones | out | jack | stereo, 8–150 Ω (service notes) | |
| IO3 | Hold pedal | in | 1/4" jack | footswitch | |
| IO4 | Pedal switch | in | 1/4" jack | footswitch: program shift, portamento or chord memory | |
| IO5 | Foot control | in | 1/4" jack | expression pedal: volume, aftertouch or dynamics | |
| IO6 | Save, Load | out; in | jacks | tape interface | |
| IO7 | Memory protect | — | switch, rear | | |
| IO8 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | |
| IO9 | Power | in | mains cable, rear power switch | AC; 12 W (JU-1) | 12 W from the service notes |
| IO10 | Memory cartridge (JU-2) | — | slot, rear | M-64C | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#acc)); seen on the rear in [Reverb listing 99665811](https://reverb.com/item/99665811) (reported) |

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

One CPU and a custom DCO chip make the six voices' oscillators digitally; filters, amplifiers and chorus are analogue
(documented: service notes).

```mermaid
flowchart LR
  midi([MIDI, panel, pedals]):::ext -.-> cpu["P8032AH, 27128 EPROM, 2 KB battery RAM"]:::dig
  cpu -.-> ga["MB62H195 gate array: switches, LCD, ADC"]:::dig
  cpu -.-> dco["MB87123 DCO chip"]:::dig
  cpu -.-> dac["DAC, NJU7302 sample-and-holds"]:::conv
  dco --> vcf["6 x IR3R05 VCF and VCA"]:::ana
  dac -.-> vcf
  vcf --> ch["MN3009 BBD chorus"]:::ana
  ch --> o([outputs, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the P8032AH, stock firmware

The program has not been read; from the documented parameters it runs the envelope, LFO and modulation for each voice
and writes them out as control voltages and DCO settings (inferred).

```mermaid
flowchart LR
  in["keys, MIDI, panel"]:::dig -.-> prog["8032 program: not read"]:::dig
  prog -.-> env["one envelope and LFO a tone, made in software (inferred)"]:::dig
  env -.-> cv["CVs through the DAC"]:::conv
  env -.-> d["MB87123 pitch, waveform"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[Jeroen Oldenhof's OLED build](http://wp.visuanetics.nl/oled-display-for-alpha-juno-2/) of JU-2 2.5 changes only how the
program writes the display (reported); the sound path is the stock one.

```mermaid
flowchart LR
  prog["JU-2 2.5, display writes changed"]:::dig -.-> oled["OLED, 1 line of 16"]:::dig
  prog -.-> v["stock voice path"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | DCO | one a voice: pulse, sawtooth and sub waveforms, noise, four ranges | digital (MB87123) | documented (parameters, the part's role) |
| K2 | HPF | four fixed settings | analogue | documented (parameter); inferred (analogue) |
| K3 | VCF, VCA | one IR3R05 a voice, 24 dB/oct low-pass | analogue | documented (the part's role); reported, slope ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#spec)) |
| K4 | Envelope, LFO | one four-stage envelope and one LFO a tone | digital (CPU, inferred), through the DAC and sample-and-holds | documented (parameters) |
| K5 | Chorus | MN3009 bucket-brigade line with an MN3101 clock | analogue | documented (parts list) |
| K6 | Velocity, aftertouch | JU-2 only, through an MB63H149 key scanner | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | P8032AH (IC8), 12 MHz | documented (part); reported, clock ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| P2 | Program memory | one 27128, 16 KB (JU-1 IC10, an M5L27128K-2; JU-2 IC24) | documented (JU-1); reported (JU-2: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp), [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms)) |
| P3 | RAM | TC5517APL, 2 KB, battery-backed (IC13); the battery reads 2.8–3.5 V at the RAM | documented |
| P4 | Sound engine | six voices, one DCO each | documented |
| P5 | Display | 16-character LCD (LM16155A) with an EL backlight | documented |
| P6 | Keyboard | JU-1 49 keys; JU-2 61 keys with velocity and aftertouch | documented (JU-1, service notes; JU-2, [HS-80 owner's manual](https://cdn.roland.com/assets/media/pdf/HS-80_OM.pdf)) |
| P7 | Size, weight (JU-1) | 802 × 240 × 79 mm, 5.4 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | P8032AH | CPU (IC8) | — | documented |
| H2 | M5L27128K-2 | program EPROM (IC10 on the JU-1; a separate part number for the HS-10) | code 0000–3FFF | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| H3 | TC5517APL | 2 KB RAM (IC13) | data 2000–27FF, mirrored | documented; address reported |
| H4 | MB62H195PF-G | gate array: panel switches, the LCD and the ADC's serial link | — | documented (role); reported (links: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| H5 | MB87123P-G | DCO | — | documented |
| H6 | IR3R05 | VCF and VCA | — | documented |
| H7 | NJU7302 | sample-and-hold | — | documented |
| H8 | µPD7001C | A/D converter: the panel slider, lever and pedal (inferred) | serial | documented (part) |
| H9 | M5241L | VCA | — | documented |
| H10 | MN3009, MN3101 | chorus delay and its clock | — | documented |
| H11 | LCD module LM16155A | HD44780-type controller, 2 × 8 addressing | data 8000–8008 (writes) | documented (module); reported (controller, address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |
| H12 | MB63H149 (JU-2) | key scanner, interrupt INT0 | data 5000–57FF, mirrored | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)) |

## Memory map

From [MAME's alphajuno driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp) (reported); the
8032 has separate code and data spaces.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | code 0000–3FFF | the EPROM | reported |
| A2 | internal 00–FF | the 8032's own 256 bytes of RAM and its registers | inferred (the part) |
| A3 | data 2000–27FF | battery RAM, mirrored through the space | reported |
| A4 | data 5000–57FF | JU-2 key scanner | reported |
| A5 | data 8000–8008 | LCD, control at 8000, data above | reported |

## Sources

The JU-1/HS-10 service notes for parts and circuits; MAME for addresses. Full list in [sources.md](https://wiki.jamtronix.com/alpha-juno/sources/index.md).
