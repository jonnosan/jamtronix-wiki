# Roland TR-808: hardware

OM / SN page references are to the owner's manual and the service notes; NEC's 1982 data book is cited for the
CPU ([sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md)). "inferred (emulator run)" is explained in the [README](https://wiki.jamtronix.com/tr-808/index.md).

## I/O

All rows: documented (OM and SN), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MASTER OUT HI | out | 1/4" TS | mono unbalanced | 6 V p-p, 1 kΩ |
| IO2 | MASTER OUT LO | out | 1/4" TS | mono unbalanced | 0.6 V p-p, 3 kΩ |
| IO3 | MULTI OUT BD | out | 1/4" TS | mono unbalanced | |
| IO4 | MULTI OUT SD | out | 1/4" TS | mono unbalanced | |
| IO5 | MULTI OUT LT/LC | out | 1/4" TS | mono unbalanced | |
| IO6 | MULTI OUT MT/MC | out | 1/4" TS | mono unbalanced | |
| IO7 | MULTI OUT HT/HC | out | 1/4" TS | mono unbalanced | |
| IO8 | MULTI OUT RS/CL | out | 1/4" TS | mono unbalanced | |
| IO9 | MULTI OUT CP/MA | out | 1/4" TS | mono unbalanced | |
| IO10 | MULTI OUT CB | out | 1/4" TS | mono unbalanced | |
| IO11 | MULTI OUT CY | out | 1/4" TS | mono unbalanced | |
| IO12 | MULTI OUT OH | out | 1/4" TS | mono unbalanced | |
| IO13 | MULTI OUT CH | out | 1/4" TS | mono unbalanced | |
| IO14 | TRIGGER OUT CB | out | jack (size not stated) | trigger, +15 V, 20 ms | |
| IO15 | TRIGGER OUT CP (MA) | out | jack (size not stated) | trigger, +15 V, 20 ms | |
| IO16 | TRIGGER OUT AC | out | jack (size not stated) | trigger, +15 V, 20 ms | follows accent |
| IO17 | PEDAL SW START/STOP | in | 1/4" jack | footswitch (start/stop) | Roland DP-2 |
| IO18 | PEDAL SW INTRO/FILL IN | in | 1/4" jack | footswitch (intro/fill, tap) | Roland DP-2 |
| IO19 | SYNC | in, out | 5-pin DIN | DIN sync: start/stop, clock, reset, fill | direction set by the INPUT/OUTPUT switch |
| IO20 | AC power | in | mains lead (inlet type not stated) | power | 8 W |

Plugging a MULTI OUT removes that voice from MASTER OUT. No headphone jack is listed.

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

The CPU and its RAM are digital; all sixteen sounds are analogue circuits, fired by the CPU.

```mermaid
flowchart LR
  panel(["switches, step keys"]):::ext -.-> cpu
  sync(["SYNC, pedals"]):::ext -.-> cpu
  cpu["CPU, uPD650C"]:::dig
  ram["pattern RAM, 4 x uPD444C"]:::dig <-.-> cpu
  cpu -.->|"instrument bits, common trigger"| res & cp & met
  cpu -.-> to(["Trigger outs"]):::ext
  res["bass, snare, toms, rim, claves: bridged-T resonators"]:::ana --> mix
  nz["noise generator"]:::ana --> res & cp
  cp["clap, maracas: filtered noise"]:::ana --> mix
  osc["square oscillators"]:::ana --> met["cowbell, cymbal, hats"]:::ana --> mix
  mix["level knobs, mixer"]:::ana --> out(["Master Outs"]):::ext
  mix --> multi(["Multi Outs"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

The CPU makes no sound.

```mermaid
flowchart LR
  subgraph CPU["uPD650C, mask ROM program"]
    direction LR
    clk["tempo clock, from oscillator or SYNC"]:::dig -.-> seq["step counter, rhythms, fills, tracks"]:::dig
    key["panel scan"]:::dig -.-> seq
    seq -.-> bits["instrument and accent bits"]:::dig
    seq -.-> trg["common trigger pulse"]:::dig
  end
  trg -.-> v["one-shot, voice gates"]:::ana
  bits -.-> v
  class CPU box
  classDef box fill:none,stroke:#6b7280,stroke-dasharray:4 3
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

None known. The program is in mask ROM.

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| BL1 | Drum resonators | bridged-T networks ring when struck; the bass drum's frequency is raised for the first few milliseconds, the snare has two plus noise | analogue | documented (service notes p.5-6) |
| BL2 | Clap, maracas | band-filtered noise through amplifiers; the clap's envelope fires several times, with a longer tail | analogue | documented (service notes p.6) |
| BL3 | Cowbell, cymbal, hats | square oscillators (two for the cowbell, six in all for the cymbal) through filters and gates; the closed hat cuts the open one | analogue | documented (service notes p.6) |
| BL4 | Accent | the common trigger is made taller, so accented voices hit harder | analogue, gated by the CPU | documented (service notes p.3-4) |
| BL5 | Sequencer and triggering | the CPU sets the instrument bits and pulses one common trigger | digital, CPU | code; documented |
| BL6 | LFO, effects, drive | none | — | documented |
| BL7 | Conversion | none: no samples and no converter | — | documented |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | NEC **uPD650C-085**: a 4-bit uCOM-43C, CMOS, 42-pin DIP, +5 V | documented (SN p.3, p.16; NEC data book pp.161–162) |
| H2 | Program memory | mask ROM inside the CPU, rated 2,000 × 8 bits; the image is 2,048 bytes | documented (NEC data book); code |
| H3 | CPU RAM | 96 × 4 bits, inside the CPU | documented (NEC data book) |
| H4 | CPU clock | 500 kHz from an LC tank, adjusted to 2 µs per clock at TP1 | documented (SN p.8, p.14) |
| H5 | Machine cycle | taken as 8 µs per instruction cycle (4 clocks per cycle) on our model; not measured (Q1) | inferred (from [MAME's uCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) and the data book's 10 µs at 400 kHz) |
| H6 | Pattern memory | 4 × 1K × 4 static CMOS RAM = 4,096 nibbles (2 KB), kept by three 1.5 V cells | documented (SN p.4, p.13, p.16) |
| H7 | Sound engine | all analogue: 11 instrument channels, 16 sounds through 5 voice switches (LT/LC, MT/MC, HT/HC, RS/CL, CP/MA). No PCM | documented (SN p.5–7; OM p.5–6) |
| H8 | Accent | one common trigger for all voices, ANDed per voice with its instrument bit; accent raises the trigger's height (about 4 V plain, up to 14 V accented, set by AC LEVEL), so there is **one accent level per step** | documented (SN p.3–4); code (AC is chip 2 bit 3, on PF3) |
| H9 | Tempo | analogue oscillator, 40–300 BPM, 24 tempo clocks per quarter note | documented (SN p.5, p.14; OM p.24) |
| H10 | I/O | master and multi outs, three trigger outs, two pedal-switch jacks, DIN SYNC in/out. **No MIDI, no tape, no cartridge** | documented (OM p.8–9, p.24); code (no such routine) |

## Chips

The CPU has **no address bus**: everything, the RAM included, hangs off its ports, so the "address" column gives
the ports.

| ID | Ref | Part | Role | Ports | Tag |
|---|---|---|---|---|---|
| C1 | IC4 | NEC uPD650C-085 | the CPU: panel scan, pattern and track memory, instrument data, common trigger | — | documented (SN p.3, p.16) |
| C2 | IC7–IC10 | uPD444C (HM4334P-4 alternate), 1K × 4 static CMOS, four of them | pattern and track memory, battery-backed | data PC0–3; address PD, PF, PE0–1; select PE2–3 | documented (SN p.3–4, p.13, p.16) |
| C3 | IC5 | MC14051, used as a 1-of-8 decoder | picks the RAM chip from PE2–PE3, gated by PI1 (/CE) | PE2–3, PI1 | documented (SN p.3–4, p.8) |
| C4 | IC1 (main board) | HD14584B hex Schmitt | the tempo oscillator, the 1.9 ms interrupt oscillator (trimmed by TM1), reset shaping | INT | documented (SN p.5, p.8) |
| C5 | IC2 (main board) | TC4013 dual D flip-flop | the START/STOP latch; tempo divide-by-2 | — | documented (SN p.5) |
| C6 | IC3 (main board) | TC4001 quad NOR | the **status gate**: puts the four status lines on port A while no scan column is driven | PA, PH | documented (SN p.3, p.8) |
| C7 | IC6 (main board) | TC4011 quad NAND | a one-shot that stretches the CPU's short PI2 pulse to about 1 ms: the common trigger | PI2 | documented (SN p.4, p.8) |

Which RAM IC holds which chip number of the program (chip 0 = IC8, 1 = IC10, 2 = IC7, 3 = IC9) is inferred from
SN p.4, Fig. 4.

## Memory map

The ports are the whole memory and I/O map. Found from the service notes' schematic and pin list; the bit order
and the uses from the code.

### Ports

| ID | Port | Pins | Dir | Use | Tag |
|---|---|---|---|---|---|
| P1 | PH0–3 | 26–29 | out | panel scan columns; all high = status gate open | documented (SN p.3) |
| P2 | PA0–3 | 33–36 | in | with all PH high: the four status lines (P13); with column n low: that column's switches | documented (SN p.3, p.8) |
| P3 | PB0–3 | 37–40 | in | the step / rhythm keys of the driven column; **PB0 at reset = the factory-loader request** | documented (SN p.3); code (`0x0CF`) |
| P4 | PG0–3 | 22–25 | out | the step-LED row for the driven column, held until the next interrupt | documented (SN p.3); code (the interrupt) |
| P5 | PC0–3 | 2–5 | I/O | RAM data | documented (SN p.3) |
| P6 | PD0–3 | 8–11 | out | RAM A0–A3, time-shared with the instrument data CH, OH, CY, CB | documented (SN p.3, p.8); bit order code (sub_69B) |
| P7 | PE0–3 | 12–15 | out | RAM A8–A9 and chip select, time-shared with CP, RS, HT, MT; PE0 / PE1 also feed the 1ST/2ND and A/B lamps | documented (SN p.3, p.8) |
| P8 | PF0–3 | 16–19 | out | RAM A4–A7, time-shared with LT, SD, BD, AC | documented (SN p.3, p.8) |
| P9 | PI0 | 30 | out | RAM /WE, through the MODE switch's second deck (SW1b), which cuts it in PLAY and MANUAL PLAY | documented (SN p.3, p.8) |
| P10 | PI1 | 31 | out | RAM /CE (enables IC5) | documented (SN p.3) |
| P11 | PI2 | 32 | out | the common trigger pulse | documented (SN p.3–4) |
| P12 | INT | 6 | in | the 1.9 ms interrupt clock (TP2) | documented (SN p.3, p.14) |
| P13 | status lines on PA | — | in | PA0 = START/STOP (DIN pin 1), PA1 = TAP/FILL IN (DIN pin 5), PA2 = RESET & START (DIN pin 4), PA3 = TEMPO CLOCK (DIN pin 3) | documented (SN p.8, as we read the drawing; see [midi-documented.md](https://wiki.jamtronix.com/tr-808/midi-documented/index.md) X1); uses code |
| P14 | TEST | 20 | — | NEC's factory test pin; where it goes on the 808 board is not traced | documented (NEC data book p.161) |

### Battery RAM

Four 1K × 4 chips, addressed by chip, A9–A0. Chips 0–2 hold the steps (one bit per instrument row plus accent);
chip 3 holds step counts, pre-scale and the rhythm tracks. The full layout is in
[file-formats.md](https://wiki.jamtronix.com/tr-808/file-formats/index.md) (code; inferred (emulator run)).

### CPU internal RAM (96 × 4)

| ID | Cells | Use | Tag |
|---|---|---|---|
| N1 | `$00`–`$03` | LED rows | code |
| N2 | `$04`–`$07` | key cells, one per column: a latch the main program empties | code |
| N3 | `$0A` | play flags: bit 0 this track measure overridden by a key, bit 1 MANUAL PLAY entered (cleared at track entry and stop), bit 2 record from measure 1 (COMPOSE + CLEAR), bit 3 MODE bit 0 (0 only for the unreachable code 2) | code |
| N4 | `$0B` | copy of the status lines | code |
| N5 | `$0C`, `$0D` | clock within the step, step | code |
| N6 | `$0E` | play state: bit 0 part playing, bit 1 variation playing, bit 2 has run (in write modes: an I/F rhythm), bit 3 variation state for AB | code |
| N7 | `$0F` | interrupt slot | code |
| N8 | `$10`–`$13` | port A of each column (MODE, PRE SCALE / VARIATION, INSTRUMENT, AUTO FILL / I/F VARIATION) | code |
| N9 | `$14`, `$15`, `$16`, `$17` | basic rhythm, I/F rhythm, last key, playing rhythm | code |
| N10 | `$18` | flash counter | code |
| N11 | `$19`, `$1A` | measure count 0–47 (auto fill) | code |
| N12 | `$1C`, `$1D` | clocks per step; the part's step count (1–15, 0 = 16, compared after the increment) | code |
| N13 | `$20`–`$4F` | copies of chip 3's step counts and pre-scale cells | code |
| N14 | `$70`–`$74` | `$70` track column, `$71` `$72` track length, `$73` `$74` measure pointer | code |
| N15 | F0–F3, C' | F0 clock level, F1 intro flag / key lock, F2 TAP level, F3 fill request; C' spare (phase of the flash, 2nd-part flag) | code |

All of N1–N15 were watched on the model as well (inferred (emulator run)).

### Interrupt

Every 1.9 ms (`0x03C`–`0x0B5`), the whole panel interface: save registers; open the status gate (PH = 1111);
copy PA into `$0B` and set the fill request F3 if PA1 is high; then dispatch with `JPA` on the slot counter `$0F`
(3 → 11 → 9 → 10; slots `0x04C`, `0x06C`, `0x064` → `0x084`, `0x068` → `0x09C`). Slot n puts LED row `$0n` on PG,
drives column n low, latches PB into key cell `$04`+n **only if that cell is empty**, and stores PA in `$10`+n. So
the status lines are read every 1.9 ms and each column every 7.6 ms, as SN p.3 says; the column stays driven after
the return until the next interrupt (code; documented SN p.3).

| ID | Phase | Cycles from INT | At 8 µs per cycle | SN p.3 | Tag |
|---|---|---|---|---|---|
| T1 | status read | 12 | about 96 µs | about 150 µs | code; inferred (emulator run); documented |
| T2 | column driven | 26 | about 210 µs | — | code; inferred (emulator run) |
| T3 | return | 53 | about 430 µs | about 600 µs for the whole service routine | code; inferred (emulator run); documented |

SN p.3's 150 µs and 600 µs fit this code at no single cycle time (they imply about 5.8 µs and about 11 µs per
cycle), so they read as approximate (code; documented). Only a scope settles the real cycle (Q1).

### Panel encoders

Four columns; PB carries steps 4n+1 to 4n+4 of column n, PA carries the encoded switches. Codes as the program
uses them, also read independently from the diode matrices on SN p.8 (documented SN p.3 Fig. 2, p.8; code).

| ID | Column | PA bits | Codes | Tag |
|---|---|---|---|---|
| K1 | 0 | MODE (bits 0–2), CLEAR (bit 3) | 1 MANUAL PLAY; **3 = both PLAY and COMPOSE** (the CPU cannot tell them apart; SW1b cuts /WE in PLAY); 5 PATTERN CLEAR; 6 1ST PART; 7 2ND PART. CLEAR is tested only in write modes and at track entry (`0x2C0`, `0x380`, `0x3DA`, `0x44A`) | code (`0x100`–`0x113`, `0x374`) |
| K2 | 1 | PRE SCALE (bits 0–1), BASIC VARIATION (B = bit 2, AB = bit 3) | PRE SCALE positions 1–4 give codes 3, 1, 2, 0, stored as 0, 4, 6, 3, meaning 8, 4, 6, 3 tempo clocks per step (0 means 8) = 3, 6, 4, 8 steps per beat | code (`0x478`–`0x481`, sub_5E2) |
| K3 | 2 | INSTRUMENT / TRACK | code = chip × 4 + bit: 11 AC, 10 BD, 9 SD, 8 LT, 7 MT, 6 HT, 5 RS, 4 CP, 3 CB, 2 CY, 1 OH, 0 CH. As a track: position 1 = code 11 = track 1; column = 15 − code | code (`0x3EA`–`0x3F4`, sub_014, sub_566) |
| K4 | 3 | AUTO FILL IN (bits 0–2), I/F VARIATION (B = bit 3) | 0 MANUAL; 1–5 = every 2, 4, 8, 12, 16 measures; 6 and 7 also mean 16 | code (`0x217`–`0x26C`, `0x50D`–`0x515`) |

### Trigger output

sub_69B (`0x69B`–`0x6C2`): read RAM chips 0, 1 and 2; put the data on PF (LT SD BD AC), PE and PD; disable
interrupts; PI2 high for one NOP, **16 µs** at 8 µs per cycle (SN p.4 says about 10 µs; the difference depends on
the real cycle, Q1); enable interrupts; hold the data about 1.0 ms; then PE back to `$0E` (code; inferred
(emulator run); documented SN p.4). Between triggers PE holds `$0E`, so the HT gate input sits high most of the
time while running (bit 2, "has run"); it is silent without a common trigger (code, sub_020 / sub_549; the effect
inferred from SN p.3–4).

## Sources

The service notes (pin list, interrupt and scan timing, RAM map, schematic, parts list, adjustments), the owner's
manual, and NEC's 1982 data book for the uPD650. No board was examined. See [sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md).

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | The real machine-cycle time. 8 µs is assumed (the 2 µs clock, 4 clocks per cycle); SN p.3's interrupt timings fit no single value | scope TP1, or the PH pins through one interrupt |
| Q2 | Where PB0's row line and the TEST pin go on the board | trace the schematic sheets off line; on a unit, a board photo |
