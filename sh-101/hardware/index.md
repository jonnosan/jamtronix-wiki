# Roland SH-101: hardware

From the SH-101 service notes (1 Nov 1982: block diagram, CPU program, parts list; documented) and the owner's manual's
connections and specifications (documented). The CPU's port and RAM use is from the comments of
[joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled) (reported). MAME has no SH-101 driver.

## I/O

All rows: documented (owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | 1/4" jack | mono unbalanced (inferred: one jack, no balanced mention) | rated 6 dBm at most |
| IO2 | PHONES | out | 1/4" jack | stereo | 8 Ω |
| IO3 | CV OUT, GATE OUT | out | jacks | 1 V/oct, 0.415–5 V; gate 0 V / 10 V | keyboard, arpeggiator and sequencer |
| IO4 | CV IN, GATE IN | in | jacks | 1 V/oct, 0–7 V; gate at +2.5 V or more | a plug cuts the internal CV and gate |
| IO5 | EXT CLK IN | in | jack | +2.5 V or more, one step a pulse | a plug cuts the internal clock |
| IO6 | HOLD | in | jack | DP-2 pedal switch | |
| IO7 | DC IN | in | jack | 9–12 V DC, from a PSA-120, 220 or 240 adaptor; polarity not stated | or six size-C (UM-2) cells |
| IO8 | Modulation grip | in | connection jacks | the MG-1 grip | |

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

One digital chip, the 80C49, makes every control voltage through one D/A; the voice is analogue (documented: service
notes' block diagram; reported, the D/A routing: [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)).

```mermaid
flowchart LR
  kb([keyboard, buttons, switches]):::ext -.-> cpu["TMP80C49P-6-7301, mask ROM"]:::dig
  clk([EXT CLK, HOLD, LFO]):::ext -.-> cpu
  cpu -.-> dac["6-bit D/A"]:::conv
  dac -.-> mux["4052: CV OUT, VCO, random"]:::ana
  mux -.-> cvo([CV OUT, GATE OUT]):::ext
  cvi([CV IN, GATE IN]):::ext -.-> vco
  mux -.-> vco["CEM3340 VCO, sub osc, noise"]:::ana
  vco --> vcf["IR3109 VCF"]:::ana
  vcf --> vca["BA662A VCA"]:::ana
  vca --> out([OUTPUT, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the TMP80C49, stock firmware

The service notes' flowchart: one loop, run every 1.5 to 3.5 ms (documented). The 80C49 makes no sound itself; it sets
pitch CV, gate and the random level.

```mermaid
flowchart LR
  rd["range and switch read"]:::dig -.-> kbd["keyboard read, note priority"]:::dig
  kbd -.-> clk["clock check: random value"]:::dig
  clk -.-> seq["arpeggio or sequencer step"]:::dig
  seq -.-> cv["CV to the D/A"]:::conv
  seq -.-> gate["gate, LEDs on port 2"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[Tubbutec's SH-1oh1](https://tubbutec.de/sh-1oh1/) replaces the CPU with its own board: MIDI in and out, an accent
envelope, a second ADSR and a filter LFO on top of the stock voice, 32 sequences of 120 steps (reported).

```mermaid
flowchart LR
  midi([MIDI in]):::ext -.-> mod["SH-1oh1 board in the CPU socket"]:::dig
  kb([keyboard, buttons]):::ext -.-> mod
  mod -.-> cv["CVs: pitch, accent, ADSR 2, LFO"]:::conv
  mod -.-> mo([MIDI out]):::ext
  cv -.-> voice["stock VCO, VCF, VCA"]:::ana
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | VCO | one oscillator, saw and pulse, with PWM by hand, LFO or envelope; range 16' to 2' | analogue (CEM3340) | documented |
| K2 | Sub oscillator | pulse one octave down, or two octaves down in two shapes | analogue (4013 flip-flops) | documented (shapes); inferred (the 4013 as divider) |
| K3 | Noise | a noise transistor (2SC945) | analogue | documented |
| K4 | VCF | 24 dB/oct low-pass with resonance to self-oscillation | analogue (IR3109) | documented (chip); reported (slope: [cozycactus/sh-101](https://github.com/cozycactus/sh-101)) |
| K5 | VCA | envelope or gate | analogue (BA662A) | documented |
| K6 | Envelope | one ADSR, triggered by gate, gate+trigger or the LFO | analogue | documented |
| K7 | LFO and S/H | triangle, square, random (sample and hold) or noise; its clock also drives arpeggio and sequencer | analogue; the random level made by the CPU through the D/A | documented |
| K8 | D/A | six data-bus bits; the 4052 picks CV OUT, VCO or random as destination | converter (resistor ladder, inferred) | reported ([joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |
| K9 | Effects, chorus | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Toshiba TMP80C49P-6-7301 (MCS-48), 6 MHz ceramic resonator (CSA 6 MHz) | documented (service notes) |
| P2 | Program memory | the CPU's internal mask ROM, 2 KB | inferred (the 8049 part); reported ([joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled): 2,048 bytes) |
| P3 | RAM | the CPU's internal 128 bytes, battery-backed; no RAM chip in the parts list | documented (parts list, battery back-up); inferred (128 bytes, from the part) |
| P4 | Sound engine | monophonic analogue voice | documented |
| P5 | Keyboard | 32 keys, F to C | documented |
| P6 | Power | batteries (six C cells, about 10 hours) or 9–12 V adaptor | documented |
| P7 | Size, weight | 570 × 311 × 80 mm, 4.1 kg without batteries | documented |

## Chips

All rows: documented (service notes, parts list), unless a row says otherwise.

| ID | Part | Role | Address |
|---|---|---|---|
| H1 | TMP80C49P-6-7301 (IC6) | CPU: key assigner, arpeggiator, sequencer | — |
| H2 | CEM3340 (IC13) | VCO | — |
| H3 | IR3109 (IC14) | VCF | — |
| H4 | BA662A (IC15) | VCA | — |
| H5 | TC4052BP (IC10) | dual 4-channel multiplexer: where the D/A goes | — |
| H6 | HD14556B (IC8) | dual 1-of-4 decoder: LED drive | — |
| H7 | HD14050B (IC7) | hex buffer | — |
| H8 | MB84013B (IC17) | dual D flip-flop | — |
| H9 | M5218L, TL062, IR9022 | op-amps | — |

## Memory map

The 80C49's own spaces; no external memory (documented: none in the parts list). Rows from
[joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)'s comments (reported).

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | program `000`–`7FF` | the mask program | reported |
| A2 | RAM `00`–`07` | working registers: range, octave, switch state | reported |
| A3 | RAM `08`–`17` | stack (one call deep) and key bank, arpeggio and random state | reported |
| A4 | RAM `1B`–`7F` | the 100 sequencer steps | reported |
| A5 | port P1 (in) | button, switch and key-bank returns, active low | reported |
| A6 | port P2 (out) | LED select, portamento off, clock reset, gate | reported; documented (gate, clock reset and LEDs on port 2) |
| A7 | data bus (out) | D/A bits and the scan commons; bits 6–7 the D/A destination | reported |
| A8 | T0, T1 | hold pedal; clock (LFO or EXT CLK) | reported; documented (T1) |

## Sources

The service notes and owner's manual; the disassembly's comments for the CPU's ports and RAM. Full list in
[sources.md](https://wiki.jamtronix.com/sh-101/sources/index.md).
