# Yamaha TX81Z: hardware

From Yamaha's 1987 service manual ([Internet Archive](https://archive.org/details/TX-81Z_service_notes)): the chip
list, block diagram and test program. The memory map and the port wiring are from
[MAME's tx81z driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) and
[raybellis/TX81Z](https://github.com/raybellis/TX81Z); the battery RAM's contents from
[OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md). No schematic was read
closely and nothing was measured.

## I/O

All rows: documented (TX81Z owner's manual, D1; the opto-coupler from the service manual, D2), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT I/MIX | out | 1/4" jack | mono unbalanced (inferred); balancing not stated | carries both outputs mixed when OUTPUT II is not plugged |
| IO2 | OUTPUT II | out | 1/4" jack | mono, balancing not stated | |
| IO3 | PHONES | out | 1/4" jack | stereo | |
| IO4 | MIDI IN, OUT, THRU | in, out | 5-pin DIN | MIDI | IN through an opto-coupler (TLP552, IC8) |
| IO5 | CASSETTE | in, out | DIN | tape data | save and load to a cassette recorder |
| IO6 | AC | in | mains cable | 110–120 V or 220–240 V AC by model | no DC input |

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

All sound is made digitally in one Yamaha chip; only the output stages after the DAC are analogue.

```mermaid
flowchart LR
  keys([11 keys, MIDI IN, cassette]):::ext -.-> cpu["HD63B03XP, 7.16 MHz"]:::dig
  rom["64 KB ROM, two banks"]:::dig -.-> cpu
  ram["8 KB battery RAM"]:::dig -.-> cpu
  cpu -.-> lcd["16 x 2 LCD"]:::dig
  cpu -.-> opz["YM2414 (OPZ), 8 voices"]:::dig
  opz --> dac["YM3012 DAC, 2 ch"]:::conv --> amp["filters, output amps"]:::ana
  amp --> out([OUTPUT I, II, PHONES]):::ext
  cpu -.-> mout([MIDI OUT, THRU]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the YM2414, stock firmware

```mermaid
flowchart LR
  subgraph OPZ["YM2414 (OPZ)"]
    direction LR
    op["4 operators, 8 waveforms each"]:::dig --> alg["8 algorithms, feedback"]:::dig
    eg["envelopes, EG shift"]:::dig -.-> op
    lfo["two LFOs: pitch, amplitude"]:::dig -.-> op
  end
  fw["CPU program: voices, performances, micro tuning, delay, pan, chord"]:::dig -.-> eg
  fw -.-> lfo
  alg --> dac["YM3012 DAC"]:::conv
  class OPZ box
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
| K1 | Oscillators | four FM operators per voice, each with one of eight waveforms, fixed or ratio frequency | digital, YM2414 | documented |
| K2 | Voices | eight, shared among up to eight instruments in a performance | digital, YM2414 | documented |
| K3 | Envelopes | one per operator: attack, two decays, release, with EG shift | digital, YM2414 | documented |
| K4 | LFO | two in the chip, one chosen per instrument in a performance | digital, YM2414 | documented (the choice); reported (two in the chip: [ymfm](https://github.com/aaronsgiles/ymfm)) |
| K5 | Effects | delay, pan and chord, set in Utility; made by the program, not by a DSP | digital, CPU and YM2414 | documented (the effects); inferred (how) |
| K6 | Filter, drive | none | — | documented |
| K7 | Output | one stereo DAC, then two outputs and phones | converter, analogue | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | Hitachi HD63B03XP (HD6303X core), 7.15909 MHz crystal | documented (the part); reported (the clock: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| P2 | Program memory | one 64 KB ROM (IC15), seen through a 32 KB window in two banks | documented (the part); reported (the banks: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| P3 | RAM | 8 KB TC5564 (IC14), kept by a CR2032 cell; 192 bytes inside the CPU | documented (the part); reported (the cell and the CPU's RAM: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp), [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| P4 | Sound engine | YM2414 (OPZ), 8 voices of 4 operators, at 3.58 MHz; YM3012 DAC | documented (parts); reported (clock: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| P5 | Memory | 128 preset voices (banks A–D), 32 user voices (bank I), 24 performances | documented |
| P6 | Display | 16 characters × 2 lines, HD44780 controller | documented (size); reported (controller: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| P7 | MIDI port | the CPU's own serial port, clocked by a separate 500 kHz crystal | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | HD63B03XP (IC16) | CPU | registers `0x0000`–`0x001F` | documented; address reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| H2 | 64 KB ROM, 27512 type (IC15) | program, two 32 KB banks | `0x8000`–`0xFFFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| H3 | TC5564PL (IC14) | 8 KB battery RAM | `0x6000`–`0x7FFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| H4 | YM2414 (IC13) | FM operator chip; its IRQ goes to the CPU | `0x2000`–`0x2001`, mirrored to `0x3FFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| H5 | YM3012 (IC12) | two-channel DAC fed serially by the YM2414 | — | documented |
| H6 | HD44780-type | LCD controller | `0x4000` command, `0x4001` data, mirrored to `0x5FFF` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp), [raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| H7 | TLP552 (IC8) | MIDI IN opto-coupler | — | documented |
| H8 | PST518B (IC6) | reset | — | documented |
| H9 | SN74HC138 (IC11) | address decoder | — | documented |

## Memory map

From [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) and
[raybellis/TX81Z](https://github.com/raybellis/TX81Z), not checked against a schematic.

| ID | Range | Contents | Tag |
|---|---|---|---|
| A1 | `0x0000`–`0x001F` | HD6303X registers: ports 2, 5, 6, the timers, the serial port (MIDI) | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| A2 | `0x0040`–`0x00FF` | internal RAM, 192 bytes | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| A3 | `0x2000`–`0x3FFF` | YM2414, two registers mirrored | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| A4 | `0x4000`–`0x5FFF` | LCD, two registers mirrored | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| A5 | `0x6000`–`0x7FFF` | battery RAM: user voices from `0x6001`, edit buffers, performances from `0x6E45`, system, program change table, effects, micro tuning, the greeting at `0x7740` | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z), [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)) |
| A6 | `0x8000`–`0xFFFF` | one 32 KB half of the ROM, chosen by port 6 bit 3 (P63); both halves keep their own vectors and trampolines | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp), [raybellis/TX81Z](https://github.com/raybellis/TX81Z)); the trampolines reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)); in 1.6 both halves hold code, the low half also the preset banks and strings, both with the same vectors; control crosses only through one trampoline (code) |

### Port wiring

| ID | Port bits | Use | Tag |
|---|---|---|---|
| W1 | P20, P21 | cassette out, in | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| W2 | P22, P23, P24 | 500 kHz serial clock in, MIDI in, MIDI out | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| W3 | P25, P26, P27 | CURSOR, MASTER VOLUME up, down | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| W4 | P50; P51, P54–P57 | YM2414 interrupt; STORE, INC, DEC, PARAMETER keys | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |
| W5 | P60–P62; P63; P64–P67 | PLAY, EDIT, UTILITY keys; ROM bank; the four LEDs | reported ([raybellis/TX81Z](https://github.com/raybellis/TX81Z)) |

## Sources

The service manual (chips, block diagram); [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp),
[raybellis/TX81Z](https://github.com/raybellis/TX81Z) and [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/ARCHITECTURE.md)
(map, ports). Full list in [sources.md](https://wiki.jamtronix.com/tx81z/sources/index.md).
