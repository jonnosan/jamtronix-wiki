# Oberheim Xpander and Matrix-12: hardware

The connections are from the owner's manuals; the boards, chips, CPU link and calibration circuits from Oberheim's
Xpander service manual; the address maps from [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)
and [voice-board device](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp), written by
m1macrophage from the service manual and schematics. Nothing was checked on a unit. Xpander unless a row says otherwise.

## I/O

All rows: documented (owner's manuals), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Mixed outputs: LEFT, RIGHT, MONO | out | jack, rear | mono unbalanced each (not stated; inferred) | the six voices panned by the program into left and right |
| IO2 | Direct outputs 1–6 | out | jack, rear | mono unbalanced each (not stated; inferred) | one per voice; not on the Matrix-12, where an update kit added them (documented) |
| IO3 | CV inputs 1–6, gate inputs 1–6 | in | jack, rear | 0–5 V CV, read by an 8-bit A/D; gates of either polarity | not on the Matrix-12 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| IO4 | Trigger input | in | jack, rear | pulse, polarity set on the GATE page | triggers envelopes, LFOs and ramps |
| IO5 | Pedal inputs 1, 2 | in | jack, rear | continuous pedal or footswitch | Pedal 1 and 2 modulation sources |
| IO6 | Chain advance | in | jack, rear | rising-edge trigger | steps to the next program in a chain |
| IO7 | Cassette TO, FROM | out, in | jack, rear | audio data to and from a tape recorder | patch storage ([file-formats.md](https://wiki.jamtronix.com/xpander/file-formats/index.md#storage)) |
| IO8 | MIDI IN, OUT, THRU | in, out | 5-pin DIN, rear | MIDI | IN is optocoupled (6N133); THRU copies IN |
| IO9 | Memory protect | — | switch, rear | stops patch stores, cassette loads and MIDI patch data; also cuts the write line of two RAM chips | documented; reported (the write line: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| IO10 | Mains | in | power socket, voltage selector, power switch, rear | AC, 100–130 V or 200–260 V | internal switching supply, so no DC polarity applies |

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

Digital control, analogue voices. The main CPU writes into the voice CPU's RAM after halting it; the voice CPU drives
54 control voltages through one multiplexed DAC (documented: service manual; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)).

```mermaid
flowchart LR
  midi([MIDI, CV, gate, pedals, panel]):::ext -.-> main["main 6809; 4 x 2764; 3 x 6264 battery RAM"]:::dig
  main -.-> vfd["3 x 40-character VFD"]:::dig
  main -.->|halts, writes RAM| voice["voice 6809; 2 x 2764; 6264; 8253"]:::dig
  voice -.-> dac["14-bit DAC, 54 sample-and-holds"]:::conv
  dac -.-> vco["6 x CEM3374 dual VCO"]:::ana
  dac -.-> vcf["6 x CEM3372 VCF and VCA"]:::ana
  vco --> vcf
  noise["noise generator"]:::ana --> vcf
  vcf --> pan["panning, direct outs"]:::ana --> out([L, R, mono, voice outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the voice 6809, stock firmware

The voice program makes every modulation in software and sends the results as control voltages (documented: owner's
and service manuals).

```mermaid
flowchart LR
  ram["parameters written by the main CPU"]:::dig -.-> mods["5 envelopes, 5 LFOs, 4 ramps, 3 tracking generators, lag"]:::dig
  mods -.-> matrix["modulation matrix: 27 sources, up to 20 routings"]:::dig
  matrix -.-> cal["calibration tables: VCO, pulse width, VCF, resonance"]:::dig
  cal -.-> cv["9 CVs per voice to the DAC"]:::dig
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
| K1 | Oscillators | two VCOs per voice, saw, triangle and pulse, with sync; VCO 2 can modulate VCO 1 or the filter (FM) | analogue, CEM3374 | documented |
| K2 | Filter | four-pole low-pass chip whose stages are mixed into 15 modes (low-, high-, band-pass, notch, phase and combinations) | analogue, CEM3372 with a 4051 and resistors | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| K3 | Amplifiers | two VCAs in series per voice | analogue, CEM3372 and the voice circuit | documented |
| K4 | FM amount | per-voice multiplying DAC | AD7523 | documented (parts list); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| K5 | Envelopes, LFOs, ramps, tracking, lag | all in the voice program, sent as CVs | digital, voice 6809 | documented |
| K6 | Control voltages | one 14-bit DAC, with a finer mode for pitch, time-shared over 54 sample-and-holds (9 per voice) | converter | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| K7 | Auto-calibration | the voice CPU measures and stores corrections for VCO and VCF frequency, pulse width and resonance; the CEM3374's temperature sensor holds the VCOs stable | digital and analogue | documented (service manual) |
| K8 | Panning | programmable pan of each voice into left and right | analogue | documented |
| K9 | Effects | none listed in the manuals | — | inferred |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPUs | two Motorola MC6809: main (processor board) and voice (voice board), each fed from a 16 MHz crystal through divide-by-two (8 MHz in, 2 MHz bus, inferred) | documented (two processors, 16 MHz); reported (the part and division: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)); code (6809 code with 6809 vectors in each image) |
| P2 | Program memory | main: four 2764 (32 KB); voice: two 2764 (16 KB) and an empty third socket. Matrix-12 main: five 2764 | documented (Xpander parts list); reported (the spare socket, the Matrix-12: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| P3 | RAM | main: three 6264 (24 KB), battery-backed by a 2.9 V lithium cell; voice: one 6264 | documented (parts list); reported (layout: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| P4 | Voices | 6 (Xpander), 12 on two voice boards (Matrix-12) | documented |
| P5 | Patches | 100 single and 100 multi patches; one fixed basic patch, OBERHEIM | documented |
| P6 | Display | three 40-character vacuum fluorescent displays | documented |
| P7 | Controls | six step encoders with a button above and below each, page buttons, a numeric programmer keypad, voice (patch-edit) keys, modulation-source keys, master volume | documented |
| P8 | Keyboard (Matrix-12) | 61 notes, velocity, release velocity and pressure; two levers | documented (the Matrix-12 manual's specifications) |

## Chips

Component numbers are on the Xpander's boards (documented: service manual; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)).

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC6809, processor board U9 (U10 on the Matrix-12) | main CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| H2 | 4 × 2764, U8 to U5 (ROM 0 to 3) | main program, parts XP 1.0-0 to -3 in the service manual's list | `8000`–`FFFF` | documented (part numbers, the ROM test's chip names); reported (addresses: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| H3 | 3 × 6264, U2, U3 (RAM 0, 1) and U4 (RAM 2) | battery RAM; RAM 0 and 1 write-protected by the switch | `0000`–`5FFF` | documented (the RAM test's chip names); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| H4 | MC6850 ACIA, U26 | MIDI, clocked at 500 kHz | `6C06`–`6C07` | documented (parts list); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| H5 | 40103 counter, U12 | programmable fast-interrupt timer; its interrupt also clears the displays' strobe | `6400` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| H6 | ADC0804, pot board U20, with a 4051 | reads the six CVs and two pedals | `7D80` | documented (the A/D calibration); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| H7 | MC6809, voice board | voice CPU | — | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| H8 | 2 × 2764, U912, U914 (U909 spare) | voice program, parts CA 1.0-0 and -1 in the list | voice `A000`–`FFFF` | documented (part numbers, the voice memory test); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| H9 | 6264, U917 | voice RAM, shared with the main CPU by halting | voice `0000`–`1FFF`; main `8000`–`9FFF` while halted | documented (CPU link); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| H10 | 8253 timer | voice timing | voice `9800`–`9803` | documented (parts list); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| H11 | U904, U901–U903, U916, U906, Q901 | the CPU link: buffers and gates that hand the voice bus to the main CPU | — | documented (service manual) |
| H12 | 6 × CEM3374, 6 × CEM3372, 6 × AD7523 | voice circuits | — | documented |

## Memory map

### Main CPU (Xpander)

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0000`–`3FFF` | RAM 0 and 1, battery-backed, read-only when Memory Protect is on | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A2 | `4000`–`5FFF` | RAM 2, battery-backed, never protected | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A3 | `6000`–`63FF` | display data and clear | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A4 | `6400`, `6800` | interrupt timer preset; a latch for the voice board's halt request and reset, cassette mute and cassette out | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A5 | `6C06`–`6C07` | MIDI ACIA | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A6 | `7000` | status in: bit 0 voice halt acknowledged, bit 1 Memory Protect (low when on), bit 2 cassette data | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A7 | `7400`, `7C80` | LED latches | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A8 | `7C00`, `7C40` | encoder direction and encoder-moved flags | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A9 | `7CC0`, `7D00` | gate, trigger and chain inputs; their pull-ups | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A10 | `7D40`–`7D47` | switch matrix, eight columns | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A11 | `7D80`–`7D8F` | A/D and CV multiplexer | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A12 | `8000`–`9FFF` | ROM 0, or the voice board's RAM while the voice CPU is halted | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A13 | `A000`–`FFFF` | ROM 1 to 3; the reset vector at the top | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)); inferred (vector) |

### Voice CPU

| ID | Range | Contents | Tag |
|---|---|---|---|
| A14 | `0000`–`1FFF` (mirrored to `7FFF`) | RAM, shared with the main CPU | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| A15 | `8000`, `8400`, `8800` | voice latches: waveforms, filter modes, switches | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| A16 | `8C00`–`8FFF` | DAC and sample-and-hold select | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| A17 | `9000`, `9400`, `9800` | data out, data in, 8253 timer | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |
| A18 | `A000`–`FFFF` | ROM: the spare socket U909 at `A000`, U912 and U914 above | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander_vb.cpp)) |

### Main CPU (Matrix-12)

| ID | Range | Contents | Tag |
|---|---|---|---|
| A19 | `0000`–`3FFF` | RAM 0 and 1 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| A20 | `4000`–`5FFF` | keyboard, display, 8253 timer, halt latch, ACIA at `5606`, status, LEDs, lever timers, pot board | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)); code (the ACIA at `0x5606`/`0x5607` and the panel latch at `0x5400` as the code uses them) |
| A21 | `6000`–`7FFF` | ROM 0 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)); code (reset at `0x620B`) |
| A22 | `8000`–`FFFF` | banked: ROM 1 to 4, or the selected voice board's RAM, RAM 2 and 3, and ROM 4 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |

The Matrix-12's processor board takes either four 6264s or sixteen 6116s; with 6264s the protect switch no longer
blocks writes in hardware and only the program enforces it (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)).

## Sources

The owner's manuals and the Xpander service manual; [MAME's drivers](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)
for the address maps. Details in [sources.md](https://wiki.jamtronix.com/xpander/sources/index.md).
