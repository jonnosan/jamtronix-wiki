# Akai MPC2000 and MPC2000XL: hardware

From the MPC2000 service manual ([Internet Archive](https://archive.org/details/lost_manuals_Akai--MPC2000--service--ID9621)), the MPC2000XL
manual, reviews, [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) by R. Belmont, and a read of the XL's OS 1.20 (tagged code). No XL service manual was read.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Record in L, R | in | two 1/4-inch TRS | mono balanced each | documented (MPC2000) |
| IO2 | Stereo out L, R | out | 1/4-inch jack | mono each; balance not stated | documented |
| IO3 | Assignable mix outs 1–8 | out | 1/4-inch jack | mono unbalanced each | the IB-M208P board (documented) |
| IO4 | Digital in, out | in, out | phono | S/PDIF | the IB-M208P board (documented) |
| IO5 | MIDI IN 1, 2 | in | 5-pin DIN | MIDI, merged | documented |
| IO6 | MIDI OUT A, B | out | 5-pin DIN | MIDI | documented |
| IO7 | SCSI | both | 25-pin D-sub (MPC2000); 50-pin SCSI-2 (XL) | SCSI | documented (MPC2000); reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl), XL) |
| IO8 | SMPTE in, out | in, out | jack | SMPTE | needs the IB-M20T board (MPC2000) or the IC-M2TC chip (XL) (documented) |
| IO9 | Headphones | out | 1/4-inch jack | stereo, 200 mW | documented |
| IO11 | Floppy | both | 3.5-inch drive | 2HD or 2DD | documented |
| IO12 | Mains | in | cable | 120 V US, 220–240 V Europe; 23 W, 13 W without options (MPC2000) | documented |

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

The sound is digital from converter to converter; the converters and output stages are not detailed here.

```mermaid
flowchart LR
  pads([pads, keys, wheel]):::ext -.-> sub["µPD78C10 panel CPU"]:::dig -.-> cpu["V53 CPU"]:::dig
  midi([MIDI IN 1, 2]):::ext -.-> sio["MB89371A serial"]:::dig -.-> cpu
  cpu -.-> dsp["L7A1045 DSP"]:::dig
  ram["sample SIMMs, 2 to 32 MB"]:::dig --> dsp
  rin([record in]):::ext --> adc["A/D"]:::conv --> dsp
  dsp --> fx["EB16 effects board"]:::dig --> dac["D/A"]:::conv --> o([stereo out]):::ext
  dsp --> dac
  dsp --> io["IB-M208P: 8 outs, S/PDIF"]:::conv
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the L7A1045, stock firmware

As on the [MPC3000](https://wiki.jamtronix.com/mpc3000/hardware/index.md#logical-inside-the-l7a1045-stock-firmware): the chip is the same (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)); the voice as the manual presents it.

```mermaid
flowchart LR
  subgraph D["L7A1045 voice"]
    direction LR
    s["16-bit sample from SIMM memory"]:::dig --> f["resonant low-pass"]:::dig --> a["level, pan, output"]:::dig
    e["envelopes"]:::dig -.-> f
    l["LFOs"]:::dig -.-> f
  end
  a --> fx["EB16: up to 4 effects"]:::dig
  class D box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

[dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack) adds, among other things, a low-pass and high-pass filter
choice, SP-1200 and S900 style sampling modes, and a longer EB16 delay (reported). Not drawn: how each is made in the chip is not stated.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Voices | 32 | digital, L7A1045 | documented |
| K2 | Filter | resonant low-pass per voice | digital | documented; reported ([Vintage Synth Explorer](https://www.vintagesynth.com/akai/mpc2000)) |
| K3 | LFOs | two | digital | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/akai/mpc2000)) |
| K4 | Effects | EB16 board, up to four effects | digital, option | documented; reported ([Vintage Synth Explorer](https://www.vintagesynth.com/akai/mpc2000)) |
| K5 | Time-stretch, slicing (XL) | 18 time-stretch algorithms in three qualities; a sample cut into up to 16 zones | digital, CPU or DSP not stated | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)) |
| K7 | The DSP | 32 voices with 8-point windowed-sinc interpolation; ten outputs (eight individual and a stereo pair), each voice to one of them, the pair or both; the same chip as in the S2000 and S3000 family | digital, L7A1045 | reported ([MAME's L7A1045 emulation](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp)) |
| K6 | Oscillators | none: sample playback only | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC V53 (V53A in MAME), from a 32 MHz crystal | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| P2 | Program memory | MPC2000: a 32 KB boot ROM, the OS loaded from disk into RAM. XL: 512 KB of flash (an Intel E28F800B5 boot-block flash by MAME's notes) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |
| P3 | Program RAM | MPC2000 1 MB (two HM514260); XL 4 MB (two HM5118160) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| P4 | Sample memory | 2 MB, up to 32 MB in two 72-pin 70 ns SIMM slots | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)) |
| P5 | Sampling | 16-bit, 44.1 kHz | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)) |
| P6 | Sequencer | MPC2000: 99 sequences of 64 tracks, 100,000 notes, 96 per quarter note, 20 songs of 250 steps. XL: 300,000 notes, 256 samples | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl), XL) |
| P7 | Display | 248 × 64 dots graphic LCD (LC7981); the XL's tilts | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)) |
| P8 | Options | EB16 effects; FMX008M 8 MB flash board for sounds; IB-M208P outputs and S/PDIF; IB-M20T SMPTE (MPC2000), IC-M2TC chip (XL) | documented |
| P9 | Weight (MPC2000) | 6.3 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | NEC V53 (µPD70236 family) | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H2 | NEC µPD78C10AGQ, 12 MHz | panel processor, own 32 KB ROM (version 1.0) | own bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H3 | L7A1045 L6028 DSP-A | sound | I/O `0x80`–`0x8F` | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H4 | MB89371A | two serial channels: MIDI A and B; the 1.20 MIDI routines read and write I/O `0x182` | I/O `0x180`, `0x1A0` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)); code (`0x182`) |
| H5 | MB89352 | SCSI controller | I/O `0x00`–`0x1F` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H6 | µPD72068 / 72069 | floppy controller | I/O `0x20`–`0x23` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H7 | LC7981 | LCD controller, two of them in the I/O map; the OS writes the screen, and no path that sends its contents out was found in 1.20 | I/O `0x60`, `0x100` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)); code (not found in the read) |
| H8 | ATA interface (XL) | IDE, shared interrupt with the floppy | I/O `0xE0`, `0x1E0` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H9 | E28F016SA | flash, listed in the MPC2000 parts list (the flash board, inferred); MAME puts eight 28F016SA in the sound chip's address space, not the CPU's | — | documented (part); inferred (role); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| H10 | NEC V53 on-chip peripherals | DMA, timers, interrupts and serial unit; set first by the 1.20 start-up code | I/O `0xFFFC`–`0xFFFF` written at start-up | code |

## Memory map

From [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) (reported), not checked against a schematic here.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x07FFFF` | RAM | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A2 | `0x080000`–`0x0FFFFF` | the ROM or flash, mirrored higher up | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A3 | `0x180000`–`0x1FFFFF` | RAM (MPC2000) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A4 | `0x100000`, `0x200000` … `0x700000` | more RAM, a 512 KB block at each (XL) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A5 | I/O `0xA0`–`0xA3` | effects board | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A6 | I/O `0xC0` | sampling A/D start and stop | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A7 | I/O `0x140`, `0x160` | LED latches | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A8 | I/O `0x1C0` | SMPTE (LTC) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A9 | I/O `0xE0`–`0xFF`, `0x1E0`–`0x1FF` | ATA (XL) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| A10 | `0xFFFF0` | the reset vector, in the flash's top 16 bytes (file offset `0x7FFF0`) | code |

## Sources

The MPC2000 service manual (specifications, parts list, test mode); [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp); the XL OS 1.20 read. Details in [sources.md](https://wiki.jamtronix.com/mpc2000/sources/index.md).
