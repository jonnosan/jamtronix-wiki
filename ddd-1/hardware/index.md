# Korg DDD-1: hardware

The connectors are from Korg's owner's manual and its specifications ([Korg download](https://www.korg.com/us/support/download/manual/1/345/3700/));
chips, the memory map and the sound path from the [Korg, DDD-1 service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf) (a scan on Polynominal).
Its circuit diagrams are poor scans; facts below come from its text, block diagram and memory map.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Output L (mono), R | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair; L alone is mono | voices placed in seven pan positions (reported: [Wikipedia](https://en.wikipedia.org/wiki/Korg_DDD-1)) |
| IO2 | Multi outputs 1–6 | out | 1/4" jacks | mono unbalanced | instruments assigned by OUTPUT ASSIGN (documented); the service manual names six and the metronome; Polynominal's overview lists seven ([Polynominal](https://www.polynominal.com/Korg-DDD-1)) |
| IO3 | Phones | out | jack | stereo | documented |
| IO4 | Metronome out | out | jack | the click | documented |
| IO5 | Tape in, out | in; out | mini jacks | cassette data and tape sync; a rear DIP switch sets high or low level | documented; the switch reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442)) |
| IO6 | Sampled out | out | jack | the DSB-1's sound | documented |
| IO7 | Trig out | out | jack | a trigger from CPU port 6; polarity set by a DIP switch (SW1 or SW3) | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| IO8 | Audio in | in | jack | mono, with an input level slider, for sampling | documented |
| IO9 | Footswitch jacks | in | 1/4" jacks | tap tempo; start/stop | documented |
| IO10 | MIDI In, Out | in; out | 5-pin DIN | MIDI | documented |
| IO11 | ROM card slots, four | in | card edge | voice ROM cards, eight sounds at most each | documented; the count of sounds reported ([Wikipedia](https://en.wikipedia.org/wiki/Korg_DDD-1)) |
| IO12 | RAM card slot | in, out | card edge | pattern memory cards with a protect switch | documented; the switch reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442)) |
| IO13 | Sampling board slot | — | inside | the DSB-1 | documented |
| IO14 | DIP switch | — | rear | includes memory protect | reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442)) |
| IO15 | Power | in | mains | 7 W; voltage by country | documented |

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

Digital up to the DAC, analogue after it. The chain is the service manual's circuit explanation and block diagram (documented);
the DSB-1 side is from its block diagram.

```mermaid
flowchart LR
  panel([pads, keys, sliders, LCD]):::ext -.-> cpu["CPU µPD78C10, 12 MHz"]:::dig
  io([MIDI, tape, cards]):::ext -.-> cpu
  cpu -.-> ga["gate array MB661107"]:::dig
  rom["two 1 Mbit voice ROMs and ROM cards"]:::dig --> ga
  ga --> dac["µPD624C multiplying DAC: sample × volume (ladder)"]:::conv
  dac --> demux["4051 multiplexers"]:::ana --> lpf["low-pass filters"]:::ana
  lpf --> outs([L, R, outs 1-6, metronome, phones]):::ext
  ain([Audio in]):::ext --> flt["input filter"]:::ana --> adc["A/D (DSB-1)"]:::conv --> dram["D-RAM samples"]:::dig --> ga
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the gate array, stock firmware

Unknown: a fixed-function chip whose inside no document read here describes.

```mermaid
flowchart LR
  cpu["CPU program"]:::dig -.-> ga["gate array: unknown inside; reads samples per voice"]:::dig
  ga --> dac["multiplying DAC"]:::conv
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
| K1 | Playback | 18 internal sounds and up to four ROM cards; 12 voices sounding at once; tune 0–127 (about an octave), decay 1–15, level 0–15 per instrument | digital | documented; 12 voices reported ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970)) (18 by [Wikipedia](https://en.wikipedia.org/wiki/Korg_DDD-1)) |
| K2 | Samples | played at 25.64 kHz; the sound data reach the DAC on eight lines (RD0–7); others call the samples 12-bit | digital | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)); 12-bit reported ([Wikipedia](https://en.wikipedia.org/wiki/Korg_DDD-1); [Polynominal](https://www.polynominal.com/repair/korg-ddd1/)) |
| K3 | Assign modes | poly, mono (a hit cuts the last) and exclusive (pairs such as open and closed hat) | digital | documented |
| K4 | Converter | one shared multiplying DAC (IC34, µPD624C): a resistor ladder turns the gate array's volume (REF0–9) into its reference, and it multiplies that by the sample | converter | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| K5 | Outputs | two 4051s (IC35, IC36) route the DAC's output to L, R and outs 1–6 and the metronome by the gate array's channel lines; low-pass filters remove the 25.64 kHz clock; a level-dependent filter (NJM13600) reduces noise | analogue | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| K6 | Sampling | DSB-1: 12 bits with analogue companding, 23.3–100 kHz, up to 1,872 ms; one or two samples, not played together | converter, digital | documented ([DSB-1 manual](https://www.korg.com/us/support/download/manual/1/345/3733/)); reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442)) |
| K7 | Filters, effects | none | — | reported ([Wikipedia](https://en.wikipedia.org/wiki/Korg_DDD-1)) |
| K8 | Dynamics | 14 velocity-sensitive pads; touch sensitivity 0–9; five dynamic curves | analogue, converter | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC µPD78C10, 12 MHz ceramic resonator; multiplexed bus, low address latched by a 74HC373 (Wikipedia and Polynominal call it Zilog) | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| P2 | Program memory | IC5, a 27C256, 32 KB | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| P3 | Sound chip | gate array MB661107 (IC22) on the CPU bus; it reads the voice ROMs and ROM cards | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| P4 | Memory | 100 patterns of 1–99 bars, 10 songs of up to 255 parts, 4,400 notes, 249 notes a bar; six instrument settings | documented |
| P5 | Backup battery | a lithium cell keeps the two 8 KB RAMs; a CR2032, soldered, by report | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)); the type reported ([Polynominal](https://www.polynominal.com/Korg-DDD-1)) |
| P6 | Display | 2 lines of 16 characters, backlit | documented |
| P7 | Size, weight | 411 × 263 × 65 mm, 3.2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | µPD78C10 (IC2) | CPU; MIDI on its own serial port, the LCD and cassette on its ports (code, [A9](#A9)–[A11](#A11)) | — | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H2 | MB661107 (IC22) | sound gate array | `E000`–`E7FF` | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H3 | 27C256 (IC5) | program EPROM | `0000`–`7FFF` | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H4 | MB8464A × 2 (IC6, IC7) | 8 KB static RAMs, battery backed | `8000`–`BFFF` | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H5 | two 1 Mbit mask ROMs (IC16, IC18) | voice ROM, on the gate array's sound bus | sound bus | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H6 | µPD624C (IC34) | multiplying DAC | — | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H7 | 74HC4051 × 2 (IC35, IC36), 4558 | output multiplexers; audio-in amplifier and rectifier (to CPU input AN3) | — | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H8 | 74HC138 (IC12) | decodes A11–A15 into the RAM, RAM card, gate array, sampling board and key-port selects | — | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |
| H9 | S-8054HN (IC37) | reset on power on and off, to the CPU, gate array, RAM and sampling board | — | documented ([service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)) |

## Memory map

From the [service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)'s memory map (documented); [MAME](https://github.com/mamedev/mame/tree/master/src/mame/korg) has no DDD-1 driver.

| ID | Range | What | Tag |
|---|---|---|---|
| M1 | `0000`–`7FFF` | program ROM, 32 KB | documented |
| M2 | `8000`–`9FFF` | RAM 1, 8 KB | documented |
| M3 | `A000`–`BFFF` | RAM 2, 8 KB | documented |
| M4 | `C000`–`DFFF` | RAM card window, 8 KB, bank-selected (the card holds 16 KB) | documented |
| M5 | `E000`–`E7FF` | gate array | documented |
| M6 | `E800`–`E803` | the sampling board's peripheral chip | documented |
| M7 | `E804`–`EFFF` | unused | documented |
| M8 | `F000` | key input port | documented; the labels above `F000` are not legible in the scan |

The card and sampling-board status lines go to CPU analogue inputs AN6 and AN7, low when fitted; the tap footswitch to INT2
(documented).

### From the code

What the DDD-1 program does with the map (code, from the image read, [sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md#R1)); it bears out the
service manual's map.

| ID | Address | What | Tag |
|---|---|---|---|
| A1 | `8000`–`80FF` | working variables: the program runs with the V register at `80`, so `(V+nn)` operands land here | code |
| A2 | `814D`–`81CC`, `81CD`–`824C` | the MIDI receive ring (128 bytes) and transmit ring; the transmit ring also holds outgoing SysEx | code |
| A3 | `86C0`–`86C1` | battery-RAM signature, `1234` when memory is valid ([B3](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#B3)) | code |
| A4 | `86C2` | display text buffer, 31 bytes, loaded with the start-up banner; the display writer reads from it | code |
| A5 | `C000` | initial stack pointer; the stack grows down into RAM 2 | code |
| A6 | `E000`–`E020` | the gate array registers the program uses: voice parameters written four at a time to `E00D`–`E010`, status read at `E010`–`E015`, control at `E018` and `E020` | code; what each register means inferred |
| A7 | `E800`–`E803` | the sampling board's chip: a command and strobe at `E803`, address or value at `E800`, data at `E801`; used only by the sampling and voice-assign code | code; the register meanings inferred |
| A8 | `F000` | the key port, read after a select on port A | code |
| A9 | ports A, B | the LCD, an HD44780, driven bit by bit: data on port A, E on port B bit 6 (`40`), RS on bit 5 (`20`); port A also selects the key lines | code |
| A10 | port C bit 5 | cassette out; cassette in is timed with the CPU's event counter, not a UART | code |
| A11 | on-chip serial port | MIDI, set up at `002B` (SMH `0E`, SML `4E`, MCC `3B`) for 8-bit asynchronous data; real-time bytes handled in its interrupt (`0783`) | code; 31,250 baud inferred |
| A12 | interrupt slots | `0008` timers, `0010` INT1/INT2, `0018` INTE0/INTE1, `0020` A/D done, `0028` serial ([J4](https://wiki.jamtronix.com/ddd-1/boot-and-firmware/index.md#J4)) | code; the tap footswitch on INT2 documented |

## Sources

Korg's owner's and DSB-1 manuals; the [Korg, DDD-1 service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf); [Polynominal](https://www.polynominal.com/repair/korg-ddd1/)'s repair notes; reviews. Full list in [sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md).
