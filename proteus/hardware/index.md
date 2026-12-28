# E-mu Proteus: hardware

No schematic was read for this page, including E-mu's Proteus/1 technical manual schematics (rev D, June
1989); the chips, clocks and addresses below come
from others who read them and the firmware: [MAME's emu68k driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)
and the hardware notes of [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md).
The sockets are from the [operation manual](https://www.manualslib.com/manual/895817/E-Mu-Proteus.html).

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | Main L, R | out | 2 × 1/4" jack | mono unbalanced each | +4 dB into 600 Ω at most, 100 Ω out (documented) |
| IO2 | Sub 1, Sub 2 | in, out | 1/4" TRS each | tip: mono send; ring: mono return summed into Main | an instrument routed to a Sub with no plug falls back to Main: the firmware reads the jacks ([A7](#A7)) |
| IO3 | MIDI In, Out, Thru | in, out | 5-pin DIN | MIDI | |
| IO4 | Power | in | mains, switching supply, no voltage selector | AC | 25 W (documented) |
| IO5 | Debug serial | in, out | not stated | serial UART on the XR board | [A9](#A9); no connector documented |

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

Digital up to six 16-bit DACs, analogue after them (reported).

```mermaid
flowchart LR
  midi([MIDI, buttons, knob]):::ext -.-> mfp["MC68901 MFP"]:::dig -.-> cpu["68000, 10 MHz"]:::dig
  eprom["2 x 64 KB program EPROMs"]:::dig -.-> cpu
  cpu -.-> lcd["2 x 16 LCD"]:::dig
  cpu -.-> snd["E-mu sound chip, 32 voices"]:::dig
  rom["4 MB sample ROM per sound set"]:::dig --> snd
  snd --> dac["6 x PCM56P DAC"]:::conv --> flt["3-pole filters"]:::ana --> out([Main, Sub 1, Sub 2]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the sound chip, stock firmware

The chip plays and interpolates samples; envelopes, LFOs and modulation are in the 68000 program, which writes a level
target and rate per voice (reported: [MAME proteus_snd](https://github.com/mamedev/mame/blob/master/src/mame/emusys/proteus_snd.cpp)).

```mermaid
flowchart LR
  subgraph CHIP["sound chip, per voice"]
    direction LR
    a["address and loop counter"]:::dig --> i["7-point interpolation, filter kernel by tone"]:::dig --> e["level slewed to a target"]:::dig --> p["output pair, pan"]:::dig
  end
  rom["sample ROM"]:::dig --> a
  cpu["68000: envelopes, LFOs, modulation"]:::dig -.-> a
  cpu -.-> e
  p --> dac["DACs"]:::conv
  class CHIP box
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
| K1 | Voices | 32, each a sample player with its own address, loop and pitch increment (18-bit signed, 12 fraction bits; negated for reverse) | digital, sound chip | reported ([MAME proteus_snd](https://github.com/mamedev/mame/blob/master/src/mame/emusys/proteus_snd.cpp)) |
| K2 | Interpolation | 7 points with a stored impulse response, as in [US 5,111,727](https://patents.google.com/patent/US5111727A/en); a "tone" value 0–5 chooses a darker kernel for some instruments and for upward transposition | digital, sound chip | reported ([MAME proteus_snd](https://github.com/mamedev/mame/blob/master/src/mame/emusys/proteus_snd.cpp)); tones 1–5 inferred there |
| K3 | Envelopes, LFOs | in the 68000 program; the chip slews each voice's level toward the target it is given | digital | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| K4 | Filters | none (no resonant filter); only the interpolation kernel shapes tone | — | documented (no filter parameter); reported (the kernel) |
| K5 | Effects | none; the Sub jacks are send and return points | — | documented |
| K6 | Outputs | six PCM56P DACs, one per output, fed serially; 3-pole Chebyshev reconstruction filters | converter, analogue | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/tree/main/cores/proteus), from the schematics) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Motorola 68000 (MC68000P10), 10 MHz from a 40 MHz crystal | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P2 | Program memory | 128 KB, two 27C512 EPROMs (even and odd bytes) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P3 | RAM | 16 KB at `0xFFC000` on the base unit; the XR has more at `0xFF0000` (size not verified) | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| P4 | Sound engine | custom chip, 32 voices, 39,062.5 Hz (10 MHz / 256), 16-bit linear samples | documented (39 kHz, 16-bit, 32 channels); reported (the exact rate) |
| P5 | Sample ROM | 4 MB a sound set: eight 512 KB mask ROMs, word-interleaved four ways | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P6 | Presets | 64 user + 128 factory (192); the XR 256 user (384 in all) | documented; reported ([Wikipedia](https://en.wikipedia.org/wiki/E-mu_Proteus)) |
| P7 | Display | 2 lines of 16 characters, HD44780-type controller | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P8 | Size, weight | 1U, 19" × 8.5" deep, about 2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC68000P10 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| H2 | 2 × 27C512 | program EPROMs; on the XR at IC37 (odd bytes) and IC38 (even bytes) | `0x000000`–`0x01FFFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| H3 | MC68901 MFP | MIDI serial, button inputs, timers (one measures the volume knob) | `0x900001`–`0x90002F`, odd bytes | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| H4 | E-mu sound chip (one of the board's LSI parts) | 32 voices, 32 bytes of registers each | `0x800000`–`0x8003FF` | reported ([MAME proteus_snd](https://github.com/mamedev/mame/blob/master/src/mame/emusys/proteus_snd.cpp)) |
| H5 | LSI #2 (IC367) | clock maker: 20, 10 and 2.5 MHz and 500 kHz from 40 MHz; serial data to the DACs | — | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/tree/main/cores/proteus), from the schematics) |
| H6 | 8 × 512 KB mask ROMs (IP382–IP385, IP402–IP405 on the Proteus/1) | samples | sound chip's bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| H7 | HD44780-type | LCD controller | `0x700001` / `0x700003` | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| H8 | 6 × PCM56P | 16-bit DACs | — | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/tree/main/cores/proteus)) |
| H9 | 2 × CXK5864 (expected), DS1210 and a battery | SRAM and its battery switch | `0xFFC000`– | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), as a to-do note) |

## Memory map

Proteus/1 XR, firmware 2.00, from [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)
and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), not checked against the schematic here.
MAME's base `proteus1` set uses an older, different map (LCD at `0x600080`, MFP at `0x600100`) that is not verified.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x01FFFF` | program EPROMs; reset vector stack `0xFFFFFE`, start `0x494A` (2.00), `0x4B78` (2.30), `0x5092` (Proteus/1 2.05) | reported |
| A2 | `0x400001` | a latch written `0x0D` on every main-loop pass (perhaps a watchdog) | reported; the role unknown |
| A3 | `0x500009 + 2 × voice` | per-voice output pair and pan | reported |
| A4 | `0x700001`, `0x700003` | LCD command, data | reported |
| A5 | `0x800000`–`0x8003FF` | sound chip, voice n at `+ n × 0x20` | reported |
| A6 | `0x900001`–`0x90002F` | MFP (odd addresses) | reported |
| A7 | `0xA00000`; `0xC00001` | volume-knob strobe (a pulse timed by the MFP); Sub output jack sense | reported |
| A8 | `0xB00001` | LED latch, active low: MASTER, EDIT, ENTER, MIDI | reported |
| A9 | `0xD00001`, `0xD00003` | debug serial status, data | reported |
| A10 | `0xFF0000`–`0xFFFFFF` | RAM; the base unit's 16 KB at `0xFFC000`; the firmware probes `0xFF0000` to find an XR | reported |

## Sources

Others' reading of the schematics and firmware, cited row by row; the operation manual for the sockets. Full list in
[sources.md](https://wiki.jamtronix.com/proteus/sources/index.md).
