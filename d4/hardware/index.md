# Alesis D4 and DM5: hardware

From the circuit description and parts lists of Alesis's
[D4/DM5 Drum Modules Service Manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html) V1.00 and the
[DM5 reference manual](https://www.alesis.com/rscdn/1580/documents/alesis_dm5_refmanual.pdf). D4 part numbers first,
the DM5's in braces `{}`, as the service manual writes them. Board revisions differ in detail (documented).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN OUTPUT L, R | out | 1/4" jacks | two mono outputs, a stereo pair; R alone gives a mono mix | documented; unbalanced (inferred: mono cords, no balancing stage described) |
| IO2 | AUX OUTPUT L, R | out | 1/4" jacks | two mono outputs, a second stereo pair | documented; unbalanced (inferred) |
| IO3 | PHONES (front) | out | 1/4" stereo jack | headphones, stereo. D4: the sum of the main and aux outputs through two ×10 inverting amplifiers, about 150 Ω out. DM5: the main outputs after the volume control, about ×10 gain, run from the raw ±12 V, lower output impedance than the D4 | documented |
| IO4 | Trigger inputs 1–12 | in | 1/4" jacks | piezo pads or acoustic-drum triggers, multiplexed into a software ADC | documented |
| IO5 | FOOTSWITCH | in | 1/4" jack | hi-hat pedal or drumset advance | documented |
| IO6 | MIDI IN | in | 5-pin DIN | MIDI, 6N138 opto-isolator | documented |
| IO7 | MIDI OUT/THRU | out | 5-pin DIN | MIDI out, or Thru or overflow by a setting; driven from the 8031's TXD through two inverters | documented |
| IO8 | POWER | in | socket for the AC adapter | 9 V AC, 750 mA (Alesis P3 type), rectified inside to ±12 V; AC, so no polarity | documented |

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

Digital from the CPU to the DAC; analogue from the DAC's sample-and-hold outputs and in the trigger inputs.

```mermaid
flowchart LR
  trig([12 trigger inputs]):::ext --> mux["4051 muxes, LM339 detectors"]:::ana --> adc["software ADC: resistor ladder + LM311"]:::conv -.-> cpu["80C31, 12 MHz; 27C512 EPROM; 8 KB SRAM"]:::dig
  midi([MIDI, panel, LCD]):::ext -.-> cpu
  cpu -.-> asic["DM3 sound ASIC, 12 MHz"]:::dig
  rom["6 mask ROMs (DM5: 2)"]:::dig --> asic
  asic --> dac["PCM54 16-bit DAC (DM5: AK4319 pair via D56IFT)"]:::conv --> sh["4052 switch, sample-and-hold, filters"]:::ana --> outs([main, aux, phones]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 80C31 and DM3, stock firmware

```mermaid
flowchart LR
  hit["trigger hit: gain, v-curve, crosstalk, decay, noise floor"]:::dig -.-> note["note 0–60 above the root"]:::dig
  mid([MIDI note]):::ext -.-> note
  note -.-> voice["voice: bank, sound, tune, assign group"]:::dig
  voice --> mix["volume, pan (7 steps), output pair"]:::dig --> out["main or aux pair"]:::conv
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
| K1 | Control | the 8031 does the triggers, keypad, LCD and MIDI; memory-mapped latches reach the hardware | digital, 80C31 | documented |
| K2 | Trigger ADC | inputs multiplexed to one comparator chain; the CPU finds each level bit by bit: its port outputs, buffered by U2 {U18}, are summed through a binary-weighted resistor network and compared with the trigger signal by an LM311; it stores the 8-bit result | analogue and digital | documented |
| K3 | Sound | the DM3 ASIC reads samples from the mask ROMs; extra latches and counters give two more address bits per voice to choose one of six ROMs (D4); the D56IFT ASIC does it in the DM5 | digital, DM3 ASIC | documented |
| K4 | Output | one DAC time-shared by an analogue switch into four sample-and-hold outputs, each with a buffer and anti-alias filter; the DM5 uses two AK4319 DACs fed serially by the D56IFT | converter, analogue | documented |
| K5 | Effects | a flange, its rate set by NRPN `1A` (0 fast to 127 slow); how it is made is not described | not stated | documented (NRPN list) |
| K6 | Quiet power-up | the reset line switches the output stage's supply, so the unit makes no noise at power-on | analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 80C31, 12 MHz (D4: ceramic resonator Z1, DIP at U3; DM5: crystal Z1, PQFP {U19}) | documented |
| P2 | Program memory | D4: 27C512 EPROM, 64 KB, at U5. DM5: the software EPROM at U15, its type not given in the parts list | documented |
| P3 | RAM | 8 K × 8 SRAM at U6 {U16, LH5168}, kept by a 3 V lithium battery; reset gates its chip enable during power changes | documented |
| P4 | Sound chip | DM3 ASIC at U37 {U8}, parts list name DM3ET0 (text: DM3AG), clock raised to 12 MHz | documented |
| P5 | Sample ROM | six Toshiba mask ROMs U31–U36, 18-bit address each {two, U9 and U7, 20-bit} | documented |
| P6 | Voices | 16 at once, shared by 61 notes (DM5) | documented |
| P7 | DAC | PCM54HP 16-bit at U38 {two AK4319 at U1, U3} | documented |
| P8 | Display | LCD module on a 14-way cable | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 80C31 (U3) {U19} | CPU, in a 40-pin socket on the D4 | — | documented |
| H2 | 27C512 EPROM (U5) {U15, "software EPROM D5"} | program, in a 28-pin socket on the D4 | program space | documented |
| H3 | 8K × 8 SRAM (U6) {U16} | variables and user data, battery-backed; socketed on the D4 | — | documented |
| H4 | 74HC573 (U4) {inside the D56IFT} | low address latch for the multiplexed bus | — | documented |
| H5 | 74HC138 (U12) {D56IFT} | I/O decoder: A12–A14 pick a latch on a write with A15 low | `0000`–`7FFF`, writes | documented |
| H6 | 74HC574 U9, U10, U14–U17; 74HC541 U11 {U22} | output latches (keypad rows, trigger select, extra ROM address bits); input buffer (keypad columns, encoder, footswitches) | memory-mapped | documented |
| H7 | DM3 ASIC (U37) {U8} | sample playback; in a 68-pin socket on the D4 | memory-mapped | documented |
| H8 | D56IFT ASIC {U12} | DM5 only: parallel-to-serial for the DACs, their clocks, the memory-map decoding, the top ROM address lines | — | documented |
| H9 | PCM54HP (U38) {AK4319 U1, U3} | DAC; socketed on the D4 | — | documented |
| H10 | 4052 (U39) | output switch to the four sample-and-holds | — | documented |
| H11 | 4051 U22, U23 {U11, U13}; LM339 U24–U29; 74HC541 U2 {U18}; LM311 U1 {U24} | trigger multiplexers and input buffers; the buffer driving the ADC's resistor network from the 8031's ports; the ADC comparator | — | documented |
| H12 | 6N138 (U8) {U23} | MIDI input opto-isolator | — | documented |

## Memory map

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | program space `0000`–`FFFF` | the 27C512 EPROM | inferred (64 KB part on an 8031) |
| A2 | data space, writes with A15 low (`0000`–`7FFF`) | eight latches chosen by A12–A14 (LCD, ASIC, keypad and trigger select, ROM address bits) | documented |
| A3 | data space, the rest | the 8 KB SRAM and input buffers; their decoding is not given in the text | inferred |
| A4 | data space `0x1000`, `0x2000`, `0x3000`, `0x4000`, `0x5000`, `0x6000` (1.04) | written by the D4's code, as A2's rule expects; `0x5000` is the most used; which latch does what is open ([Q5](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#Q5)) | code |
| A5 | data space `0x99xx`–`0x9Dxx` (1.04) | the code's variables, reached with P2 set to `0x99`, `0x9C` or `0x9D`: inside the SRAM | code; the SRAM's place inferred |

The rule in A2 is from the service manual's description of the decoder; A4 and A5 are from the D4's 1.04 code.

## Sources

Alesis's D4/DM5 service manual and DM5 reference manual. Full list in [sources.md](https://wiki.jamtronix.com/d4/sources/index.md).
