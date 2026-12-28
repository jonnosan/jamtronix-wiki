# Alesis MidiVerb 4: hardware

The connectors and specifications are from the [reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf).
The effects chip is described by [dtech.lv's article on the Alesis M4 and M4C](https://dtech.lv/techarticles_alesis_m4c.html)
(reported). A MidiVerb IV service manual exists ([ManualsHive copy](https://manualshive.com/manual/alesis/midiverb-iv/2894302));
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
  panel([buttons, knob, MIDI, footswitch]):::ext -.-> cpu["8051-type CPU, 12 MHz from the M4"]:::dig
  rom["program ROM"]:::dig -.-> cpu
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
| P1 | CPU | an 8051-type part, for the panel and MIDI; part and position not known; 12 MHz from the M4's clock output | inferred (from the M4's address latch enable and 12 MHz CPU clock, [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)); reported (the clock, [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) |
| P2 | Program memory | very probably an external ROM, as the CPU runs an external bus through the M4's address latch; size and socket not known | inferred |
| P3 | RAM | the CPU's SRAM, selected by the M4; size not stated; holds the 128 user programs | reported (the select line); inferred (contents) |
| P4 | Effects chip | Alesis M4, p/n 2-27-0031, finished in 1993; later boards may have the M4C, p/n 2-27-0044 (DRAM, 4-bit) | reported |
| P5 | DSP figures | 3 MIPS; memory 64K × 16 bits | documented (specifications) |
| P6 | Converters | 18-bit sigma-delta, 48 kHz | documented |
| P7 | Display | custom LCD; the M4 has its select line | documented; reported |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 8051-type CPU, part not known | CPU | — | inferred (from [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) |
| H2 | Program ROM | the CPU's program | program space, size not known | inferred |
| H3 | Alesis M4 | effects, CPU clock, address latch, chip selects for the CPU's RAM, the LCD and its own control store | decoded from A15 and A12 | reported |
| H4 | SRAM | delay memory on the M4's own bus | — | reported |
| H5 | ADC, DAC | 18-bit sigma-delta, serial to the M4 (LRCK, SDI, SDO, 3.072 MHz SCK) | — | documented (bits); reported (interface) |

## Memory map

Not known. The M4 decodes the CPU's data space from address lines A15 and A12 into the CPU's SRAM, the LCD and the
M4's writable control store (reported, [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)); the addresses
themselves are not given.

## Sources

The reference manual and [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html); full list in [sources.md](https://wiki.jamtronix.com/midiverb-4/sources/index.md).
