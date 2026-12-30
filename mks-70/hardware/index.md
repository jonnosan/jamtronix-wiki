# Roland MKS-70: hardware

No service notes were read. Chips and addresses are from [MAME's JX-8P family driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)
and its [sound board device](https://github.com/mamedev/mame/blob/master/src/mame/roland/jx8p_synth.cpp), a skeleton
by AJR that boots no sound (reported); connectors from the [owner's manual](https://cdn.roland.com/assets/media/pdf/MKS-70_OM.pdf)
(documented).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mix output | out | 1/4" jack | mono unbalanced, presumably; the manual names a mix output and a level switch | documented; the signal inferred |
| IO2 | Parallel outputs | out | 1/4" jacks | the two sound boards separately; the manual counts five output jacks in all | documented |
| IO3 | Output level switch | — | switch | matches the amplifier type | documented |
| IO4 | Headphones | out | jack, front | stereo | documented; stereo inferred |
| IO5 | MIDI In, Out, Thru | in; out | 5-pin DIN | MIDI | documented |
| IO6 | Programmer connector | in, out | DIN, front panel | PG-800 programmer | documented |
| IO7 | Cartridge | — | slot | M-64C | documented |
| IO8 | Protect switch | — | switch, front panel | memory protect | documented |
| IO9 | Mains | in | cable | AC, 32 W | documented |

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

Digital control on three CPUs, analogue voices with DCOs (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)).

```mermaid
flowchart LR
  midi([MIDI, PG-800]):::ext -.-> a["assigner: HD63B03RP, ROM A 32 KB, 8 KB RAM"]:::dig
  panel([panel, cartridge]):::ext -.-> a
  a -.-> d["µPD7538A, display"]:::dig
  a -.-> sa["sound board A: 8031, ROM, 8155, 4 x 8254"]:::dig
  a -.-> sb["sound board B: 8031, ROM, 8155, 4 x 8254"]:::dig
  sa -.-> va["6 voices: DCOs, VCF, VCA"]:::ana
  sb -.-> vb["6 voices: DCOs, VCF, VCA"]:::ana
  va --> o([Mix, parallel outputs]):::ext
  vb --> o
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sound board 8031, stock firmware

From Vecoven's account: a loop of about 10 ms, no interrupts but the serial port (reported:
[Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)).

```mermaid
flowchart LR
  rx["serial from the assigner"]:::dig -.-> loop["10 ms loop: envelopes, LFO, key follow"]:::dig
  loop -.-> pit["8254 counts: DCO pitch"]:::dig
  loop -.-> dac["DAC, CVs"]:::conv
  pit -.-> dco["DCOs"]:::ana
  dac -.-> vcf["VCF, VCA"]:::ana
  dco --> vcf
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[Vecoven's 4.x](https://www.vecoven.com/superjx/superjx.html) replaces each 8031 with a DS80C320, which runs the same
timing on timer 2 and idles half the time, and drives a PWM board (an FPGA in the newer kit) for real pulse-width
modulation (reported).

```mermaid
flowchart LR
  a["Vecoven assigner"]:::dig -.-> c["DS80C320: new envelopes, LFOs"]:::dig
  c -.-> pit["8254 counts"]:::dig
  c -.-> pwm["PWM board"]:::dig
  c -.-> dac["DAC, CVs"]:::conv
  pit -.-> dco["DCOs"]:::ana
  pwm -.-> dco
  dac -.-> vcf["VCF, VCA"]:::ana
  dco --> vcf
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | DCOs | two a voice, 24 in all; pitch from 8254 counters, prescaled by the 8155's port A | analogue, digital timers | documented (24 DCOs); reported (counters: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/jx8p_synth.cpp)) |
| K2 | VCF, VCA | one each a voice; the filter the same generation as the MKS-80 Rev 5 | analogue | documented (per voice); reported ([Wikipedia: MKS-80](https://en.wikipedia.org/wiki/Roland_MKS-80)) |
| K3 | Envelopes, LFO | two envelopes and one LFO a tone, made by the 8031 | digital (8031) | documented (parameters); reported (where: [Vecoven](https://www.vecoven.com/superjx/superjx/history.html)) |
| K4 | Chorus | a tone parameter | analogue | documented |
| K5 | Pulse wave | made by overdriving the ramp in Roland's design; true PWM only with Vecoven's kit | analogue | reported ([Vecoven release notes](https://www.vecoven.com/superjx/superjx/release.html)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | assigner HD63B03RP (HD6303R family), 8 MHz clock input; two MBL8031AH at 12 MHz on the sound boards | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| P2 | Program memory | ROM A 32 KB (assigner); 16 KB on each sound board | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| P3 | RAM | 8 KB battery RAM (assigner); 256 bytes in each 8155 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/jx8p_synth.cpp), [Vecoven](https://www.vecoven.com/superjx/superjx/history.html)) |
| P4 | Sound engine | twelve voices, two DCOs each, in two blocks of six (tone A and tone B) | documented |
| P5 | Display | 32-character fluorescent display | documented |
| P6 | Weight | 7.6 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD63B03RP | assigner CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| H2 | ROM A (IC6), 32 KB | assigner program | 8000–FFFF | reported |
| H3 | 8 KB SRAM | battery RAM | 6000–7FFF | reported |
| H4 | MB63H149 | key and switch scanner (on the MKS-70 for panel switches) | 1000–17FF | reported |
| H5 | switch inputs | panel | 4000–4007 | reported |
| H6 | LED latch | panel LEDs | 5000 | reported |
| H7 | cartridge | M-64C | 2000–3FFF | reported |
| H8 | µPD7538A | display controller, its own mask ROM | — | reported |
| H9 | MBL8031AH, each sound board | voice CPU, EA tied low | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/jx8p_synth.cpp)) |
| H10 | EPROM (IC1), 16 KB of data; an M5L27128 on the JX-10 | sound board program | program 0000–3FFF | reported |
| H11 | µPD8155HC-2 | 256 bytes RAM, ports; port A prescales the timers | data 0000–00FF, ports 0100 | reported |
| H12 | 4 × M5M82C54 | DCO timers | data 0200, 0300, 0400, 0500 | reported |
| H13 | converter | CV writes | data 0600 | reported |

## Memory map

Assigner, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) (reported); the
HD6303R's own registers and RAM sit at the bottom of its space.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | 0000–00FF | HD6303R internal registers and RAM | inferred (the part) |
| A2 | 1000–17FF | MB63H149 scanner; the 1.08 reset code puts its stack at 17FF and its MIDI send buffer at 1200–137F here (code; [Q5](https://wiki.jamtronix.com/mks-70/boot-and-firmware/index.md#Q5)) | reported |
| A3 | 2000–3FFF | cartridge | reported |
| A4 | 4000–4007 | switches | reported |
| A5 | 5000 | LEDs | reported |
| A6 | 6000–7FFF | battery RAM | reported |
| A7 | 8000–FFFF | ROM A | reported |
| A8 | 1200–127F (Vecoven 3.24) | display buffers and comparison copies | reported ([houtson/mks-70_control](https://github.com/houtson/mks-70_control)) |

Sound board 8031: program 0000–3FFF the ROM; external data 0000–00FF 8155 RAM, 0100 8155 ports, 0200–0500 the four
timers, 0600 the converter, each mirrored (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/jx8p_synth.cpp)).

## Sources

[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp) for chips and addresses; the owner's
manual for connectors. Full list in [sources.md](https://wiki.jamtronix.com/mks-70/sources/index.md).
