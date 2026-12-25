# Alesis QuadraVerb Plus: hardware

No schematic or service manual was available. Everything here was read off line from the Plus OS EPROM,
after undoing the reversed address lines of the dumps.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | INPUT LEFT | in | 1/4" | mono (balanced/unbalanced not stated) | 1 MΩ stereo |
| IO2 | INPUT RIGHT | in | 1/4" | mono (balanced/unbalanced not stated) | Use for mono (500 kΩ) |
| IO3 | OUTPUT LEFT | out | 1/4" | mono (balanced/unbalanced not stated) | |
| IO4 | OUTPUT RIGHT | out | 1/4" | mono (balanced/unbalanced not stated) | Use for mono |
| IO5 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO6 | MIDI THRU/OUT | out, thru | 5-pin DIN | MIDI | One jack for both |
| IO7 | BYPASS | in | not stated | footswitch | |
| IO8 | PROGRAM ADVANCE | in | not stated | footswitch (momentary) | |
| IO9 | POWER | in | not stated | 9 V AC power | External adapter |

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

The effects are digital. The board has not been seen: the converters and the analogue stages are taken from the manual's specification, and their parts are unknown. That the delay memory is separate from the effects chip is inferred.

```mermaid
flowchart LR
  i([INPUT L, R]):::ext --> pre["input stage"]:::ana --> ad["A/D, 16-bit"]:::conv --> fx["Alesis effects chip"]:::dig
  fx <--> mem["delay memory"]:::dig
  fx --> da["D/A, 16-bit"]:::conv --> out["output stage"]:::ana --> o([OUTPUT L, R]):::ext
  ctl([MIDI, buttons, footswitches]):::ext -.-> cpu["CPU, 8051 family"]:::dig
  rom["program EPROM, 64 KB"]:::dig -.-> cpu
  ram["battery RAM, 32 KB"]:::dig -.-> cpu
  cpu -.->|"384-byte table, single values"| fx
  cpu -.-> lv["effects level latch, 5 bits"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the effects chip, stock firmware

One of eight configurations at a time; loading one copies its table into the chip. How the chip works inside is not known.

```mermaid
flowchart LR
  in["input"]:::dig --> c1["1: 3-band EQ, pitch, delay, reverb"]:::dig --> mix["mix with the direct signal"]:::dig
  in --> c2["2: Lezlie, delay, reverb"]:::dig --> mix
  in --> c3["3: 11-band graphic EQ, delay"]:::dig --> mix
  in --> c4["4: 5-band EQ, pitch, delay or 8 taps"]:::dig --> mix
  in --> c5["5: 3-band EQ, chorus, larger reverb"]:::dig --> mix
  in --> c6["6: ring modulator, delay, reverb"]:::dig --> mix
  in --> c7["7: 5 resonators, delay, reverb"]:::dig --> mix
  in --> c8["8: sampler, 1.55 s"]:::dig --> so["sampling output"]:::dig
  n["MIDI notes"]:::dig -.->|"pitch"| c7 & c8
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

**Configuration 8, the sampler**: the unit's only sound source. It holds one recording.

```mermaid
flowchart LR
  in["input"]:::dig -->|"record"| m["sample, up to 1.55 s"]:::dig --> p["playback: start, length, loop, pitch"]:::dig --> o["output"]:::dig
  t["trigger: input level, front panel or MIDI note"]:::dig -.-> p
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
| K1 | Sound source | a sample recorded from the input (configuration 8), lost with another configuration or at power-off | digital, effects chip and its memory | documented; inferred (the loss) |
| K2 | Resonators | five, tuned by held MIDI notes | digital, effects chip | documented; code |
| K3 | EQ | 3 or 5 parametric bands, or 11 graphic bands | digital, effects chip | documented |
| K4 | Pitch, chorus, Lezlie, ring modulator | one of them, set by the configuration | digital, effects chip | documented |
| K5 | Delay | mono, stereo or ping-pong; up to 1.5 s; eight taps in configuration 4 | digital, effects chip | documented |
| K6 | Reverb | larger in configuration 5, where fewer effects share the chip | digital, effects chip | documented |
| K7 | Modulation | LFOs and MIDI sources | digital; CPU or effects chip, not traced | documented |
| K8 | Conversion | 16-bit linear | converter | documented; the parts unknown |
| K9 | Effects level | a five-bit latch written by the CPU at `0x0600`; what it drives has not been traced | latch | code |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | an 8051-family MCU (Intel MCS-51) using 128 bytes of internal RAM; 12 MHz, from the serial port's divider for 31,250 baud | code; inferred (clock) |
| H2 | Program memory | a 64 KB EPROM (27C512) as the whole code space; reset at `0x0000` is `LJMP 0x00E0` | code |
| H3 | Texts | the display texts are plain ASCII in the EPROM | code |
| H4 | Sound engine | the effects chip is a block of about 386 registers at external `0x0000`–`0x0181`; the MCU copies a 384-byte table per configuration into it and then updates single values | code; inferred (the chip's identity) |
| H5 | MIDI I/O | MIDI on the serial port; interrupt `0x0023`, 4 KB receive buffer, 256-byte transmit buffer | code |

## Chips

| ID | Part | Role | Address / bus | Tag |
|---|---|---|---|---|
| C1 | 27C512 EPROM | the Plus OS: the whole 8051 code space, socketed | 8051 code space `0x0000`–`0xFFFF` | code; inferred (socketed) |
| C2 | Intel MCS-51 (8051/8031-class) MCU | runs the OS; MIDI on its serial port; drives the DSP and the display | — | code |
| C3 | Alesis effects chip | the effects engine | external `0x0000`–`0x0181` | code |
| C4 | 32 KB static RAM with battery | programs, settings, edit buffer, MIDI buffers | external `0x8000`–`0xFFFF` | code (size from the diagnostics' RAM test); inferred (battery) |
| C5 | 2 × 16 character LCD | display | external `0x0200` command, `0x0201` data | documented; code |

## Memory map

The 8051 has two separate address spaces: the 64 KB code space (the EPROM) and the external data space (effects chip, display, latches
and RAM). Addresses are for 2.03 with the address lines in the right order.

| ID | Space | Address | Contents | Tag |
|---|---|---|---|---|
| A1 | code | `0x0000` | reset → `0x00E0` | code |
| A2 | code | `0x0023` | serial interrupt | code |
| A3 | code | `0x03C9` | button scan | code |
| A4 | code | `0x35E1` | page table by configuration | code |
| A5 | code | `0xB91E` | MIDI dispatcher; Note On at `0xB9B8`, SysEx at `0xBC34` | code |
| A6 | code | `0xC0EF` | diagnostics | code |
| A7 | code | `0xD021` | resonator pitch table (61 × 2 bytes; [midi-undocumented.md](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md) N4) | code |
| A8 | code | `0xD2FE`–`0xFFFD` | 90 factory programs; checksum at `0xFFFE` | code |
| A9 | external | `0x0000`–`0x0181` | effects chip | code |
| A10 | external | `0x0200`, `0x0201` | LCD command, data | code |
| A11 | external | `0x0400`, `0x0600`, `0x0800` | output latches: LEDs; effects level in the low five bits of `0x0600` | code |
| A12 | external | `0x8100`, `0xA000`–`0xAFFF` | MIDI transmit buffer, receive buffer | code |
| A13 | external | `0x8300`–`0x837F`, `0x8380`–`0x83A7` | edit buffer; the eight taps | code |
| A14 | external | `0x83B2`, `0x83C0`, `0x83C2` | current program, section, page | code |
| A15 | external | `0x83E0`–`0x83FF` | display text | code |
| A16 | external | `0x8500`–`0x8589` | MIDI settings and program table | code |
| A17 | external | `0x8900` | edits kept during compare | code |
| A18 | external | `0xCE00`–`0xFFFF` | the 100 programs | code |

The resonator pitch table at `0xD021` is described in [midi-undocumented.md](https://wiki.jamtronix.com/quadraverb/midi-undocumented/index.md) (N4).

## Sources

No schematic or service manual. The firmware build and the manuals used are in [sources.md](https://wiki.jamtronix.com/quadraverb/sources/index.md).
