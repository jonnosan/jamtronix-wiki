# E-mu Procussion: hardware

No service manual or schematic was used. Connectors and specifications are from E-mu's
[operation manual](https://manualshive.com/en/manual/emu/procussion/2405024); chips, clocks and addresses from
[MAME's emu68k driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), which defines the
Procussion's set on the Proteus/1 XR's machine, marked not working (reported). Where that machine and the Procussion's board might differ is not
known; see the [Proteus hardware page](https://wiki.jamtronix.com/proteus/hardware/index.md) for the XR board itself.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MAIN L, R | out | 1/4" jacks | two outputs, a stereo pair, +4 dB into 600 Ω, 100 Ω source; balanced or not is not stated | documented |
| IO2 | SUB 1 L, R; SUB 2 L, R | out and in | 1/4" TRS jacks | submix outputs on the tip; the ring is a return into the main mix, so each jack is an insert point (send/return) | documented |
| IO3 | MIDI IN, OUT, THRU | in; out | 5-pin DIN | MIDI | documented |
| IO4 | POWER | in | mains cord | an internal supply that switches itself between 110 and 220 V; 25 W | documented |

There is no headphone jack in the manual's specifications (documented: none listed).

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

Digital up to the DACs, analogue after them. Chips as on the Proteus/1 XR machine (reported).

```mermaid
flowchart LR
  midi([MIDI in, panel]):::ext -.-> mfp["MC68901 MFP: MIDI, timers, buttons"]:::dig -.-> cpu["MC68000, 10 MHz; 2 EPROMs"]:::dig
  cpu -.-> lcd["2×16 LCD"]:::dig
  cpu -.-> snd["E-mu Proteus sound chip, 32 voices"]:::dig
  rom["4 MB sample ROM"]:::dig --> snd
  snd --> dac["DACs, 39 kHz"]:::conv --> out([main, sub 1, sub 2]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 68000 and sound chip, stock firmware

```mermaid
flowchart LR
  note([MIDI note on a channel]):::ext -.-> kit["kit: 24 zones by key range"]:::dig -.-> stack["stack: up to 4 layers, LFO, switching"]:::dig
  stack --> layer["layer: instrument, tune, envelopes, reverse, delay"]:::dig --> sub["zone submix, pan, volume"]:::dig --> outs["main or a sub pair"]:::conv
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
| K1 | Voices | 32, from 16-bit linear samples played at 39 kHz | digital, the sound chip | documented; the chip reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| K2 | Kits | 24 zones each, a stack per zone; up to 8 sounds on one key | firmware | documented |
| K3 | Stacks | up to four layers (instruments or waveforms), an LFO, cross-switching by velocity or controller | firmware | documented |
| K4 | Outputs | three stereo pairs, with insert returns on the subs | analogue | documented |
| K5 | Effects | none | — | documented (none listed) |
| K6 | Filter | none | — | documented (none listed) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | MC68000P10 at 10 MHz (40 MHz crystal ÷ 4) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P2 | Program memory | two 64 KB EPROMs, 128 KB at `0x000000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P3 | RAM | at `0xFF0000`, battery-backed in MAME's model; size and chips unverified there | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P4 | Sound | the Proteus sound chip at 20 MHz, 32 voices; 4 MB of 16-bit samples (the Emulator III library) | documented (sound); reported, the chip ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| P5 | Audio | six outputs; S/N and dynamic range over 90 dB; 20 Hz–18 kHz | documented |
| P6 | Display | 2 × 16 characters (HD44780-type controller in MAME) | documented (two lines); reported (the controller) |
| P7 | Size | 1U, 19", 8.5" deep, 2 kg | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | MC68000P10 | CPU | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| H2 | two program EPROMs (MAME's labels ip516a and ip517a) | program, even and odd bytes | `0x000000`–`0x01FFFF` | reported |
| H3 | MC68901 MFP in MAME's model; E-mu's MFP-like I/O chip | MIDI serial, timers, interrupts, the volume knob's pulse, the panel | `0x900000`–`0x90002F` | reported; code (`0x900001` read at reset) |
| H4 | E-mu Proteus/1 sound chip | 32 voices, registers | `0x800000`–`0x8003FF` | reported |
| H5 | LCD controller | 2 × 16 display | `0x700000`–`0x700003` | reported |
| H6 | 6850 ACIA | factory debug serial on the XR machine | `0xD00000`–`0xD00003` | reported; on the Procussion not known |

## Memory map

From [MAME's](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) Proteus/1 XR map, which its
procuss set uses unchanged (reported). Not checked against a Procussion board.

| ID | Address range | Contents | Tag |
|---|---|---|---|
| A1 | `0x000000`–`0x01FFFF` | program EPROMs | reported |
| A2 | `0x400001` | a latch written on every pass of the main loop; use unknown | reported |
| A3 | `0x500008`–`0x500047` | per-voice output and pan bytes | reported |
| A4 | `0x700000`–`0x700003` | LCD | reported |
| A5 | `0x800000`–`0x8003FF` | sound chip | reported |
| A6 | `0x900000`–`0x90002F` | MFP | reported |
| A7 | `0xA00000` | volume knob: a read fires a one-shot that the MFP times | reported |
| A8 | `0xC00001` | output-jack sense | reported |
| A9 | `0xD00000`–`0xD00003` | debug serial | reported |
| A10 | `0xFF0000`–`0xFFFFFF` | RAM | reported |

## Sources

E-mu's operation manual and MAME's driver. Full list in [sources.md](https://wiki.jamtronix.com/procussion/sources/index.md).
