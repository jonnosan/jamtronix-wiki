# Roland TR-707: hardware

The parts and the CPU port wiring are from Roland's service notes. The service notes print no memory map; the map
here is the one in [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp),
written from the same notes, and every block of it is used by the code as described at the addresses given.
Addresses are for MAME's dump (see [README.md](https://wiki.jamtronix.com/tr-707/index.md)). The TR-727 uses the same board.

## I/O

All rows: documented (Service Notes and owner's manual), unless a row says otherwise.

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MASTER OUT L | out | jack (size not stated) | mono unbalanced | drawn taking a two-contact plug |
| IO2 | MASTER OUT R (MONO) | out | jack (size not stated) | mono unbalanced | carries the whole mix when used alone |
| IO3 | MULTI OUT BD | out | jack (size not stated) | mono (balance not stated) | |
| IO4 | MULTI OUT SD | out | jack (size not stated) | mono (balance not stated) | |
| IO5 | MULTI OUT LT | out | jack (size not stated) | mono (balance not stated) | |
| IO6 | MULTI OUT MT | out | jack (size not stated) | mono (balance not stated) | |
| IO7 | MULTI OUT HT | out | jack (size not stated) | mono (balance not stated) | |
| IO8 | MULTI OUT RIM/COW | out | jack (size not stated) | mono (balance not stated) | |
| IO9 | MULTI OUT HCP/TAMB | out | jack (size not stated) | mono (balance not stated) | |
| IO10 | MULTI OUT HH | out | jack (size not stated) | mono (balance not stated) | |
| IO11 | MULTI OUT CRASH | out | jack (size not stated) | mono (balance not stated) | |
| IO12 | MULTI OUT RIDE | out | jack (size not stated) | mono (balance not stated) | |
| IO13 | PHONES | out | jack (size not stated) | headphones (stereo or mono not stated) | |
| IO14 | START/STOP | in | jack (size not stated) | footswitch (start/stop) | Roland DP-2 |
| IO15 | RIM TRIG OUT | out | mini jack | trigger, +5 V, 20 ms | follows the rim shot (727: hi agogo) |
| IO16 | TAPE SAVE/OUT (SYNC OUT) | out | mini jack | tape data and tape sync | |
| IO17 | TAPE LOAD/IN (SYNC IN) | in | mini jack | tape data and tape sync | |
| IO18 | SYNC | in, out | 5-pin DIN | DIN sync: run/stop, clock, continue | mode chosen from the panel |
| IO19 | MIDI IN | in | 5-pin DIN | MIDI | |
| IO20 | MIDI OUT | out | 5-pin DIN | MIDI | |
| IO21 | CARTRIDGE | in, out | M-64C slot | RAM memory cartridge | |
| IO22 | DC IN | in | DC barrel (12 V) | power | supplied adaptor; polarity not stated |

Mini jacks: the three small sockets are drawn smaller than the others, and the service notes list a mini jack; the size in mm is not stated.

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

Every sound is a sample played from ROM. The counters and ROMs are digital; the envelopes, sample-and-holds and mixing after the converters are analogue.

```mermaid
flowchart LR
  ctl(["panel, MIDI, SYNC"]):::ext -.-> cpu["CPU, HD6303X"]:::dig
  cpu -.->|"triggers, voice select"| cnt["address counters, gate array"]:::dig
  cnt -.-> rom1["drum sample ROMs, 2"]:::dig
  rom1 --> dac1["8-bit DAC, 8 voices in turn"]:::conv --> sh["sample-and-holds, filters"]:::ana
  cpu -.->|"accent level"| env["envelope generators"]:::ana -.-> dac1
  env -.-> vca
  cym["crash, ride: own ROM, counter"]:::dig --> dac2["2 DACs"]:::conv --> vca["envelope amplifiers"]:::ana
  cpu -.->|"triggers"| cym
  sh --> mix["level faders, mixer"]:::ana
  vca --> mix
  mix --> out(["Master, Multi Outs, Phones"]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the CPU, stock firmware

The CPU makes no sound: it decides what starts, when, and how hard. The gate array only counts sample addresses.

```mermaid
flowchart LR
  subgraph CPU["HD6303X, ROM program"]
    direction LR
    clk["tempo clock or MIDI clock"]:::dig -.-> seq["sequencer, shuffle, flam"]:::dig
    midi["MIDI receive"]:::dig -.-> trg
    midi -.->|"velocity"| acc
    seq -.-> trg["trigger word, on a 2.8 ms grid"]:::dig
    seq -.-> acc["6-bit accent level"]:::dig
    knob["accent knob, timed"]:::dig -.-> acc
  end
  trg -.-> cnt["sample counters"]:::dig
  acc -.-> ad["accent DAC"]:::conv
  class CPU box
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
| BL1 | Sound source | PCM in ROM: 8-bit drums on eight channels sharing one DAC; 6-bit crash and ride with their own | digital, ROM and gate array | documented (service notes p.5-8); 6-bit reported |
| BL2 | Amplitude envelope | analogue: on the drum channels it drives the shared DAC's reference; on the cymbals an amplifier after the DAC; the hi-hat has a further amplifier that shapes closed against open | analogue | documented (service notes p.6-8) |
| BL3 | Filter | fixed filtering after the sample-and-holds; no control of it | analogue | inferred (not traced part by part) |
| BL4 | Accent and velocity | one 6-bit level for all voices | digital, CPU; converter | code; documented |
| BL5 | Pitch envelope, LFO, drive, effects | none | — | documented |
| BL6 | Conversion | one 8-bit µPC624C for the drums, two more DACs for the cymbals | converter | documented (service notes p.5-8) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| H1 | CPU | Hitachi HD6303X (IC5), a 6801-family CPU with no on-chip ROM; 4 MHz crystal, E = 1 MHz | documented (service notes p.4, p.13, p.16) |
| H2 | Program memory | 16 KB ROM IC13 (a 27128 EPROM or an HN613128 mask ROM) at `$8000-$BFFF`, mirrored at `$C000-$FFFF` | documented (service notes p.3, p.13); mirror reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| H3 | Battery RAM | 4 KB: two HM6116LP-4 (IC14, IC15) on the backup rail, at `$2000-$2FFF`; two AA cells | documented (service notes p.13; owner's manual p.5) |
| H4 | CPU RAM | 192 bytes on chip (`$0040-$00FF`), zeroed at every reset | code (`$C010`) |
| H5 | Voices | 15 PCM voices. 12 drum sounds in 8-bit PCM on 8 multiplexed channels through one DAC and 8 sample-and-holds; crash and ride in 6-bit PCM, each with its own ROM, counter and DAC. Format in [file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md#voice-roms) | documented (service notes p.5-8); 6-bit reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| H6 | Accent | **one 6-bit accent DAC for all voices** (a total accent) | code (`$5000` writes); documented (service notes p.7-8) |
| H7 | Display | segment LCD driven by an HD61602 (1/4 duty): a 10 × 16 step grid, three 7-segment digits, instrument triangles, mode labels and track numbers | documented (service notes p.3, p.10); layout code |
| H8 | MIDI | IN (PC900 opto, IC6) and OUT on the CPU's serial port, 31,250 baud | documented; baud inferred (from the register values and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)'s HD6303X model) |
| H9 | Sync | DIN sync in and out; tape sync in and out; a start/stop pedal jack; a trigger out (rim shot on the 707, hi agogo on the 727) | documented (service notes p.1, p.16) |
| H10 | Tempo | analogue oscillator, about 38-250 BPM (trimmed with TM1), timed by the CPU's input capture with 1 µs resolution | documented (service notes p.9); code |
| H11 | Cartridge | M-64C RAM cartridge, two banks seen through one 4 KB window | documented (owner's manual p.35-36); code |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| C1 | HD6303X (IC5) | main CPU | on-chip registers `$0000-$001F` | documented |
| C2 | 27128 / HN613128 (IC13) | program ROM | `$8000-$FFFF` (16 KB twice) | documented; code |
| C3 | 2 × HM6116LP-4 (IC14, IC15) | battery RAM | `$2000-$2FFF` | documented; code |
| C4 | RD63H114 gate array (IC30; MAME calls it MB63H114) | eight 13-bit sample address counters clocked from 1.6 MHz | started by the trigger writes at `$6000` | documented (service notes p.6, p.16); reported ([MAME `mb63h114.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/mb63h114.cpp)) |
| C5 | 2 × HN61256P (IC34, IC35) + µPC624C 8-bit DAC | the 12 multiplexed drum sounds | not on the CPU bus | documented (service notes p.6-7) |
| C6 | 2 × HN61256P (IC19 crash, IC22 ride) | cymbals, each with its own counter and DAC | not on the CPU bus | documented (service notes p.5, p.8) |
| C7 | HD61602 (LCD board) | LCD driver | `$1000` | documented; code |
| C8 | PC900 (IC6) | MIDI IN opto | CPU port P23 | documented |
| C9 | M5218L (IC17) | tape interface (save, load, sync) | CPU ports P20, P25 | documented |
| C10 | 4013 (IC4) | one half the tempo flip-flop, the other half the accent-knob "ADC" (a capacitor timed by the CPU) | P20, P22, IRQ2 | documented (service notes p.13); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |

### CPU ports

| ID | Pin | Use | Tag |
|---|---|---|---|
| P1 | P20 (TIN) | tempo clock in (internal oscillator, DIN, tape, or none in MIDI sync), timestamped by input capture | documented (service notes p.16); code |
| P2 | P21 | DIN sync clock out | documented; code (`$E742`) |
| P3 | P22 | pulse that starts an accent-knob reading | documented; code (`$ECE6`) |
| P4 | P23 / P24 | MIDI in / out (serial port) | documented |
| P5 | P25 | tape save and tape-sync tone (timer output compare 2) | documented; code (`$ED2B`) |
| P6 | P26 / P27 | DIN continue out / DIN start-stop out | documented; code (`$DF98`, `$DFB4`) |
| P7 | P51 (IRQ2) | accent-knob reading done | documented; code (`$ED54`) |
| P8 | P54 | cartridge present (low = inserted) | documented (service notes p.16); meaning reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)); code (`$CC0D`) |
| P9 | P55 / P56 | DIN continue in / DIN start-stop in | documented; code (`$EB1F`) |
| P10 | P57 | start/stop pedal jack | documented; code (`$EC35`) |
| P11 | P60-P63 | key and LED scan rows | documented; code (`$EBE6`) |
| P12 | P64 / P65 / P66 | tempo source: internal / DIN / tape (all clear = MIDI sync) | documented; code (`$CBBF`) |
| P13 | P67 | trigger out | documented (service notes p.1); code (`$DD48`) |

### Timers and interrupts

Output compare 1 adds `$2BC` per interrupt, a 0.7 ms system tick; input capture times the tempo clock; output
compare 2 drives P25; timer 2 clocks the serial port (RMCR `$24`, TCONR 0). RCR is written `$FC` at reset, so IRQ1
and IRQ2 start disabled; IRQ2 is armed for each accent reading and disarmed in its handler. (code, `$C058-$C07D`,
`$C06E`, `$ECF0`, `$ED54`)

| ID | Vector | Handler | What it does | Tag |
|---|---|---|---|---|
| V1 | OCI `$FFF4` | `$E9A0` | **the 0.7 ms scheduler, in four phases (a 2.8 ms cycle), free-running and never tied to tempo.** Phase 0 fires pending triggers, writes voice select, runs the flam and MIDI note-off countdowns and scans one key/LED row; phase 1 handles DIN start/stop and a pulled cartridge; phase 2 releases the triggers (pulses last 1.4 ms); phase 3 parses MIDI. Every tick also refreshes one LCD byte, and every 56 ms one starts an accent reading. Its OCF2 branch toggles P25 for the tape tone | code (`$E9B0`, `$EC94`, `$EB89-$EBC3`, `$EC68`) |
| V2 | ICI `$FFF6` | `$E71F` | tempo clock edge: DIN clock out, MIDI F8 out, the step sequencer (24 clocks per quarter note) | code |
| V3 | SCI `$FFF0` | `$ED61` | MIDI receive into a 32-byte ring at `$2F60`, real-time bytes handled at once; transmit from two priority bytes, then a 32-byte ring | code |
| V4 | IRQ2 `$FFEA` | `$ED54` | accent reading done: the elapsed time into `$9B` | code |
| V5 | TOI `$FFF2` | `$E998` | **dead code**: no write to the timer control register ever enables it | code |
| V6 | CMI, TRAP, IRQ1, SWI, NMI, RESET | `$C000` | all point at reset, so an illegal opcode (TRAP) reboots the unit | code |

There is no ROM self-check in the reset path. (code)

### Voice timing

| ID | Point | Behaviour | Tag |
|---|---|---|---|
| T1 | Step placement | **steps land on the free-running 2.8 ms grid, not on the clock edge**: the tempo interrupt builds the trigger word and writes the accent DAC, and the trigger write waits for the next phase 0, so every sequenced hit is 0-2.8 ms after its clock (`$DD67`, `$EBA7`) | code; spread inferred |
| T2 | Accent levels | none `$14`; weak `$14 + k`; strong from `$14` up to `$38`, where k = the accent-knob reading 0-15. **With the knob at minimum, weak = strong = no accent** (tables `$FF1E` / `$FF2E`) | code |
| T3 | Accent knob | read every 56 ms by timing a capacitor (P22 pulse, then IRQ2) against 15 thresholds (5.5-9.7 ms) and averaged over four readings (`$ECA7-$ECF0`, `$C5DD`) | code |
| T4 | Tempo display | internal sync only: BPM = round(39062.5 / S), S = clock period in µs / 64; within ±1 it holds, 2-4 off it steps by 1, 5 or more off it jumps on the second such reading; 16 readings are ignored after a start; no clamp (`$C519-$C5D1`) | code |
| T5 | Trigger out | starts when a rim-shot step is built and lasts 28 timer periods (19.6-20.3 ms; the specification says 20 ms). It fires for the RS pad, a MIDI note mapped to RS, and **the tap-write guide click** (the rim shot on every beat). The rim shot and cowbell are the same voice but on different trigger-word planes; the trigger-out test reads only the rim-shot plane, so **the cowbell never fires the trigger out** (`$DD3E-$DD48`, `$EC9A`) | code; documented (service notes p.1, owner's manual p.15, p.37) |
| T6 | Trigger pulses | 1.4 ms (two timer phases) | code |
| T7 | MIDI note latency | about 0.7-5.6 ms from the last byte to the trigger | inferred |

### Sync

| ID | Item | Behaviour | Tag |
|---|---|---|---|
| Y1 | Sync mode | SHIFT + SYNC MODE cycles internal → DIN → tape → MIDI → internal, in Track Play **with the sequencer stopped** (while it runs, the key loop ignores SHIFT; `$C29B`, `$C48A`). It is held only in the port latch, so the unit is **back in internal sync at every power-on** (`$CBBF`, `$C038`) | code; the cycle documented (owner's manual p.38-39) |
| Y2 | START / STOP in DIN or MIDI sync | **the panel and pedal START/STOP are discarded**: only the external clock starts the unit (`$EC54-$EC5E`). This fits a [Yahoo tr-707 list report](https://www.florian-anwander.de/yahoo/tr-707/1230.html) of a unit that seemed dead after a sync change and was "fixed" by a restart (the restart restores internal sync) | code; the link to the report inferred |
| Y3 | DIN sync out | P21 follows each clock edge **in internal mode only**; in tape mode it is driven from the tape decoder; P27 start/stop, P26 continue (`$E742-$E751`, `$DF98`, `$DFB4`) | code |
| Y4 | DIN sync in | 24 ppqn on P20; P56 start/stop and P55 continue read in timer phase 1 (`$EB1F-$EB62`) | code |
| Y5 | Tape sync | the tape FSK tones; format in [file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md#tape) | code |
| Y6 | STOP in tape-sync mode | **switches the sync mode back to internal**; so does the end of the track (`$E94F`) (`$E006-$E017`) | code |

### LCD

The HD61602 (1/4 duty) is refreshed **one logical address per 0.7 ms tick**, cycling 27 slots; a renderer rebuilds
the shadow bytes (`$E0`–`$F9`) between pushes, and the 27th slot writes the chip's control word that sets the 1/4
duty. The 26 shadow addresses map as: **0–19** the 10 × 16 dot grid; **20–22** the three 7-segment digits (with a
dedicated MEASURE/TEMPO indicator segment, not a decimal point); **23–25** the annunciators — one byte for the
bass/accent triangles plus the TRACK WRITE/PLAY labels, one for the cymbal/hi-hat/hcp/rim triangles plus the
TAP/STEP/PATTERN labels, and one for the four track-number indicators. In STEP WRITE the ten instrument triangles
double as a selected-instrument cursor. The per-bit segment assignment was read from the renderer and matches
MAME's panel layout (`$D5CA`–`$D6CD` rebuild, `$EC68` push) [code; cross-checked against MAME's HD61602 model].

## Memory map

From [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp) (reported), each
block confirmed by its uses in the code. The RAM layout is in [file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md).

| ID | Range | Contents | Tag |
|---|---|---|---|
| M1 | `$0000-$001F` | HD6303X on-chip registers: ports, timers, serial port, RCR | documented |
| M2 | `$0040-$00FF` | on-chip RAM, 192 bytes, zeroed at every reset | code (`$C010`) |
| M3 | `$0800` (mirrored to `$0FFF`) | key-matrix read; the row is selected on P60-P63 | code (`$EC0B`) |
| M4 | `$1000` (to `$1FFF`) | HD61602 LCD: a write is data, a read is the reset strobe (read twice at reset) | code (`$C000`) |
| M5 | `$2000-$2FFF` | battery RAM; stack top `$2FFF` | code (`$C00D`) |
| M6 | `$3000-$3FFF` | M-64C cartridge window, one bank at a time; the bank is chosen by A10/A11 of a trigger write (M9) | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| M7 | `$4000` | LED column latch (shadow `$58-$5B`) | code |
| M8 | `$5000` | accent level latch, the 6-bit DAC for all voices | code (`$DD2B`, `$DD34`, `$DDE4`) |
| M9 | `$6000-$6FFF` | voice triggers, **with the data in the address**: A0-A7 the 8 multiplexed voices, A8 crash, A9 ride, A10/A11 the cartridge bank and its red/green LED; active low; the data byte is ignored | code (`$DD4B-$DD67`); bit meanings reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| M10 | `$7000` | voice select (the second sound of each pair) | code (written only at `$EBB0`) |
| M11 | `$8000-$FFFF` | program ROM, 16 KB twice; vectors `$FFEA-$FFFF` | documented; code |

### Panel

| ID | Row (state / event byte) | Bits 0-7 | Tag |
|---|---|---|---|
| K1 | R0 `$50` / `$54` | main keys 1-8 | code (`$EBE6-$EC66`); names reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)) |
| K2 | R1 `$51` / `$55` | main keys 9-16 | as K1 |
| K3 | R2 `$52` / `$56` | START, STOP/CONT, ENTER, SHIFT, PATTERN CLEAR, SCALE, LAST STEP, INST SELECT | as K1 |
| K4 | R3 `$53` / `$57` | TEMPO, TRACK, PATTERN, SHUFFLE/FLAM, GROUP A, B, C, D | as K1 |

- One row is scanned per 2.8 ms cycle; a key's state is the OR of its last four samples (about 45 ms of release
  debounce, inferred); newly pressed bits are OR'd into the event byte, a bit set rather than a queue. (code)
- The mode byte `$6D`: `$0C` Track Play (the power-on default), `$0A` Track Write, `$04` Pattern Play, `$01` Step
  Write, `$00` Tap Write (`$C64A-$C69D`). (code)
- The LCD has 26 addresses (shadow `$E0-$F9`, one byte per 0.7 ms tick): 0-19 the 10 × 16 step grid, 20-22 the
  three digits (digit table `$FF4E`), 23-25 the triangles, mode labels and track numbers (`$EC68`, `$D5CA-$D6CD`).
  (code)

### On-chip RAM variables (selected)

Addresses from the code; a role beyond the behaviour described in this folder is inferred. All are zeroed at reset.

| ID | Address | Use | Tag |
|---|---|---|---|
| G1 | `$50-$53` / `$54-$57` | key state per row / new-press events (the Panel table) | code |
| G2 | `$58-$5B` | LED shadow | code |
| G3 | `$5D` / `$5E` / `$97` | step / clock within the step / clocks to the next quarter note | code; inferred |
| G4 | `$68-$69`, `$6C`, `$6D` | measure, track index, mode byte | code |
| G5 | `$7F` | flags: bit 0 running, bit 6 SD1/SD2 flam toggle | code |
| G6 | `$86` | timer phase 0-3 | code |
| G7 | `$96`, `$AE` | voice-select shadow, pending trigger address | code |
| G8 | `$9B`, `$9D`, `$A0`, `$C1` | accent-knob time, knob level 0-15, last table accent, MIDI accent | code; inferred |
| G9 | `$A4` | tape-tone half-period | code |
| G10 | `$A9` | cartridge bank code (0 / 4 / 8) | code |
| G11 | `$BA`, `$BB`, `$C0`, `$C5` | MIDI flags: `$BA` bit 0 transmit table B; `$C0` bit 1 "key event from MIDI"; `$C5` bits 0-1 pending WSF / RQF, bit 5 transmit-notes mode | code |
| G12 | `$E0-$F9` | LCD shadow, 26 bytes | code |

## Sources

The TR-707/727 Service Notes (parts, schematic, circuit description, CPU port table) and the owner's manual; the
memory map from [MAME's TR-707 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr707.cpp)
and its [MB63H114 counter model](https://github.com/mamedev/mame/blob/master/src/mame/roland/mb63h114.cpp). The
trigger-out circuit is described by
[synthhacker, "S-triggers from the TR-707"](https://synthhacker.blogspot.com/2015/04/s-triggers-from-tr-707-drum-machine.html).
Details in [sources.md](https://wiki.jamtronix.com/tr-707/sources/index.md).
