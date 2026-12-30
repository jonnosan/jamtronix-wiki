# Akai S3000XL family: hardware

## I/O

For the S3000XL unless noted, from the reviews.

All rows: reported (the reviews linked in each row), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Inputs L, R | in | jack | mono balanced each | two quarter-inch inputs (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_S3000), [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl) for the CD3000XL) |
| IO2 | Main outputs L, R | out | jack | mono each, not stated whether balanced | the left output alone carries no mono sum (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |
| IO3 | Assignable outputs | out | jack | mono, not stated whether balanced | eight on the S3000XL and CD3000XL; on the S2000 only with the IB208P board (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| IO4 | Digital in, out | in, out | phono | S/PDIF | the XL models; an IB208P option on the S2000 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| IO5 | Headphones | out | stereo jack | stereo (two channels on one jack) | not stated in what was read; inferred from the earlier models |
| IO6 | Foot switches | in | jack | switch | not stated in what was read |
| IO7 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| IO8 | SCSI | in/out | 25-pin D | SCSI | on the XL models (reported: [Sound On Sound](https://www.soundonsound.com/techniques/solving-akai-sampler-scsi-cd-rom-compatibility-problems)). The S2000: SCSI standard by [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000), no SCSI connector by [Wikipedia](https://en.wikipedia.org/wiki/Akai_S3000); [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) wires to an unfitted connector position, P11, on its board (reported) |
| IO9 | Floppy | — | 3.5 inch | DD and HD | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| IO10 | CD-ROM | — | internal, quad speed | CD-ROM, audio CD | CD3000XL (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |
| IO11 | Mains | in | not stated | AC | not stated |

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

Digital from the converters inwards. From [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md) and the reviews.

```mermaid
flowchart LR
  inp([inputs]):::ext --> adc["ADC"]:::conv --> cpu["NEC V53 CPU, DMA"]:::dig
  panel([keys, data knob, LCD, floppy, SCSI, MIDI]):::ext -.-> cpu
  rom["OS: 512 KB ROM (XL), 32 KB boot ROM (S2000)"]:::dig -.-> cpu
  cpu -.-> v["L7A1045 voices"]:::dig
  simm["wave memory: 2 MB, two SIMM slots, flash cards"]:::dig --> v
  v --> dfl["L7A0906 filter (IB304F)"]:::dig
  v --> dfx["L7A1414 effects (EB16)"]:::dig
  v --> dac["DACs"]:::conv
  dfl --> dac
  dfx --> dac
  dac --> outs([main, 1-8]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The analogue input and output stages are left out of the diagram; nothing about them was read.

### Logical: inside the L7A1045, stock firmware

```mermaid
flowchart LR
  subgraph CHIP["L7A1045, 32 voices"]
    direction LR
    rd["sample read: RAM or flash"]:::dig --> ip["pitch: 8-point windowed sinc"]:::dig --> f["low-pass, 12 dB per octave, resonance"]:::dig --> a["amplifier, envelopes"]:::dig --> m["8 outputs, stereo pair, send"]:::dig
    m --> dl["delay line: 65,536 samples, 30 taps"]:::dig
    dl --> m
  end
  cpu([CPU: registers, DMA]):::ext -.-> rd
  m --> o([outputs]):::ext
  class CHIP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The stock OS uses the delay line for one recording preset and holds a reverb-like preset it never calls (reported: [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)).

### Logical: modified firmware

[yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS) drives the delay line as reverbs, echoes, chorus and flanger, and reverses live input through spare voices (reported, tried on an S2000 by them).
[LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL) prints reverb and delay into samples in software (reported).

```mermaid
flowchart LR
  in([input or notes]):::ext --> v["voices"]:::dig --> dl["delay line, taps set by Rosetta OS"]:::dig --> o([outputs]):::ext
  v --> rev["reversed chunks on spare voices"]:::dig --> o
  cc([MIDI CC, phone panel over SCSI]):::ext -.-> dl
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit, 44.1 or 22.05 kHz, bandwidth 10 or 20 kHz; 48 kHz is offered but the manual advises against it | converter | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000), [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |
| K2 | Voices | 32; 26 while recording to hard disk | digital, L7A1045 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| K3 | Filter | low-pass, 12 dB per octave, resonant. The IB304F adds a second filter (low, band, high pass, EQ) and a third envelope, for two voices' worth of polyphony | digital; L7A0906 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl), [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| K4 | LFOs | two | digital | reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S3000)) |
| K5 | Effects | none as standard; the EB16 adds four stereo busses, two multi-effects and two reverbs, 50 presets each. The voice chip's delay line is there regardless (K6) | digital; L7A1414 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| K6 | Delay line | one 65,536-sample line, about 1.49 s at 44.1 kHz, 30 taps each with a gain and a route (left, right or back into the line) | digital, L7A1045 | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS)) |
| K7 | Master level | the S2000 and S3000 family use steps 9–15 of the chip's level register for −18 to +18 dB | digital | reported ([MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| K8 | Flash playback | samples play straight from flash cards; OS 2.00 uses the chip's ROM address space for them | digital | reported ([MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V53 (V53A); 32 MHz crystal, 31.9488 MHz on the S2000 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P2 | Program memory | S3000XL, S3200XL, CD3000XL: the OS in a 512 KB ROM (27C040). S2000: a 32 KB boot ROM (27C256), the OS (256 KB) loaded from disk | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| P3 | CPU RAM | 512 KB at the bottom of memory and 512 KB more at `0x180000` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P4 | Sound engine | Akai L7A1045 (L6028) | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P5 | Wave memory | 2 MB, to 32 MB with 72-pin SIMMs in two slots; with 32 MB fitted the 2 MB on the board is not used. CD3000XL 8 MB as standard | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000), [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl)) |
| P6 | Flash | FMX008 8 MB cards; up to 8 MB on the S3000XL, 16 MB on the CD3000XL; two slots on the S2000 | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl), [Sound On Sound](https://www.soundonsound.com/reviews/akai-cd3000xl), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| P7 | Display | XL: 240 × 64 graphic LCD, LC7981 controller. S2000: 16 × 2 characters, HD44780 | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| P8 | Disk limits | 500 MB a SCSI drive, 128 volumes a partition, 510 items a volume | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |
| P9 | Programs | up to 99 keygroups of four zones; multis of 16 parts | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s2000)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V53 (V53A) | CPU, with DMA, timers, interrupt controller and serial (MIDI) unit inside; on the S2000 these sit at I/O `0xC000` up | — | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| H2 | Akai L7A1045 (L6028) | voices | I/O `0x80`–`0x8F` | reported ([MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| H3 | Akai L7A0906 (L6029) | second filter, on the IB304F | I/O `0xE0` (filter control) | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H4 | Akai L7A1414 (L6038) | effects, on the EB16 | I/O `0xA0` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H5 | Fujitsu MB89352 | SCSI controller | I/O `0x00` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H6 | NEC floppy controller | µPD72069 by MAME; the S2000's code drives it as a µPD72065 | I/O `0x20` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| H7 | 8255 type | key matrix and LEDs | I/O `0x40`–`0x47`, and again at `0x50`–`0x57` (XL); the 2.00 code reads the keys at `0x40` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)); code (the read) |
| H8 | LCD controller | LC7981 (XL), HD44780 (S2000) | I/O `0x60` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H9 | 8255 type | the ADC | I/O `0xC0` | reported ([MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp)) |
| H10 | AM27C256 (S2000), AM27C040 (XL) | boot ROM, OS ROM | — | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), from the service manual's parts list and schematic) |

## Memory map

From [MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp) and [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), not checked here; A8 and A9 from our read of the S3000XL's 2.00 ROM.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x07FFFF` | CPU RAM; the S2000's OS runs here, loaded at address 0 | reported |
| A2 | `0x080000`–`0x0FFFFF` | XL: the 512 KB OS ROM | reported |
| A3 | `0x0F8000`–`0x0FFFFF` | S2000: the 32 KB boot ROM | reported |
| A4 | `0x180000`–`0x1FFFFF` | CPU RAM, 512 KB | reported |
| A5 | I/O `0x00`–`0xE0` | SCSI, floppy, keys, LCD, voice chip, effects, ADC, filter, every 32 bytes ([Chips](#chips)) | reported |
| A6 | V53 page registers | writing the S2000's at I/O `0xFFxx` hung the unit at once; they read back nothing useful | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| A7 | tick | the OS's timer runs at about 1,957 Hz (0.511 ms) on an S2000 | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| A8 | `0x0C0000`–`0x0FFFFF` | XL: the OS 2.00 code, the upper half of the ROM; the lower half (`0x080000`–`0x0BFFFF`) is blank, `FF` | code |
| A9 | `0x7280`–`0x7C82` | the MIDI receive's variables in RAM: the ring indices, running status, the SysEx handler pointer (with DS = 0) | code |

## Sources

[MAME's s3000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s3000.cpp), [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp), the notebook of [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md), and the reviews in [sources.md](https://wiki.jamtronix.com/s3000xl/sources/index.md). No service manual was read here.
