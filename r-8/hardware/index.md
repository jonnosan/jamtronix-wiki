# Roland R-8, R-8M and R-8 MkII: hardware

The chips and memory map are from [MAME's R-8 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)
(a skeleton by AJR and Valley Bell, not working, no sound), the UART, interrupts and LCD address from our reading of the R-8 2.02 code, and the sound chip from
[MAME's LP device](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp); the R-8 MkII's test
points from its service notes ([ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html)); the sockets
and specifications from the owner's manuals. The R-8's own 26-page service notes are listed on
[ManualsLib](https://www.manualslib.com/manual/1331862/Roland-R-8.html) without a readable text and were not used.

## I/O

R-8 (documented: [owner's manual](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf)):

All rows: documented ([R-8 owner's manual](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf)), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT L (MONO), R | out | 1/4" jack | mono unbalanced each | the stereo mix, seven pan positions |
| IO2 | MULTI OUTPUT 1–8 | out | 1/4" jack | mono unbalanced each | silent until instruments are assigned to them |
| IO3 | Headphones | out | stereo jack | stereo (two channels on one jack) | |
| IO4 | MIDI IN, OUT, THRU | in; out; out | 5-pin DIN | MIDI | |
| IO5 | TAPE SYNC IN, OUT | in; out | jack | FSK sync | |
| IO6 | START/STOP | in | jack | footswitch (DP-2, FS-5U) | |
| IO7 | VALUE | in | jack | expression pedal (EV-5, EV-10) | |
| IO8 | RAM card slot, ROM card slot | — | card | M-256E or M-256D RAM card; SN-R8 sound card | |
| IO9 | AC adaptor | in | socket | Roland ACH adaptor made for the R-8; polarity not stated | 7 W |

R-8M (documented: [owner's manual](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf)):

All rows: documented ([R-8M owner's manual](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf)), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO10 | MIX OUT L (MONO), R | out | 1/4" jack | mono unbalanced each | |
| IO11 | MULTI OUT 1–6 | out | 1/4" jack | mono unbalanced each | |
| IO12 | Headphones | out | stereo jack | stereo (two channels on one jack) | |
| IO13 | MIDI IN, OUT | in; out | 5-pin DIN | MIDI | a THRU socket not confirmed in the pages read |
| IO14 | Sound ROM card slots, three; RAM card slot | — | card | SN-R8 cards; M-256E | |

The R-8 MkII has the R-8's stereo and eight multi outputs and a MIDI THRU (documented: [owner's manual](https://cdn.roland.com/assets/media/pdf/R-8MKII_OM.pdf)).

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

Digital up to the DAC; after it, output amplifiers only. The output count and DAC part below are the R-8 MkII's
where they differ.

```mermaid
flowchart LR
  panel([pads, buttons, sliders, LCD]):::ext -.-> cpu["µPD78210 or µPD78213, 12 MHz; 128 KB EPROM; 32 KB battery RAM"]:::dig
  io([MIDI, tape sync, pedals]):::ext -.-> cpu
  fsk["BU3904S FSK"]:::dig -.-> cpu
  cpu -.-> lp["Roland LP: MB87419 + MB87420, 32 voices"]:::dig
  rom["sound ROMs, 1 MB (MkII: three)"]:::dig --> lp
  card([SN-R8 card, 512 KB]):::ext --> lp
  lp --> dac["DAC (MkII: PCM54)"]:::conv
  dac --> amp["output amplifiers"]:::ana --> out([stereo, multi outs]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the Roland LP, stock firmware

The LP is a fixed-function sample player set up by the CPU; the CPU's program holds the sequencer, the feel patches
and the instrument tables.

```mermaid
flowchart LR
  subgraph LP["Roland LP, per voice"]
    direction LR
    addr["start, loop, end address; bank; loop mode"]:::dig --> rd["read and decode sample"]:::dig --> interp["rate (2.14 fixed point) and interpolation"]:::dig --> env["envelope, volume"]:::dig --> pan["pan to left, right"]:::dig
  end
  cpu(["CPU: instrument, pitch, decay, nuance, pan"]):::ext -.-> addr
  pan --> dac(["DAC"]):::ext
  class LP box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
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
| K1 | Voices | 32; each instrument can use two partials (sound parameters give each its own decay) | digital (LP) | documented (32 voices, two partials); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp)) |
| K2 | Samples | Roland states 44.1 kHz sampling and 16-bit dynamic range. The LP core in [gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/lp) decodes a differential (DPCM) format with a loop anchor byte; [MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp)'s register notes give a rate field where `0x4000` = 32 kHz and a tone table rate code for 44.1 kHz | digital (LP) | documented; format reported |
| K3 | Playback rate | the LP's own output runs at the chip clock over 1,024 (33.8688 MHz gives 33.075 kHz) | digital (LP) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp)) |
| K4 | Loops | normal, ping-pong forwards first, ping-pong backwards first | digital (LP) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| K5 | Pitch | ±4 octaves in 10-cent steps per instrument | digital (LP) | documented |
| K6 | Envelope | a decay per partial, 0–127; the LP has a per-voice rate and target | digital (LP) | documented; reported ([gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/lp)) |
| K7 | Nuance | 0–15, chooses between samples or shapes of kick, snare, toms, hi-hat and ride | digital (CPU, sample choice) | documented |
| K8 | Pan | seven positions in the stereo mix, or a multi output | digital (LP) | documented |
| K9 | Filters, LFO, effects | none in the instrument | — | documented |
| K10 | Feel patches | the CPU varies timing, velocity, decay, pitch and nuance by a groove and random factors | digital (CPU) | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | NEC µPD78210 (R-8) or µPD78213 (R-8M, R-8 MkII), 78K/II family, 12 MHz | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| P2 | Program memory | 128 KB EPROM (27C010) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| P3 | RAM | 32 KB (SRM20256LC), battery-backed; R-8 MkII two | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| P4 | Sound engine | Roland LP, MB87419 and MB87420, 33.8688 MHz; 32 voices | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp)); voices documented |
| P5 | Instruments | R-8: 68 internal, 26 copies, 26 from a card; R-8M: 68 and up to three cards; R-8 MkII: 200 and 26 copies | documented |
| P6 | Sequencer (R-8) | 32 preset and 100 user patterns of up to 99 bars, 10 songs of up to 999 parts; 1/96 note writing, 1/384 playing; tempo 20–250 | documented |
| P7 | Sequencer (R-8 MkII) | 32 preset and 200 user patterns, 10 songs | documented |
| P8 | Size, weight (R-8) | 410 × 290 × 70 mm, 3.1 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | µPD78210 (R-8), µPD78213 (R-8M, MkII) | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| H2 | 27C010 EPROM | program, 128 KB | `0x00000`–`0x1FFFF` | reported |
| H3 | SRM20256LC | battery RAM, 32 KB | `0x20000`–`0x27FFF`; MkII second at `0x28000`–`0x2FFFF` | reported |
| H4 | MB87419 + MB87420 (Roland LP) | sound generator | registers `0x70000`–`0x7001F` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_lp.cpp)) |
| H5 | MN234000 (IC30, IC31) | R-8 and R-8M sound ROMs, 512 KB each, scrambled; not dumped | LP space `0x000000`, `0x100000` | reported |
| H6 | µPD27C8001 (IC30, IC31, IC82) | R-8 MkII sound ROMs; not dumped | LP space | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)); ICs also in the [MkII service notes](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html) |
| H7 | BU3904S | Roland FSK tape-sync modem | interrupt to the CPU | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| H8 | PCM54 (MkII) | 16-bit DAC | — | reported ([MkII service notes](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html)) |
| H10 | on-chip UART of the µPD78210 | MIDI IN and OUT, 31.25 kbaud | registers `0xFF88`–`0xFF90` ([A7](#A7)) | code |
| H11 | LCD controller (part not identified) | the display | expanded address `0xC000` ([A9](#A9)) | code |
| H9 | RAM ICs 10 and 81, op-amp IC16, program ROM IC9 (MkII) | test points named by the service notes | — | reported ([MkII service notes](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html)) |

## Memory map

From the driver (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)); the
CPU has a 20-bit address space.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `0x00000`–`0x1FFFF` | program EPROM | reported |
| A2 | `0x20000`–`0x27FFF` | battery RAM | reported |
| A3 | `0x28000`–`0x2FFFF` | second battery RAM (MkII) | reported |
| A4 | `0x70000`–`0x7001F` | LP registers: bank and loop mode, rate, volume, start, end and loop addresses, voice enable, voice select; reading `01` returns sample data, used by the CPU to read tone tables from the sound ROM | reported |
| A5 | LP space | internal ROMs at `0x000000` and `0x100000`; cards assumed at `0x080000`, `0x180000`, `0x280000` ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) marks this as unconfirmed) | reported |
| A6 | `0x18C10` in the R-8 and R-8M program | internal tone-list offsets; the list itself at `0x18CA0`. The MkII program has no tone list | reported |
| A7 | `0xFF8C`, `0xFF8E`, `0xFF88`, `0xFF90` (CPU registers) | the on-chip UART: receive buffer RXB (MIDI IN), transmit buffer TXS (MIDI OUT), mode ASIM, baud-rate generator BRGC; set to 31.25 kbaud 8N1 at `0xA82C` | code |
| A8 | `0xFE00` down | the stack, in the CPU's own RAM | code |
| A9 | `0xC000`, expanded address | the LCD controller, written a byte at a time by the text writer at `0xA79C` (strings end in `$`); the program keeps no copy of the screen | code |
| A10 | 16-bit data addresses such as `0x0046`, `0x6C4F`–`0x6C5A`, `0x6E6C` (the stored device ID), `0x79AB` (the MIDI-in ring) and `0x7AAE`–`0x7ACE` (the SysEx parser's state, address and size) | the program's variables; they fall on program bytes in a flat map, so data accesses are decoded to RAM in a way not traced (MAME has the battery RAM at `0x20000`) | code |

All A7–A10 rows are from the R-8 2.02 code; the R-8M and MkII were not read for them.

### Interrupts

From the vector table at `0x0000` of the R-8 2.02 image (code).

| ID | Vector | Handler | What it does | Tag |
|---|---|---|---|---|
| V1 | `0x00` reset | `0x0192` | start-up ([B3](https://wiki.jamtronix.com/r-8/boot-and-firmware/index.md#B3)) | code |
| V2 | `0x04` INTP0 | `0x0192` | unused here, though MAME wires the BU3904S tape-sync modem to INTP0 (reported) | code |
| V3 | `0x06` | `0xAAE2` | the sound chip's interrupt or a periodic task (MAME puts the LP on INTP1; reported) | code; role inferred |
| V4 | `0x18`, `0x24` | `0xA565`, `0xA998` | timers | code |
| V5 | `0x20` | `0xAA67` | UART receive error | code |
| V6 | `0x22` | `0xA9BE` | MIDI receive: reads RXB; with MIDI sync on, acts at once on Song Position, Song Select, Start, Continue, Stop and clock; puts every byte in the ring at `0x79AB` for the main loop | code |

## Sources

[MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) (chips, map, card format), the three
owner's manuals (sockets, specifications), the R-8 MkII service notes on
[ManualsLib](https://www.manualslib.com/manual/4053635/Roland-R-8-Mkii.html) (test points). Details in [sources.md](https://wiki.jamtronix.com/r-8/sources/index.md).
