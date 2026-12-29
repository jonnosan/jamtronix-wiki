# Future Retro Zillion: hardware

## I/O

All rows: documented (Zillion owner's manual, D1), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI IN | in | DIN | MIDI | clock and notes |
| IO2 | MIDI THRU | thru | DIN | MIDI | |
| IO3 | MIDI OUT | out | DIN | MIDI | notes, optionally clock |
| IO4 | 9 V DC | in | DC barrel (9 V) | power | centre positive, 45 mA; never an AC adaptor |

No USB, CV, gate or audio sockets.

## Block diagrams

```mermaid
flowchart TB
  k1["digital"]:::dig
  k2["analogue"]:::ana
  k3["converter"]:::conv
  k4(["socket or control"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

It makes no sound: these show its data paths. Solid arrows carry data, dotted arrows control.

### Physical: chips and sockets

All digital. Only the socketed processor at U2 (an ATmega) is known; how the sockets and panel connect to it is inferred, including a THRU that copies MIDI IN.

```mermaid
flowchart LR
  mi(["MIDI IN"]):::ext --> u2["ATmega at U2"]:::dig --> mo(["MIDI OUT"]):::ext
  mi --> th(["MIDI THRU"]):::ext
  pan(["touch pad, soft keys, + and -"]):::ext -.-> u2
  u2 -.-> d["2-line display, tempo LED"]:::dig
  u2 <--> nv["non-volatile memory, part not known"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside U2, stock firmware

As the owner's manual describes it; the firmware has not been read.

```mermaid
flowchart LR
  clk["clock: tempo or MIDI, swing"]:::dig --> cnt["counters, loop, direction"]:::dig --> src["sources: melody, rhythm, velocity"]:::dig --> note["scale, transpose"]:::dig --> out(["MIDI OUT"]):::ext
  cnt --> th["theme sources, parity"]:::dig --> sr["32-bit shift register"]:::dig --> src
  sr --> th
  mi(["MIDI IN notes"]):::ext --> note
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
| BB1 | Sound source | none: it sends notes to other instruments | — | documented |
| BB2 | Sequence generator | counters and a 32-bit shift register, fed back through parity logic; nothing is stored as a pattern | digital, U2 | documented |
| BB3 | Notes | scale, octave bit and transpose turn source bits into a pitch; a 4-bit velocity; gate type and density shape the rhythm | digital, U2 | documented |
| BB4 | Clock | own tempo, or MIDI clock with Start and Stop | digital, U2 | documented |
| BB5 | Filters, envelopes, effects | none | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | Controls | four soft keys under a 2-line display, + and − keys, a circular touch pad (modes when no soft key is held; fast value changes while one is held), one tempo LED | documented |
| H2 | I/O | DIN MIDI IN, THRU, OUT; no USB, CV, gate or audio | documented |
| H3 | Power | 9 V DC, centre positive, 45 mA; a slide power switch | documented |
| H4 | Processor | a socketed, pre-programmed 28-pin narrow DIP at U2 that holds the firmware: an ATmega, by continuity between its power pins; exact part not read; 16.00 MHz resonator (XTL1) | measured 24 Dec 2026 |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | ATmega, 28-pin, part number not read (label "zillion OS 1.02") | processor with the firmware | — | measured 24 Dec 2026 |

No published teardown, schematic or board photo was found. A read of the chip should start with its signature and lock
bits, and never a chip erase: it may be the only copy of the firmware (inferred).

## Memory map

Not known: no firmware has been read and no schematic is published.

## Sources

The owner's manual and the chip installation instructions (details in [sources.md](https://wiki.jamtronix.com/zillion/sources/index.md)). No schematic.
