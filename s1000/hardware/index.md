# Akai S1000 family: hardware

## I/O

From the S1100 service manual's specification; the S1000 has the same set except where noted.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | REC INPUT L, R | in | XLR (front) | mono each, not stated whether balanced | three gain ranges; documented (S1100) |
| IO2 | MIC L, R | in | jack (front) | mono, not stated whether balanced | documented (S1100) |
| IO3 | Headphones | out | stereo jack | stereo (two channels on one jack) | documented (S1100) |
| IO4 | Stereo out L/mono, R | out | jack | mono each, not stated whether balanced | about −5 dBm into 600 Ω; documented (S1100) |
| IO5 | Outputs 1–8 | out | jack | mono, not stated whether balanced | assignable; documented (S1100) |
| IO6 | Effect send | out | jack | mono, not stated whether balanced | documented (S1100); the S1000 has a send too (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)) |
| IO7 | Effect return L, R | in | jack | mono each, not stated | S1100; [Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000) says the S1000 has a return as well (reported) |
| IO8 | Foot switch | in | jack | switch | the program can tell whether a plug is in (reported: [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| IO9 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | documented (S1100) |
| IO10 | SCSI | in/out | 50-pin | SCSI | built into the S1100; an IB103 card on the S1000 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)); a 50-pin Centronics socket (reported: [Sound On Sound](https://www.soundonsound.com/techniques/solving-akai-sampler-scsi-cd-rom-compatibility-problems)) |
| IO11 | Digital audio (option IB104) | in/out | not stated | AES/EBU, RS-422 level | documented (S1100) |
| IO12 | Floppy drive | — | 3.5 inch | DD (about 800 KB) and HD (1.6 MB) | documented (S1100); sizes reported ([lakai](https://lakai.sourceforge.net/docs/readfloppy.html)) |
| IO13 | Mains | in | IEC | 100, 120, 220 or 240 V AC by region | documented (S1100) |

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

Digital from the converters inwards; the input stage, the output filters and amplifiers are analogue. From the S1100 service manual and [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp).

```mermaid
flowchart LR
  inp([inputs]):::ext --> pre["input stage, gain"]:::ana --> adc["16-bit ADC, L and R"]:::conv
  adc --> cpu["NEC V50 CPU"]:::dig
  panel([keys, two dials, LCD, floppy, SCSI, MIDI]):::ext -.-> cpu
  cpu -.-> itp["ITP-L6009: voices"]:::dig
  wave["wave memory, 2 to 32 MB"]:::dig --> itp
  coef["two coefficient ROMs"]:::dig -.-> itp
  itp --> flr["FLR-L6009: filters, mix"]:::dig
  flr --> dac["DACs"]:::conv --> outa["output filters, amplifiers"]:::ana --> outs([stereo, 1-8, send]):::ext
  flr --> dsp["DSP56001 effects (S1100)"]:::dig --> dac
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The ADCs and sampling are absent on the S1000PB (reported: [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)). Where the DSP56001's output joins the outputs is not known (inferred).

### Logical: inside the L6009 pair, stock firmware

As the voices are described by Akai and modelled in [MAME's L6009 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l6009.cpp).

```mermaid
flowchart LR
  subgraph CHIP["ITP-L6009 + FLR-L6009, 16 voices"]
    direction LR
    rd["sample read, loops"]:::dig --> ip["pitch: interpolation from ROM tables"]:::dig --> f["low-pass, 18 dB per octave, no resonance"]:::dig --> a["amplifier"]:::dig --> m["pan, output select, send"]:::dig
    e1["envelope 1, ADSR"]:::dig -.-> a
    e2["envelope 2"]:::dig -.-> f
    l["LFO"]:::dig -.-> ip
  end
  cpu([CPU writes the voice registers]):::ext -.-> rd
  m --> o([stereo, 1-8, effect send]):::ext
  class CHIP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

The DSP56001 of the S1100 runs effects whose program was not read; [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) disables it.

### Logical: modified firmware

The voice chips are unchanged by any known firmware. On the CPU side, [HardwareSecurityModule/akai-s1000-enhanced](https://github.com/HardwareSecurityModule/akai-s1000-enhanced) adds MIDI controllers for cutoff, envelope depth, key tracking, sample start, glide and the effect send, and [HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay) records the input into memory and plays it back as a multi-tap delay (reported).

```mermaid
flowchart LR
  inp([left input]):::ext --> adc["ADC"]:::conv --> buf["delay memory in wave RAM"]:::dig --> taps["four taps, feedback filter, gate LFO"]:::dig --> dac["DACs"]:::conv --> o([stereo out]):::ext
  midi([MIDI CC, clock]):::ext -.-> taps
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

That diagram is the delay OS, as its own page describes it ([HardwareSecurityModule/akai-s1000-effect-delay](https://github.com/HardwareSecurityModule/akai-s1000-effect-delay)); how it uses the voice chips is our inference.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | 16-bit, 44.1 or 22.05 kHz, mono or stereo | converter | documented (S1100) |
| K2 | Pitch | interpolation, ±2 octaves in cents. [MAME's L6009 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l6009.cpp) gives six-point sinc interpolation with four coefficient tables in ROM (after a [KVR forum thread](https://www.kvraudio.com/forum/viewtopic.php?t=628777)); [MAME's L7A1045 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp) says four points | digital, ITP-L6009 | documented; reported |
| K3 | Filter | low-pass, 18 dB per octave, no resonance | digital, FLR-L6009 | documented (S1100); reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)) |
| K4 | Envelopes | two digital ADSR | digital | documented (S1100) |
| K5 | LFO | modulation; version 2.0 adds key position control of speed, depth and delay | digital | documented (version 2.0 notes) |
| K6 | Oscillators | none beyond samples; version 1 shipped synth waveforms in memory, version 2.0 dropped them | — | documented (version 2.0 notes) |
| K7 | Effects | S1000: none inside, a send and return. S1100: DSP56001 | digital (S1100) | documented (S1100); reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)) |
| K8 | Mixer | per-voice output choice: stereo, 1 to 8, send | digital | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V50 (µPD70216); 16 MHz crystal on the S1000, 20 MHz on the S1100 | documented (S1100 parts list); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| P2 | Program memory | S1000: 128 KB in two 64 KB EPROMs. S1100: 256 KB in two 1 Mbit EPROMs | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)); documented (S1100 parts list) |
| P3 | CPU RAM | S1000 256 KB, S1100 512 KB | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| P4 | Sound engine | Akai ITP-L6009 and FLR-L6009, 16 voices, clocked from 33.8688 MHz | documented (S1100 parts list); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| P5 | Wave memory | 2 MB; to 8 MB with up to three EXM005 (2 MB) boards, to 32 MB with up to four EXM008 (8 MB) boards | documented (S1100); reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)) |
| P6 | Items | 200 samples, 100 programs (S1100) | documented (S1100) |
| P7 | Display | 240 × 64 graphic LCD, LC7981 controller | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| P8 | Size, weight | 3U rack; S1100 10.1 kg | documented (S1100) |
| P9 | S1000HD, S1000KB | an internal 40 MB hard disk; 61 keys and room for an 80 MB disk | reported ([Wikipedia](https://en.wikipedia.org/wiki/Akai_S1000)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC µPD70216 (V50) | CPU, with its own DMA, timers, interrupt and serial (MIDI) units | — | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H2 | 2 × EPROM | OS: S1000 two 64 KB at IC9 and IC10, even and odd bytes; S1100 two MBM27C1001 | `0xE0000` (S1000), `0xC0000` (S1100) | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)); documented (S1100) |
| H3 | Akai ITP-L6009 | voice generator | I/O `0x4000` | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H4 | Akai FLR-L6009 | filters and mixer | I/O `0x5000` | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H5 | 2 × coefficient ROM | interpolation tables for the L6009 (two 64 KB, labelled LSB and MSB in the parts list) | on the sound chips' bus | documented (S1100); reported ([MAME's L6009 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l6009.cpp)) |
| H6 | Fujitsu MB89352 | SCSI controller | I/O `0x0000` | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H7 | NEC floppy controller | S1000: µPD72066 (MAME). S1100: µPD72068 in the parts list, µPD72069 in MAME | I/O `0x1000` | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H8 | MB89255 (8255 type) | key matrix and LEDs | I/O `0x2000` | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H9 | 74HC259 latch | ADC clock, mute, floppy select and motor, input monitor | I/O `0x3000` | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H10 | LC7981 | LCD controller | I/O `0x6000` | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H11 | Motorola DSP56001 | effects (S1100 only), on its own board | host port at I/O `0x7800` | documented (S1100); reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| H12 | Burr-Brown PCM56P | DAC | — | documented (S1100) |
| H13 | Fujitsu MB8841 | a 4-bit microcontroller; its role is not stated | — | documented (S1100 parts list); role unknown |
| H14 | key-scan microcontroller (S1000KB) | the keyboard; probably a µPD7811 | — | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)), itself a guess there |

## Memory map

From [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), which was written from the boards and ROMs; not checked here.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x3FFFF` | CPU RAM, 256 KB (S1100: to `0x7FFFF`, 512 KB) | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| A2 | `0xE0000`–`0xFFFFF` | OS ROM, 128 KB (S1100: `0xC0000`–`0xFFFFF`, 256 KB) | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| A3 | the rest | unmapped; a read returns its own address, and the OS uses this to tell whether the S1000KB's keyboard is fitted | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| A4 | I/O `0x0000`–`0x6FFF` | SCSI, floppy, keys, latch, the two sound chips, LCD, each on its own 4 KB ([Chips](#chips)) | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| A5 | wave memory | not in the CPU's map: it sits on the sound chips' bus (24-bit addresses) and is filled by DMA | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp), [MAME's L6009 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l6009.cpp)) |
| A6 | interrupts | end of DMA IRQ2, SCSI IRQ3, floppy IRQ4, the two dials INTP5 and INTP6 | reported ([MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp)) |
| A7 | I/O `0x8012`–`0x8036` | ports the 4.40 code uses: MIDI send data `0x8020` and status `0x8022` (bit 0 = ready); `0x8012` bit 7 set while a SysEx message is being sent; `0x8034`, read inverted after a write to `0x8036`, as panel input beside `0x2000` ([H8](#H8)). Which chip answers there is not established; the V50's own peripheral registers, moved there, would fit | code (the ports); inferred (the chip) |
| A8 | RAM at run time | the boot code copies the OS from ROM into RAM `0x00000`–`0x1FFFF` and runs it there ([B7](https://wiki.jamtronix.com/s1000/boot-and-firmware/index.md#B7)) | code |

## Sources

The S1100 service manual (specification, test mode, parts list); [MAME's s1000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s1000.cpp) and [MAME's L6009 device](https://github.com/mamedev/mame/blob/master/src/devices/sound/l6009.cpp). Full list in [sources.md](https://wiki.jamtronix.com/s1000/sources/index.md).
