# Roland Juno-106: hardware

From the Juno-106 service notes (first edition, 31 Jul 1984: block diagram, circuit descriptions, parts list) and
the owner's manual (documented), and [MAME's juno106 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp),
a skeleton by AJR that runs no sound (reported).

## I/O

All rows: documented (owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT MONO | out | 1/4" jack, rear | mono unbalanced | the output level switch (L, M, H) sets −30, −15 or 0 dBm (documented: service notes) |
| IO2 | OUTPUT stereo pair | out | 1/4" jacks, rear | the chorus's two sides | the manual lists the output jacks as mono and stereo; mono unbalanced each (inferred) |
| IO3 | PHONES | out | 1/4" jack | stereo | |
| IO4 | PEDAL HOLD | in | 1/4" jack | footswitch (DP-2) | also sent as hold over MIDI |
| IO5 | PATCH SHIFT | in | 1/4" jack | footswitch (DP-2) | each press steps to the next patch in the bank |
| IO6 | TAPE SAVE, TAPE LOAD | out; in | 1/4" jacks | audio-level tape data | to a cassette recorder |
| IO7 | MIDI IN, OUT, THRU | in; out | 5-pin DIN (one triple socket) | MIDI | triple socket from the parts list (documented: service notes) |
| IO8 | MEMORY PROTECT | — | slide switch, rear | memory protect | |
| IO9 | MIDI FUNCTION | — | slide switch, rear, three positions | I, II, III ([N2](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#N2)) | |
| IO10 | TUNE | — | knob, rear | ±50 cents | |
| IO11 | Mains | in | IEC inlet (detachable cord); fixed cable on later Japanese units | AC, 25 W | documented (service notes) |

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

Digital control on two CPUs; DCOs, filters, amplifiers and chorus are analogue (documented: service notes block diagram).

```mermaid
flowchart LR
  io([keys, panel, MIDI, tape]):::ext -.-> m["master CPU IC1: µPD7810/7811, EPROM IC2, 2 KB battery RAM"]:::dig
  m -.->|"31.25 kbaud serial"| s["slave CPU IC29: µPD7810/7811, EPROM IC37"]:::dig
  s -.-> t["2 × 8253 timers IC33, IC34"]:::dig
  s -.-> da["12-bit D/A, S/H demultiplexers"]:::conv
  t -.-> w["3 × MC5534A wave generators"]:::ana
  da -.-> w
  da -.-> v["6 × 80017A VCF and VCA"]:::ana
  w --> v
  v --> h["HPF, VCA level"]:::ana
  h --> c["chorus, BBD IC8–IC11"]:::ana
  c --> o([OUTPUT, PHONES]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the slave µPD7810/7811, stock firmware

From the service notes' list of the slave's jobs (documented); the program itself is unread.

```mermaid
flowchart LR
  rx["key and parameter data from the master"]:::dig -.-> env["envelopes"]:::dig
  rx -.-> lfo["LFO, portamento, bend"]:::dig
  lfo -.-> div["divide data to the 8253s"]:::dig
  env -.-> mix["CV sums: DCO, VCF, VCA, PWM, sub, noise"]:::dig
  lfo -.-> mix
  mix -.-> dac["12-bit D/A"]:::conv
  div -.-> dco["DCOs"]:::ana
  dac -.-> vcf["VCF, VCA"]:::ana
  dco --> vcf
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known as a read or published program. The commercial [Kiwi-106](https://kiwitechnics.com/kiwi-106.htm) upgrade
adds 512 flash patches, a second envelope and LFO, an arpeggiator and sequencer, and CC and SysEx control (reported);
how it is built is not described here.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | DCO | one counter of an 8253 a voice divides an 8 MHz master clock by the slave's divide data; the counter clocks the wave generator | digital timers, analogue | documented (service notes) |
| K2 | Waves | the MC5534A makes a square (sub oscillator, a divide by two), a sawtooth charged by the DCO CV so its level stays even across range and keyboard, and a pulse by comparing the sawtooth with the PWM CV; range is chosen by a 4052 switching the charge resistor | analogue | documented (service notes) |
| K3 | Noise | a noise source with a level CV | analogue | documented (service notes block diagram) |
| K4 | VCF, VCA | one 80017A a voice; the VCF CV sums cutoff, envelope, LFO, key follow and bend; the VCA CV the envelope or gate | analogue (80017A), CVs from the D/A | documented (service notes) |
| K5 | Envelope, LFO | one envelope and one LFO for all voices, computed by the slave CPU | digital (slave CPU) | documented (service notes) |
| K6 | HPF | a four-position switched high-pass after the voices | analogue | documented (service notes block diagram) |
| K7 | Chorus | two modes, I and II, from bucket-brigade lines with their own LFO; output in stereo | analogue | documented (owner's manual; service notes block diagram) |
| K8 | Effects other than chorus | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | two NEC µPD7810G or µPD7811G at 12 MHz (ceramic resonators): IC1 master on the CPU board, IC29 slave on the module board | documented (service notes) |
| P2 | Program memory | per CPU, a 2764 EPROM (8 KB) beside a µPD7810G, or the program inside a µPD7811G-101 (CPU board) or µPD7811G-102 (module board); 8 KB images | documented (service notes); reported (size: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)) |
| P3 | RAM | TC5517APL or MB8416-20L (2 KB static) with a BR2325 lithium cell, for the patches; the CPUs' own 256 bytes | documented (service notes); inferred (size, from the parts and MAME's 2000–27FF) |
| P4 | Sound engine | six voices, each a DCO with pulse, sawtooth and sub oscillator, noise, VCF and VCA | documented |
| P5 | Display | a two-digit LED display (LB-602VA2) | documented (service notes) |
| P6 | Keyboard | 61 keys, five octaves, C to C | documented |
| P7 | Size and weight | 992 × 320 × 120 mm, 10 kg | documented |

## Chips

All rows: documented (service notes), unless a row says otherwise.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | µPD7810G or µPD7811G-101 (IC1, CPU board) | master: keyboard, switches and LEDs, the 16 panel pots and bender by its A/D, patch memory, MIDI, tape, the serial link to the slave | — | |
| H2 | µPD7810G or µPD7811G-102 (IC29, module board) | slave: envelopes, LFO, portamento, tune, bend and modulation; divide data to the 8253s; D/A data and switch data to the voices | — | |
| H3 | 2764 EPROMs (A649 at IC2, B650 at IC37) | the programs, only with a µPD7810 or a µPD7811 of another model's program; a mode pin chooses internal or external ROM | 0000–1FFF | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)) |
| H4 | TC5517APL or MB8416-20L | battery RAM, the 128 patches | 2000–27FF (master) | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)) |
| H5 | 2 × M82C53 (IC33, IC34) | DCO timers, three counters each | written at 0000–2FFF (slave), chosen by A12 and A13 | documented; reported (address: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp)) |
| H6 | 6 × A1QH80017A (IC3, 5, 7, 9, 11, 13, module board) | one-chip VCF and VCA a voice; the 80017A replaced the 800170 and the two are compatible, but Roland advises not mixing them in a unit | — | |
| H7 | 3 × MC5534A (IC4, 8, 12) | wave generators, two voices each; early boards have the MC5534 or MC5534-1, two of which share one footprint | — | |
| H8 | RKM14L503F | 12-bit R-2R resistor ladder of the D/A | — | |
| H9 | 4051 (IC23, 24, 26), 4052 | the D/A's demultiplexers to the sample-and-holds; range switching | — | |
| H10 | TC40H373, TC40H138 | address latch and decode on both boards | — | |

The master CPU sends MIDI OUT and the slave's serial data from the same port at the same rate; port C bit 2 steers the
gate (high to the slave, low to MIDI OUT), and the data to the slave is not MIDI (documented: service notes).

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp) (reported), not checked against a
program; the µPD7810's own RAM and registers are on the chip.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | 0000–1FFF (master) | program, the CPU board's EPROM; a write here goes to the CPU latch | reported |
| A2 | 2000–27FF, mirrored to 3FFF (master) | battery RAM | reported |
| A3 | 0000–0FFF, mirrored to 3FFF (slave) | program as MAME maps it, though its image is 8 KB ([Q2](#Q2)) | reported |
| A4 | 0000–2FFF writes (slave) | the two 8253s; A12 low the first, A13 low the second; A8–A9 the register | reported |
| A5 | 3000 (slave) | the module latch | reported |
| A6 | FF00–FFFF | the µPD7810's internal RAM | inferred (the part) |

## Sources

The service notes for chips, ports and the voice path; the owner's manual for connectors;
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno106.cpp) for the address maps. Full list in
[sources.md](https://wiki.jamtronix.com/juno-106/sources/index.md).

## Open questions

| ID | Question |
|---|---|
| Q1 | What the µPD7811G-101 and -102 hold, given that the µPD7811 has 4 KB inside and the EPROM images are 8 KB |
| Q2 | Whether the slave's program is 4 KB or 8 KB: MAME maps 0000–0FFF of an 8 KB region |
| Q3 | The serial protocol between master and slave, including the test program command |
| Q4 | How the CPU latch at A1 and the module latch at A5 are wired |
