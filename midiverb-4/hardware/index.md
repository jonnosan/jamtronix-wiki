# Alesis MidiVerb 4: hardware

The connectors and specifications are from the [reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf).
The effects chip is described by [dtech.lv's article on the Alesis M4 and M4C](https://dtech.lv/techarticles_alesis_m4c.html)
(reported). The memory map, the CPU's use of its ports and the chips' addresses are read from the 1.04 program ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1), code). A MidiVerb IV service manual exists ([ManualsHive copy](https://manualshive.com/manual/alesis/midiverb-iv/2894302));
it could not be opened here, and nothing on these pages is taken from it.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Input Left/Ch 1, Right/Ch 2 | in | 1/4" jacks | two mono unbalanced jacks; Left is normalled to Right | −10 dBV nominal, +10 dBV max (documented) |
| IO2 | Output Left/Ch 1, Right/Ch 2 | out | 1/4" jacks | two mono unbalanced jacks making a stereo pair | +17.5 dBu max, 500 Ω (documented) |
| IO3 | MIDI In | in | 5-pin DIN | MIDI | documented |
| IO4 | MIDI Out/Thru | out | 5-pin DIN | MIDI out, or a thru when set on Utility page 3 | documented |
| IO5 | Footswitch | in | 1/4" jack | momentary footswitch: advance, bypass, or tap tempo | documented |
| IO6 | Power | in | adapter socket | from the supplied adapter; AC or DC and the voltage not stated | polarity not stated (documented) |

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

Analogue at the jacks, digital between the converters. The M4 makes the CPU's clock and latches its address bus, so the
two share one bus (reported).

```mermaid
flowchart LR
  ins([Input L, R]):::ext --> inamp["input stages, level"]:::ana --> adc["18-bit sigma-delta ADC"]:::conv
  adc --> m4["M4 effects chip, 24 MHz"]:::dig --> dac["18-bit sigma-delta DAC"]:::conv --> outamp["output stages"]:::ana --> outs([Output L, R]):::ext
  sram["delay SRAM, 8-bit"]:::dig --- m4
  panel([buttons, knob, MIDI, footswitch]):::ext -.-> cpu["8031/8032-class CPU, 12 MHz from the M4"]:::dig
  rom["64 KB program EPROM"]:::dig -.-> cpu
  ram["8 KB SRAM"]:::dig --- cpu
  cpu -.-> m4
  cpu -.-> lcd["custom LCD"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the M4, stock firmware

The manual's three kinds of configuration: one stereo effect, two effects in series, or two mono channels side by
side ("dual"), which Cascade can chain. Each effect is a microprogram the CPU writes into the M4 (inferred from the
writable control store dtech.lv describes).

```mermaid
flowchart LR
  in["input L, R"]:::dig --> a["effect A: reverb, delay, chorus, flange, pitch, Lezlie, pan"]:::dig --> b["effect B, in series configurations"]:::dig --> mix["wet/dry mix"]:::dig --> out["output L, R"]:::dig
  in --> mix
  lfo["two LFOs"]:::dig -.-> a
  mod["modulators X, Y from MIDI"]:::dig -.-> a
  mod -.-> b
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
| K1 | Input | auto level setting listens for five seconds and sets both channels | analogue level, digital control | documented |
| K2 | Converters | 18-bit sigma-delta, 128× oversampling in, 8× out, 48 kHz | converter | documented |
| K3 | Effects | 32 configurations: reverbs, delays (one following MIDI clock), chorus, flange, pitch shift, rotary speaker, auto pan, and their pairs | digital, M4 | documented; the chip reported |
| K4 | Processor | 64 instructions of 32 bits each per sample, eight clocks each; two hardware LFOs; level detection for the meters | digital, M4 | reported ([dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) |
| K5 | Delay memory | 17 address lines, 8-bit data | digital, SRAM on the M4 | reported |
| K6 | Filters, oscillators | none beyond the effects' own | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | an 8031/8032-class part (a ROMless 8051), for the panel and MIDI; MIDI on its on-chip UART; 12 MHz from the M4's clock output; the exact part and its position not known | code (the ROMless 8051 layout and SFR use; the class inferred from them); reported (the clock, [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) |
| P2 | Program memory | one 64 KB external EPROM, 27C512 class, the whole code space; socket not known | code (the size); inferred (the type) |
| P3 | RAM | 8 KB of SRAM at `0x2000`–`0x3FFF` in the CPU's data space, selected by the M4: the MIDI FIFOs, the program and edit RAM, a valid-RAM signature; holds the 128 user programs | code (the map); reported (the select line); inferred (the user programs) |
| P4 | Effects chip | Alesis M4, p/n 2-27-0031, finished in 1993; later boards may have the M4C, p/n 2-27-0044 (DRAM, 4-bit) | reported |
| P5 | DSP figures | 3 MIPS; memory 64K × 16 bits | documented (specifications) |
| P6 | Converters | 18-bit sigma-delta, 48 kHz | documented |
| P7 | Display | custom LCD on an HD44780-type controller at `0x8000`/`0x8001`; the M4 has its select line | documented (custom LCD); code (the addresses); inferred (HD44780); reported (the select) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8031/8032-class CPU, part not known | CPU; panel buttons on ports P1 (P1.3, P1.5–P1.7) and P3 (P3.2–P3.5), the encoder in quadrature on P1 | ports, not memory-mapped | code; the class inferred |
| H2 | Program EPROM, 64 KB | the CPU's program | code space `0x0000`–`0xFFFF` | code (the size); inferred (27C512 class) |
| H3 | Alesis M4 | effects, CPU clock, address latch, chip selects for the CPU's RAM, the LCD and its own control store | the CPU's data space `0x9000`–`0x900E` ([M8](#M8)) | reported (the chip and its roles); code (the window); inferred (that the window is the M4) |
| H4 | SRAM | delay memory on the M4's own bus | — | reported |
| H5 | ADC, DAC | 18-bit sigma-delta, serial to the M4 (LRCK, SDI, SDO, 3.072 MHz SCK) | — | documented (bits); reported (interface) |
| H6 | SRAM, 8 KB | the CPU's data RAM | `0x2000`–`0x3FFF` ([M6](#M6)) | code |
| H7 | LCD controller, HD44780 type | the display | `0x8000` instruction, `0x8001` data (busy readable) ([M7](#M7)) | code; inferred (HD44780) |

## Memory map

From the 1.04 code. The CPU's code space is the program EPROM; its external data space (`MOVX`) holds the SRAM, the
LCD and the effects chip. This agrees with the M4 decoding the data space from A15 and A12, which
[dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html) reports (inferred).

| ID | Space | Region | Contents | Tag |
|---|---|---|---|---|
| M1 | code | `0x0000` | reset `LJMP 0x0124`, then the interrupt vectors | code |
| M2 | code | `0x000B` | Timer 0 interrupt: the encoder's quadrature and MIDI clock timing | code |
| M3 | code | `0x0023` | UART interrupt: MIDI in and out | code |
| M4 | code | `0x3000`–`0xAB06` | effect and parameter tables: page layouts per algorithm, parameter names, algorithm names, the program-name table from `0xDD69` | code |
| M5 | code | `0xAB07`–`0xFFFF` | application code (display, MIDI receiver, panel, tests); the checksum at `0xFFFE`–`0xFFFF` | code |
| M6 | data | `0x2000`–`0x3FFF` | SRAM, 8 KB: the MIDI transmit FIFO in page `0x20`, the receive FIFO in page `0x21`, program and edit RAM in page `0x22`; a valid-RAM signature `FE CA` at `0x23FD` | code |
| M7 | data | `0x8000`, `0x8001` | the LCD: instruction and data registers, the busy flag readable at `0x8001` | code; inferred (HD44780) |
| M8 | data | `0x9000`–`0x900E` | the effects chip: control registers `0x9000`–`0x9004`; an indirect window, address `0x900A`/`0x900B`, data `0x900C`/`0x900D`, strobe `0x900E` (`0x0E` resets, `0x6C` then `0x2C` writes) | code |
| M9 | internal RAM | `0x20`–`0x24` | the debounced panel bits | code |
| M10 | internal RAM | `0x63`–`0x64` | the MIDI receiver's running-status pointer | code |

### Interrupts

| ID | Vector | Source | Use | Tag |
|---|---|---|---|---|
| N1 | `0x0000` | reset | `LJMP 0x0124` | code |
| N2 | `0x000B` | Timer 0 | encoder quadrature, MIDI clock timing (the BPM delay's tempo) | code |
| N3 | `0x0023` | UART | MIDI receive and transmit through the SRAM FIFOs | code |

## Sources

The reference manual and [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html); full list in [sources.md](https://wiki.jamtronix.com/midiverb-4/sources/index.md).
