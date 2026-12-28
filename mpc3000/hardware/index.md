# Akai MPC3000: hardware

From the MPC3000 service manual ([Internet Archive](https://archive.org/details/akai_MPC3000_SERVICE_MANUAL)), the operator's manual, and
[MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) by R. Belmont, which maps the chips, ports, interrupts and DMA.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Stereo out L, R | out | 1/4-inch jack | mono each, +6 dBm into 600 ohms; balance not stated | documented |
| IO2 | Individual outs 1–8 | out | 1/4-inch jack | mono each, +6 dBm | documented |
| IO3 | Record in L, R | in | 1/4-inch jack | mono each, three gain ranges | documented |
| IO4 | Digital in | in | not stated | S/PDIF, for sampling | documented |
| IO5 | MIDI IN 1, 2 | in | 5-pin DIN | MIDI, merged | documented |
| IO6 | MIDI OUT A–D | out | 5-pin DIN | MIDI, independent | documented |
| IO7 | SCSI | both | 25-pin D-sub | SCSI | documented |
| IO8 | Sync in, out | in, out | jack | FSK24, quarter-note clicks; SMPTE with the option chip | documented |
| IO9 | Footswitch 1, 2 | in | jack | switch, assignable | documented |
| IO10 | Headphones | out | jack | stereo | documented |
| IO11 | Floppy | both | 3.5-inch drive | 1.44 MB HD or 2DD | documented |
| IO12 | Mains | in | cable | 120 V US, 220–240 V Europe; 40 W | documented |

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

Digital from the converters inward; the record inputs and the outputs have analogue stages around them.

```mermaid
flowchart LR
  pads([pads, keys, wheel]):::ext -.-> sub["µPD78C10 panel CPU"]:::dig -.-> uart["TE7774 quad UART"]:::dig
  midi([MIDI IN 1, 2]):::ext -.-> uart -.-> cpu["V53 CPU, 16 MHz"]:::dig
  cpu -.-> dsp["L7A1045 DSP"]:::dig
  ram["sample DRAM, 2 to 16 MB"]:::dig --> dsp
  rin([record in]):::ext --> pre["input gain"]:::ana --> adc["A/D"]:::conv --> dsp
  spdif([digital in]):::ext --> rx["YM3623B receiver"]:::dig --> dsp
  dsp --> dac["PCM69A D/A, SM5841 filter"]:::conv --> outs["output stages"]:::ana --> o([stereo and 8 outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the L7A1045, stock firmware

The DSP's internals are known only from [MAME's emulation of it](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp); this is the voice as the manual presents it.

```mermaid
flowchart LR
  subgraph D["L7A1045 voice"]
    direction LR
    s["16-bit sample from DRAM"]:::dig --> f["resonant low-pass, 12 dB/octave"]:::dig --> a["level, pan, output"]:::dig
    e["envelopes"]:::dig -.-> f
    e -.-> a
  end
  cpu["V53: sequencer, note variation"]:::dig -.-> s
  class D box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The Vailixi 3.50 OS (third party) replaces the main program; its maker's page lists sample editing, memory and SCSI changes but none to the voice
(reported: [mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000)). Later third-party OSes, on boot floppy or EPROM, add their
own offline sample processing (a bit and rate crusher, time stretch, effects) (reported: [Deep88](https://www.deep88.com/vibecod/mpc3000/), [SPODMOD](https://www.mpc3000xl.com/)).

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 32, from samples in DRAM | digital, L7A1045 | documented |
| K2 | Filter | resonant low-pass, 12 dB a octave, per voice | digital, L7A1045 | documented |
| K3 | Sample bus | 16 bits wide with 24 address bits, room for 32 MB; DMA channel 3 | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| K4 | Output conversion | PCM69A converters with an SM5841 digital filter (18-bit serial) | converter | documented |
| K5 | Digital input | YM3623B S/PDIF receiver | digital | documented |
| K6 | Effects, oscillators, LFO | none | — | documented |
| K8 | The DSP | 32 voices with 8-point windowed-sinc interpolation; ten outputs (eight individual and a stereo pair), each voice to one of them, the pair or both; the same chip as in the S2000 and S3000 family | digital, L7A1045 | reported ([MAME's L7A1045 emulation](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| K7 | Panel | the µPD78C10 scans the 16 pads (velocity and pressure), the keys and the data wheel, and lights the LEDs through latches | digital | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V53 (µPD70236GD-16), 16 MHz; MAME runs it as a V53A from a 32 MHz crystal | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| P2 | Program memory | two 27C020 EPROMs, low and high bytes: 512 KB | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| P3 | RAM | 1 MB static (two HM658512); 4 KB battery-backed | documented (parts); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), sizes) |
| P4 | Sample memory | 2 MB, up to 16 MB (188 s mono) by Akai's specification; 32 MB machines exist by [Vintage Synth Explorer](https://www.vintagesynth.com/akai/mpc3000) and [mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000) | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc3000), 16 MB) |
| P5 | Sampling | 16-bit linear, 44.1 kHz | documented |
| P6 | Sequencer | 99 sequences, 99 tracks, 75,000 notes, 96 per quarter note; 20 songs of 250 steps | documented |
| P7 | Programs | 24, of 64 sound assignments; 128 sounds in memory | documented |
| P8 | Display | 240 × 64 dots graphic LCD (LC7981) | documented |
| P9 | Size, weight | 440 × 121 × 405 mm, 9 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC µPD70236GD-16 (V53) | CPU, with on-chip DMA, timer and interrupt controller | — | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H2 | NEC µPD78C10AGQ, 12 MHz | panel processor; its own 32 KB EPROM, version 1.0 | own bus | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H3 | L7A1045 L6028 DSP-A | sound | I/O `0x60`–`0x6F` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H4 | TE7774 | quad UART: MIDI and the panel link | I/O `0xC0`–`0xDF` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H5 | MB89352A | SCSI controller | I/O `0xA0`–`0xBF` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H6 | µPD72069 | floppy controller | I/O `0xE8`–`0xEB` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H7 | LC7981 | LCD controller | I/O `0xE0`, `0xE2` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| H8 | MB89254 (an 8254-type timer) | sync timing | I/O `0xF0`–`0xF7` | documented (part); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), role) |
| H9 | MB89255B (an 8255-type port chip) | parallel ports; MAME has two such ports | I/O `0x80`, `0xF8` | documented (part); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), ports) |
| H10 | YM3623B | S/PDIF receiver | — | documented |
| H11 | PCM69AP, SM5841HP | D/A converters, digital filter | — | documented |
| H12 | MB814400 | sample DRAM, 1M × 4 | DSP bus | documented |

## Memory map

From [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) (reported), not checked against a schematic here.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x07FFFF` | OS EPROMs; repeated at `0x080000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| A2 | `0x300000`–`0x3FFFFF` | RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| A3 | `0x500000`–`0x500FFF` | battery-backed RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| A4 | I/O `0x00`, `0x20` | LED latches | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

### Interrupts and DMA

| ID | Line | Source | Tag |
|---|---|---|---|
| Q1 | IRQ 3 | floppy and SCSI | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| Q2 | IRQ 4 | any UART transmitter ready | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| Q3 | IRQ 5 | UART receivers 1–3 (MIDI IN 1, 2 and the panel) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| Q4 | IRQ 6 | SMPTE sync in | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| Q5 | IRQ 7 | UART receiver 4 (the panel) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| Q6 | DMA 0, 1, 2, 3 | SCSI, floppy, a direct audio stream (purpose unsure), the DSP | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |

## Sources

The MPC3000 service manual's parts lists and block diagrams; [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp). Details in [sources.md](https://wiki.jamtronix.com/mpc3000/sources/index.md).
