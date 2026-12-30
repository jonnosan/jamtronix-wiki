# Akai MPC60: hardware

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Stereo out L, R | out | jack | mono unbalanced each | −3 dBV, 600 Ω (documented) |
| IO2 | Individual outputs 1–8 | out | jack | mono unbalanced each | 0 dBV, 600 Ω; a pad's sound can go to one (documented) |
| IO3 | Echo send | out | jack | mono unbalanced | the echo send mix, −1.5 dBV (documented) |
| IO4 | Echo return | in | jack | not stated | −3 dBV, 10 kΩ, into the stereo mix (documented) |
| IO5 | Record in | in | jack | mono | high, mid and low gain: −65, −45 and −27 dBm, 45 kΩ (documented); balanced (reported: [polynominal.com](https://www.polynominal.com/akai-mpc60/)) |
| IO6 | Headphones | out | jack | stereo | MPC60-II only (documented) |
| IO7 | MIDI In 1, 2 | in | 5-pin DIN | MIDI | mergeable (documented) |
| IO8 | MIDI Out A–D | out | 5-pin DIN | MIDI | independent, 16 channels each (documented) |
| IO9 | Sync in, out | in, out | jack | tape sync tones (SMPTE, FSK24), quarter-note clicks | in 0.5–1 V p-p; out 1 V p-p, 220 Ω (documented) |
| IO10 | Metronome | out | jack | click | (documented) |
| IO11 | Foot switch 1, 2 | in | jack | switch | assignable (documented) |
| IO12 | RS-232C | in, out | DB-25 | serial | original MPC60 only; never given a function (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-mpc60/1079)) |
| IO13 | SCSI (option) | in, out | not stated | SCSI | Marion Systems MPC-SCSI; on the original MPC60 it can occupy the RS-232C opening, on the MPC60-II a blanked hole (documented: [Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)) |
| IO14 | Floppy drive | in, out | built in | 3.5-inch double density | 793 KB in the unit's own format (documented) |
| IO15 | Mains | in | IEC | 100, 120, 220 or 240 V AC, 30–32 W | (documented) |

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

Digital from the record-input converter to the output converters; analogue before and after. The parts are from
[MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) (reported) unless the table below says otherwise.

```mermaid
flowchart LR
  pads([pads, keys, slider, wheel]):::ext -.-> pcpu["µPD78C11 panel CPU"]:::dig
  pcpu -.-> cpu["80186, 10 MHz"]:::dig
  midi([MIDI 2 in, 4 out]):::ext -.-> sio["2 × MB89371 serial"]:::dig -.-> cpu
  cpu -.-> dsp["L4003 sound chip, 16 voices"]:::dig
  rin([record in]):::ext --> pre["preamp, 3 gains"]:::ana --> adc["ADC, 16-bit"]:::conv --> dsp
  dsp <--> sram["sound DRAM, 12-bit words"]:::dig
  dsp --> dac["DACs, 16-bit"]:::conv --> filt["output stages"]:::ana --> outs([stereo, 8 outs, echo send]):::ext
  cpu -.-> fdc["µPD72066 floppy"]:::dig
  cpu -.-> scsi["NCR5380 SCSI (option)"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 80186, stock firmware

The 80186 makes no sound: it sets each L4003 voice's start, pitch, envelope and output (reported:
[MAME L4003](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp)). The program's blocks, from the manual's
functions:

```mermaid
flowchart LR
  subgraph CPU["80186 program"]
    direction LR
    q["sequencer, 99 sequences, songs"]:::dig -.-> pg["programs: note to sound, envelope, tuning, mix"]:::dig
    m["MIDI in, merge, filter"]:::dig -.-> q
    q -.-> mo["MIDI out, 4 ports"]:::dig
    sy["sync: clock, MTC, SMPTE, FSK"]:::dig -.-> q
    f["floppy, SCSI files"]:::dig -.-> pg
  end
  p([pads via panel CPU]):::ext -.-> pg
  pg -.-> v["L4003 voices"]:::dig
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The sound path is the L4003's whatever the OS. Version 3.x adds sound compression (40 kHz sounds resampled to 20 kHz) and
stereo pairs of mono voices (documented). The third-party [MPC60XL](https://mfbeatz.github.io/mpc60xl/) mod for 3.15 lists a
filter among its additions (reported); how it is made on this hardware is not known.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sampling | one mono input at a fixed 40 kHz; stereo in 3.x is two mono takes joined afterwards | analogue, converter | documented |
| K2 | Sample format | 16-bit converters, samples stored in a non-linear 12-bit form | digital | documented |
| K3 | Voices | 16, each a sample player with its own pitch, level envelope and output; 12-bit wave bus | digital (L4003) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp)) |
| K4 | Envelope | attack and decay, set per note number; decay can follow the Note Variation slider | digital (L4003) | documented |
| K5 | Mixer | stereo mix with pan, eight individual outputs and an echo send, per note number | digital (L4003) and analogue outputs | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp): 10 outputs) |
| K6 | Filter, LFO, effects | none | — | documented (the MPC3000 comparison in the [Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)) |
| K7 | Converters | DAC Burr-Brown PCM54HP, ADC PCM77P | converter | reported ([polynominal.com](https://www.polynominal.com/akai-mpc60/)) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 80186 at 10 MHz | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp): MBL80186-10, 20 MHz crystal) |
| P2 | Program memory | four 64 KB EPROMs (27C512), 256 KB | documented (four chips); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |
| P3 | Sequence memory | 512 KB, about 60,000 notes; lost at power-off | documented |
| P4 | Sound memory | 750 KB, 13.1 s; 1.5 MB, 26.2 s, with the EXM003 expansion board | documented |
| P5 | Sound engine | 16 voices, 40 kHz, 12-bit non-linear | documented |
| P6 | Sounds | 128 in memory and 8 programs of 64 assignments (3.x); 34 sounds in 2.x; 32 in 1.0 | documented; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-mpc60/1079), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| P7 | Display | 240 × 64 dot LCD (40 × 8 characters) | documented |
| P8 | Pads | 16, velocity and pressure | documented |
| P9 | Sequencer | 99 sequences of 99 tracks, 20 songs of 250 steps, 96 ticks a quarter note | documented |
| P10 | Size, weight | 495 × 127 × 471 mm, 10.5 kg | documented |

## Chips

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) unless tagged otherwise. Addresses are the
80186's I/O ports.

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | Fujitsu MBL80186-10 | main CPU | — | reported (MAME); documented (80186) |
| H2 | NEC µPD78C11 at 12 MHz, mask ROM 044 (4 KB), with a 2764 panel EPROM "op v1-1" | panel processor: keys, pads, slider, data wheel; sends to the main CPU over a serial line into H6 | serial link to the main CPU | reported (MAME) |
| H3 | L4003 | sound chip: 16 voices of 12-bit samples, 8 individual outputs and a stereo pair, no DMA | I/O `0x0000`–`0x0003` | reported ([MAME L4003](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp)) |
| H4 | NEC µPD72066 | floppy controller | I/O `0x0080`; DMA `0x00A0` | reported (MAME) |
| H5 | Sanyo LC7981 (HD61830-compatible) | LCD controller, 240 × 64 dots; its display memory can be read back as well as written (status `0x00B0`, data read `0x00B2`, control `0x00B4`, data write `0x00B6`) | I/O `0x00B0`–`0x00B6` | reported (MAME) |
| H6 | 2 × Fujitsu MB89371 | serial, two channels each: MIDI ins 1–2 and outs 1–2 on one (I/O `0x0100`–`0x0117`); the panel processor's line, RS-232C receive and outs 3–4 on the other (I/O `0x0120`–`0x0137`); 2.14's MIDI routine uses both | I/O `0x0100`–`0x0137` | reported (MAME); code (2.14) |
| H7 | MB89255A (8255) | parallel port: foot switches, the I-0055 sync chip, floppy control | I/O `0x0200` | reported (MAME) |
| H8 | I-0055 | tape sync chip (SMPTE, clock) | via H7 | reported (MAME) |
| H9 | Sony CXK5816 SRAM, with battery | 2 KB of system parameters | memory `0xBF000` | reported (MAME); documented (kept at power-off) |
| H10 | 4 × 81C4256 | 512 KB DRAM, sequences and program data | memory `0x00000` | reported (MAME) |
| H11 | NCR5380 | SCSI, on the Marion Systems option board | I/O `0x0220`–`0x023F` | reported (MAME) |
| H12 | 2 × HC259 latches | the key lights, low and high banks | I/O `0x01C0`, `0x01E0` | reported (MAME) |
| H13 | 80186 on-chip peripherals | timers, DMA, interrupt controller and chip selects; 2.14's start-up writes the chip selects first ([B8](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#B8)) | I/O `0xFF00`–`0xFFFF` | code |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp); not checked against a schematic here.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x7FFFF` | DRAM | reported |
| A2 | `0xBF000`–`0xBFFFF` | battery-backed SRAM, one byte per word | reported |
| A3 | `0xC0000`–`0xFFFFF` | program EPROMs: two pairs, even and odd bytes interleaved | reported |
| A4 | sound chip's own bus | up to 1,024 K 12-bit words of sound memory | reported ([MAME L4003](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp)) |

2.14 fits this map: its reset code runs from the top of `0xC0000`–`0xFFFFF` and its stack is in DRAM (code;
[B8](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#B8)). The operating system runs on KADAK's AMX real-time kernel ([B9](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#B9)).

## Sources

The 3.1 manual's specifications; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) for the chips;
the 2.14 code for what the program does with them;
a 65-page service manual covering the memory expansion board is listed by
[ManualsLib](https://www.manualslib.com/manual/997884/Akai-Mpc-60.html) but was not read. Details in [sources.md](https://wiki.jamtronix.com/mpc60/sources/index.md).
