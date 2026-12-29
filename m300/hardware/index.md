# Lexicon 300 (M300): hardware

From Lexicon's [300 V3.0 owner's manual](https://archive.org/details/Lexicon_300_V3.0_owners_manual) and
[300L owner's manual](https://freeverb3-vst.sourceforge.io/doc/Lexicon/lex300L-om.pdf) (documented), and the file
names in the Internet Archive's [firmware collection](https://archive.org/details/vintage-synth-firmware-collection)
(reported), and the 3.00 code (code). The 300 service manual was not read, so no part number below the panel is confirmed.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Analog inputs L, R | in | XLR | active balanced, pin 2 high; 100 kΩ balanced, 50 kΩ unbalanced | full scale +2 to +20 dBu, or −14 to +4 dBu with the rear gain switch at +16 dB; documented |
| IO2 | Analog outputs L, R | out | XLR | active balanced, pin 2 high; 75 Ω | full scale −2 to +18 dBu; documented |
| IO3 | AES/EBU in, out | in; out | XLR | transformer-coupled, RS-422 levels | output format AES or S/PDIF, sent to all three outputs at once; documented |
| IO4 | S/PDIF in, out | in; out | RCA | EIAJ CP-340 | documented |
| IO5 | Optical in, out | in; out | Toslink | EIAJ CP-340 | documented |
| IO6 | Time code in | in | XLR | SMPTE (drop or non-drop), EBU or film; RS-422, 100 mV p-p minimum | documented |
| IO7 | MIDI In, Out, Thru | in; out; out | 5-pin DIN | MIDI | documented |
| IO8 | COMM port | in/out | DE-9 | reserved on the 300; on the 300L, the LARC remote over a 50 ft cable | documented |
| IO9 | Input gain | — | two-position switch | 0 or +16 dB | documented |
| IO10 | Mains | in | IEC | 100, 120, 220 or 240 V AC, set inside; 75 VA | documented |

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

The audio path follows the manual's block diagram (documented); the host and ROM boxes are from the collection's
file names (reported), their wiring inferred.

```mermaid
flowchart LR
  ain([analog in L, R]):::ext --> gain["gain switch, emphasis, level"]:::ana --> adc["64× delta-sigma ADC"]:::conv
  din([AES, S/PDIF, optical in]):::ext --> drx["digital receiver, sample-rate PLL"]:::dig
  adc --> dsp["two Lexicon DSP engines, Machine A and B"]:::dig
  drx --> dsp
  dsp --> dac["8× oversampled DAC"]:::conv --> aout([analog out L, R]):::ext
  dsp --> dtx["digital transmitter"]:::dig --> dout([digital outs]):::ext
  host["68008 host; ROMs U23, U22"]:::dig -.-> dsp
  fpc["8051 front-panel controller, own ROM"]:::dig -.-> host
  ctl([MIDI, time code, COMM port]):::ext -.-> host
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the DSP, stock firmware

```mermaid
flowchart LR
  inp([analog and digital inputs]):::ext --> bal["input levels and balance per machine"]:::dig
  bal --> a["Machine A"]:::dig
  bal --> b["Machine B"]:::dig
  a --> cfg["Single: A and B as one; Dual Mono: separate; Cascade: A into B"]:::dig
  b --> cfg
  lfo["LFO, Dynamic MIDI patches, soft knob"]:::dig -.-> a
  lfo -.-> b
  cfg --> mix["wet/dry mix, output routing"]:::dig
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
| K1 | Machines | two DSP engines; in Single setups both run one algorithm, in Dual Mono and Cascade each runs a split algorithm | DSP | documented |
| K2 | Single algorithms | Random Hall, Random Ambience, Rich Plate, Stereo Pitch Shift, Stereo Adjust | DSP | documented |
| K3 | Split algorithms | Dual Delays, Split Chamber, Mono Pitch Shift, Compressor, PONS (noise-shaped dither), Small Stereo Adjust | DSP | documented |
| K4 | Algorithm code | held in ROM chips | ROM | documented |
| K5 | Modulation | an LFO, four patches per effect and two per setup, from MIDI, the soft knob, the meters or the LFO | host, DSP | documented |
| K7 | DSP programs | the host downloads each algorithm's program and coefficients to the engines through a memory-mapped command register, from a loader in U22 (names such as `tsd_load`, `utb_load`, `coef_hook`) | host ROM | code |
| K6 | Time code | an event list of 50 entries changes setups and effects, and glides parameters, at given time codes | host | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | Host CPU | Motorola 68008: the 68000 instruction set on an 8-bit bus with a 1 MB address space | inferred, strong (from the code: 68000 code, byte-wide ROMs, 20-bit addresses) |
| P2 | DSP | two "proprietary high performance DSP engines", parts not named | documented |
| P3 | Program ROM | two 128 KB images, U22 and U23, per version | reported |
| P4 | Front-panel controller | an 8051-family chip with a separate 16 KB program, versions 1.00 and 2.01 | reported (the files); code (the CPU and the name) |
| P5 | Sample rates | 48 or 44.1 kHz internal; digital input locks to 42–50 kHz; 32 kHz has an LED but is not supported | documented |
| P6 | Converters | A/D 64× delta-sigma, D/A 8× oversampling; dynamic range 90 dB minimum; THD 0.01 % maximum | documented |
| P7 | Panel | two lines of 20 characters, eight soft buttons, soft knob, keypad, mode keys, LED meters | documented |
| P8 | Size, weight | 2U, 346 mm deep; 8.6 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 68008 (part not confirmed) | the program, MIDI, time code, the DSP loader | — | inferred, strong |
| H2 | two Lexicon DSP engines, not named | Machine A and B, loaded by the host | command registers near `0x3D3A` | documented (that they exist); code (the loading, the address) |
| H3 | ROMs at U23, U22 | the main program, 128 KB each, byte-wide | `0x00000`, `0x20000` | reported (the files); code (the layout) |
| H4 | GAL, custom | needed for the 3.5 upgrade; very likely the address decoder | — | reported; inferred (the role) |
| H5 | 8051-family controller | the front panel, with its own 16 KB ROM | — | code |

## Memory map

From the 3.00 code; the decoding itself is in the GAL and not known.

| ID | Range | What | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x1FFFF` | U23: the reset vector and stub, the low half of the program; at reset only, by the usual 68000 pattern, before RAM takes the low addresses | code; inferred (the swap) |
| A2 | `0x20000`–`0x3FFFF` | U22: the main entry `0x20008`, the DSP loader, the version text at `0x3F055` | code |
| A3 | below `0x8000` | RAM after boot: MIDI receive state `0x3138`–`0x3144`, DSP command registers near `0x3D3A`, the stack from `0x8000` down | code; inferred (that it is RAM) |
| A4 | from `0x50000` | RAM data tables, such as the MIDI message lengths at `0x52010` | code |

## Sources

Lexicon's owner's manuals; the collection's file names and note. Full list in [sources.md](https://wiki.jamtronix.com/m300/sources/index.md).
