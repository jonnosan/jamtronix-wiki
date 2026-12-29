# Roland TR-606: hardware

The CPU identity, clock and SRAMs are **documented** by the [TR-606 Service Notes](https://archive.org/details/synthmanual-roland-tr-606-service-notes) and **reported** by
[MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp); the instrument count and capacity are **documented** in the owner's manual; the
port map and the bit uses are **documented** by the service notes' µPD650C functional description and main-board
schematic, and match how the ROM drives each port. See [sources.md](https://wiki.jamtronix.com/tr-606/sources/index.md).

## I/O

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | OUTPUT | out | 1/4" TS | mono unbalanced | summed mix of the voices; 1 kΩ |
| IO2 | HEADPHONE | out | 1/4" TRS | stereo (unbalanced/balanced not stated) | follows VOLUME and the mix knobs |
| IO3 | TRIGGER OUT (HT) | out | 3.5 mm mini jack | trigger, 20 ms pulse | +14 V in the specifications, +15 V in the text |
| IO4 | TRIGGER OUT (LT) | out | 3.5 mm mini jack | trigger, 20 ms pulse | as IO3 |
| IO5 | SYNC | in, out | 5-pin DIN | DIN sync: run/stop, clock, tap | direction set by the INPUT/OUTPUT switch |
| IO6 | RUN/STOP | in | 1/4" jack | footswitch (run/stop) | Roland DP-2 |
| IO7 | DC 9V | in | DC barrel (9 V) | power | polarity not stated; 4 batteries otherwise |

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

The CPU and its two RAMs are digital; every sound is made by analogue circuits, fired by the CPU. The voice circuits are drawn from the labels of the service notes' block diagram, not traced part by part.

```mermaid
flowchart LR
  panel(["switches, step keys"]):::ext -.-> cpu
  sync(["SYNC, footswitch"]):::ext -.-> cpu
  cpu["CPU, uPD650C"]:::dig
  ram["pattern RAM, 2 x uPD444C"]:::dig <-.-> cpu
  cpu -.->|"instrument bits, common trigger"| drm & met
  cpu -.-> to(["Trigger outs"]):::ext
  drm["bass drum, snare, toms: resonant circuits"]:::ana --> mix["level knobs, mixer"]:::ana
  noise["white noise"]:::ana --> drm
  osc["square oscillators, Schmitt triggers"]:::ana --> met["cymbal and hats: filters, amplifiers"]:::ana --> mix
  mix --> out(["Output"]):::ext
  mix --> amp["headphone amplifier"]:::ana --> hp(["Headphone"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

The CPU makes no sound: it chooses which voices the common trigger fires.

```mermaid
flowchart LR
  subgraph CPU["uPD650C, mask ROM program"]
    direction LR
    clk["tempo clock, from oscillator or SYNC"]:::dig -.-> seq["step counter, patterns, tracks"]:::dig
    key["panel scan"]:::dig -.-> seq
    seq -.-> bits["instrument and accent bits"]:::dig
    seq -.-> trg["common trigger, in the interrupt"]:::dig
  end
  bits -.-> v["voice circuits"]:::ana
  trg -.-> v
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

The program is in mask ROM, so a modified one means a replacement CPU: [bjornlustic/SuperOS-606](https://github.com/bjornlustic/SuperOS-606),
[sunflowr/recpu](https://github.com/sunflowr/recpu) and [Tubbutec's TR-6oh6](https://tubbutec.de/tr-6oh6/) each put new firmware in the CPU's
place (reported). None changes the stock program itself.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BL1 | Bass drum, snare, toms | resonant circuits struck by the trigger; noise added where the voice needs it | analogue | inferred (from the service notes' block diagram labels) |
| BL2 | Cymbal and hats | a mix of square waves from Schmitt-trigger oscillators, filtered, then shaped by a gate or amplifier | analogue | documented (service notes block diagram); the exact order of stages inferred |
| BL3 | Accent | one accent for the whole step, set by the ACCENT knob | analogue, gated by the CPU | documented |
| BL4 | Sequencer and triggering | the CPU puts the instrument bits on its ports and pulses one common trigger | digital, CPU | code; documented |
| BL5 | LFO, effects, drive | none | — | documented |
| BL6 | Conversion | none: no samples and no converter | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NEC **µPD650C-128**: a 4-bit µCOM-43 family microcontroller, CMOS, with 2 KB internal mask ROM, 96 × 4 internal RAM and nine I/O ports A–I; no address bus | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)); documented |
| H2 | Program memory | mask ROM inside the CPU, rated 2,000 × 8 bits; the image is 2,048 bytes | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H3 | CPU RAM | 96 × 4 bits, inside the CPU | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H4 | CPU clock | an LC oscillator (TI S74230); the service notes give the **CPU clock rate as 2.2 µs** per clock (MAME runs the core at 454,545 Hz, ~2.2 µs) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H5 | Scan / tempo tick | an **external interrupt** drives the whole panel scan, sync read and trigger service; the service notes give its period as **1.8 ms** (MAME's `irq_clock` is 1,800 µs). The TEMPO CLOCK is **~8 ms at maximum tempo** | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| H6 | Pattern / song memory | 2 × NEC **µPD444C** 1K × 4 static CMOS SRAM = **2,048 nibbles**, battery-backed; a flashing RUN LED warns of a low memory battery | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)); documented |
| H7 | Sound engine | all analogue: 7 voices — **BD, SD, Low Tom, High Tom, Cymbal, Open HH, Closed HH** — plus a shared **Accent**; up to 8 simultaneous triggers (7 + accent). No PCM | documented |
| H8 | Capacity | **32 patterns** (two groups of 16) and **8 tracks**, each of 64 bars, and a track can run on into the following tracks' memory, up to 256 bars; track 8 alone holds 256 ([T13](https://wiki.jamtronix.com/tr-606/menu-map/index.md#T13)). Held in the battery-backed RAM. No built-in backup or restore | documented |
| H9 | I/O | DIN SYNC in/out (a rear master/slave switch), two trigger outputs (HT and LT; +14 V in the specifications, +15 V in the text) and a pedal start. **No MIDI, no CV/gate, no cassette interface** | documented; code (no such routine) |

## Chips

The CPU has **no address bus**: everything, the SRAM included, hangs off its ports, so the "ports" column stands
in for an address/data bus.

| ID | Ref | Part | Role | Ports | Tag |
|---|---|---|---|---|---|
| C1 | IC4 | NEC µPD650C-128 | the CPU: panel scan, pattern and song memory, instrument data, the common trigger | — | documented (service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| C2 | IC7, IC8 | 2 × µPD444C, 1K × 4 static CMOS | pattern and song memory, battery-backed (2,048 nibbles) | data PC; address PD, PF, PE0–1; select PE2–3 | documented (service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| C3 | — | LC oscillator (TI S74230) | the CPU clock | — | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |
| C4 | — | external interrupt oscillator (HD14584B) | the 1.8 ms scan/tempo tick on the CPU's interrupt input | INT | documented (service notes); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp)) |

## Memory map

The ports are the whole memory and I/O map. **The port assignments in this section are documented** by the TR-606
Service Notes (the µPD650C functional description lists each port's function and the main-board schematic shows IC4
driving IC7/IC8), and they match how the ROM drives each port. The service notes' port functions: PA/PB = inputs
from the STEP / RHYTHM-SELECT switches (PA also the STATUS group when the gate is open); PC = RAM data in/out;
PD = memory addresses; PE and PF = memory addresses **and** INSTRUMENT DATA, PE2–3 also the chip select; PG = the
step-LED drive; PH = scan outputs / the STATUS gate; PI = Memory /WE, Memory /CE and the Trigger Pulse (INSTRUMENT)
output.

### Ports

| ID | Port | Dir | Use | Tag |
|---|---|---|---|---|
| P1 | H | out | panel scan columns, one of four driven low; **all high = the status gate opens** and the sync lines appear on port A | documented (service notes); code |
| P2 | A | in | with PH all high: the four STATUS / sync lines; with a column driven: that column's switch/encoder nibble → RAM `$04`–`$07` | documented (service notes); code |
| P3 | B | in | the step / pattern key returns of the driven column → RAM `$00`–`$03`; **bit 0 at reset = the factory-loader request**, and bit 0 also carries the loader's strobe | documented (service notes); code (`$0F7`, loader) |
| P4 | C | I/O | external SRAM data nibble | documented (service notes); code |
| P5 | D | out | RAM A0–A3 (the pattern number) | documented (service notes); code |
| P6 | E | out | RAM A8, A9 (bits 0, 1) and the chip select (bits 2, 3), time-shared with INSTRUMENT DATA (CH, OH, CY, HT) | documented (service notes); code |
| P7 | F | out | RAM A4–A7 (the step number), time-shared with INSTRUMENT DATA (voice slots LT, SD, BD, AC) | documented (service notes); code |
| P8 | G | out | the 16 step LEDs, four rows sourced from RAM `$0C`–`$0F`, held until the next interrupt | documented (service notes); code |
| P9 | I | out | Memory /WE (bit 0), Memory /CE (bit 1), **the Trigger Pulse / common analog voice trigger (bit 2)** | documented (service notes); code (the interrupt) |

### Status lines on port A

With no column driven (PH all high, the status gate open), port A carries the STATUS / sync lines. The service
notes document the rear SYNC jack as **pin 1 RUN/STOP, pin 2 GND, pin 3 TEMPO CLOCK, pin 4 TAP**, and the STATUS
group on port A as bit 0 = START/STOP, bit 3 = TEMPO CLOCK, bit 1 = TAP. There is **no RESET line** on the 606
(unlike the 808). Port-A bit 2 is wired to DIN pin 5, but the sequencer ignores it. The CPU's use of each bit matches the code.

| ID | PA bit | Use | Tag |
|---|---|---|---|
| A1 | 0 | **START/STOP** (SYNC pin 1 RUN/STOP), read as a level (stored in RAM `$0B` bit 0, tested at `$28C`, `$32C`, `$751`, `$7A6`); no edge needed | documented; code |
| A2 | 1 | **TAP** (SYNC pin 4; panel SW24 — the 606 does have a TAP button); an edge sets flag F1 | documented; code |
| A3 | 2 | wired to DIN SYNC **pin 5** through Q7; the sequencer never tests it, so a signal there does nothing. The factory loader reads it as data bit 2 | documented; code |
| A4 | 3 | the **TEMPO CLOCK** (SYNC pin 3): each rising edge sets flag F0 and advances the step counter. Both the internal tempo oscillator and DIN-sync-in reach the CPU on this one line | documented; code |

### External SRAM (the two µPD444C, 2,048 nibbles)

Addressed by chip-enable (PE bits 2–3) plus A9–A0, one nibble per cell. A pattern cell is addressed from `$22` (pattern,
port D) and `$21` (step, port F); a track cell from `$1A` (port F), `$1B` (port D) and `$1C` (port E, its top two bits
forced high), driven out by `sub_624`. A read is `sub_004` (strobe PI1, read PC); a write is `sub_00C` + `sub_00E` (data to
PC, pulse PI0 / PI1). What the cells hold is in [file-formats.md](https://wiki.jamtronix.com/tr-606/file-formats/index.md) (documented; code).

### CPU internal RAM (96 × 4)

Read from the code, and seen in use when running the program in a model of the board.

| ID | Cells | Use | Tag |
|---|---|---|---|
| N1 | `$00`–`$03` | the scanned key columns | code |
| N2 | `$04`–`$07` | the scanned switches: `$04` MODE (bit 0 = a WRITE position, bit 1 = a TRACK position), `$05` SCALE, `$06` TRACK/INSTRUMENT, `$07` CLEAR/RESET (bit 0), FUNCTION (bit 1), PATTERN GROUP (bit 2) | documented; code |
| N3 | `$08` | LED mask of the chosen pattern or chain | code |
| N4 | `$09` | the resting value of port E: bit 0 = pattern group, bits 2–3 = chip select (init 12) | code |
| N5 | `$0A` | edge-flag byte | code |
| N6 | `$0B` | the STATUS-line snapshot (bit 0 = START/STOP level: the unit is running) | code |
| N7 | `$0C`–`$0F` | the four LED rows | code |
| N8 | `$12`, `$13` | the chosen pattern, and how many more are chained after it | code |
| N9 | `$17` | the interrupt scan-slot counter (init 6) | code |
| N10 | `$19` | the per-column key-capture arm (a one-shot request latch) | code |
| N11 | `$1A`, `$1B`, `$1C` | the address of the current bar in track memory | code |
| N12 | `$20`, `$21`, `$22` | clocks within the step, counted against the scale value `$10`; the step, against the last step `$11`; the pattern playing | code |
| N13 | `$2A` | the track, 0–7, loaded from the TRACK/INSTRUMENT switch (`$06`) | code |
| N14 | F0–F2 | F0 tempo-clock level, F1 second-line edge / loader-mode flag, F2 the pending-trigger request | code |

Timer constants (`STM`): `$80` = 1 (reset), `$81` = 2 (trigger width), `$88` = 9 (step interval), `$A8` = 41 (a
delay loop) (code).

### Interrupt (the whole panel / sync / trigger service)

Every ~1.8 ms (`$03C`), the CPU: saves context (`XHR` / `XLS` / `XAZ`); if flag F2 is set, raises the common
trigger on PI2 and starts a width timer (`STM $81` = 2 units); opens the status gate (PH = 15) and reads port A;
edge-detects the tempo clock (PA bit 3 → F0) and a second line (PA bit 1 → F1) against the status snapshot `$0B`;
then dispatches with `JPA` on the scan-slot counter `$17`, running **one of four scan columns** (slot sequence
6 → 14 → 12 → 13, a full panel every ~7.2 ms): it drives one column low on port H, puts an LED-row nibble on port
G, reads the step keys on port B into `$00`–`$03` (gated by the per-column arm `$19`), and reads a switch/encoder
nibble on port A into `$04`–`$07`. It ends the trigger pulse later in the same interrupt (`$0D2`–`$0D8`: wait the
timer, drop PI2, clear F2) and returns `EI; RT` (code).

So the status lines are read every ~1.8 ms and each column every ~7.2 ms; the column stays driven after the return
until the next interrupt (code; inferred).

### Instrument triggering

The step engine requests a hit with `SFB 2` (`$320` / `$376`) and busy-waits on `FBF 2` until the next interrupt
emits the common-trigger pulse on PI2, so **the trigger is raised inside the ~1.8 ms interrupt**. This differs from
the TR-808, which pulses its common trigger from the main loop; it ties every 606 hit to the scan grid (code; see
[midi-undocumented.md](https://wiki.jamtronix.com/tr-606/midi-undocumented/index.md)).

## Sources

[MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) for the CPU,
clock, SRAM identity and the ROM hashes; the TR-606 Service Notes for the port map, the STATUS / SYNC inputs, the
clock/interrupt timings and the INSTRUMENT-DATA layout; the owner's manual for the voices, accent, capacity and the
sync switch. No 606 unit was examined. See [sources.md](https://wiki.jamtronix.com/tr-606/sources/index.md).

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Does a real unit behave as the program does in the board model? | a unit |
