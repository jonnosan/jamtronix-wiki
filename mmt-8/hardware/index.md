# Alesis MMT-8: hardware

From Alesis's MMT-8 service manual 1.00 ([ManualsLib](https://www.manualslib.com/manual/1846272/Alesis-Mmt-8.html)) unless
a row says otherwise; addresses from the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)
and the I/O tables of [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), a disassembly of 1.11 with a simulator, and of [OpenMMT-8](https://github.com/uAdvanced/openmmt-8), a
replacement program that runs on real units. Rows tagged code are from our reading of the 1.11 image.
The service manual's text and its parts list number some chips differently (the decoder is U13 in one, U5 in the
other); rows give the text's numbers, and the parts list's where only it names the part.

## I/O

| ID | Port | Dir | Connector | Signal | Notes |
|---|---|---|---|---|---|
| IO1 | MIDI In | in | 5-pin DIN | MIDI to the 80C31's RXD through an opto-isolator | documented |
| IO2 | MIDI Out | out | 5-pin DIN | MIDI from the 80C31's TXD (pin 11) through a Darlington pair | documented; revision A boards may need an external pull-up (documented) |
| IO3 | MIDI Thru | out | 5-pin DIN | a copy of MIDI In | socket documented (the instruction manual's rear-panel drawing); its signal reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |
| IO4 | Tape in, tape out | in; out | jacks, size not stated | cassette data and tape sync; out is a pulse train of about 0.5 V | documented |
| IO5 | Footswitch (START/STOP on the rear panel) | in | jack, not stated | start/stop; from 1.10 its polarity is read at power-on, so it must be plugged in first and left alone while the unit starts | documented |
| IO6 | Click out | out | jack, not stated | metronome | documented (the instruction manual's rear-panel drawing; the service manual has a metronome output section); also reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)) |
| IO7 | Power | in | socket, with an ON/OFF switch beside it | 9 V AC from an external adapter | documented (the instruction manual's rear-panel drawing marks it 9V AC); a 1988 review says DC, reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238)); the reset circuit watches a raw +10 V rail (documented) |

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

The MMT-8 makes no sound: it only moves MIDI, tape data and a click. Solid arrows carry data, dotted arrows control.

### Physical: chips and sockets

All digital, apart from the tape and reset comparators, the click output and the MIDI interface.

```mermaid
flowchart LR
  midiin([MIDI In]):::ext --> opto["6N138 opto-isolator"]:::ana --> cpu["80C31, 12 MHz; EPROM U12; latch U11"]:::dig
  cpu --> drv["Darlington driver"]:::ana --> midiout([MIDI Out]):::ext
  cpu --> ram["2 x 32 KB SRAM, battery"]:::dig
  ram --> cpu
  cpu -.-> dec["74HC138 decoder, 74HC574 latches"]:::dig
  dec -.-> lcd["LCD, 2 x 16"]:::dig
  dec -.-> leds["mode and track LEDs, key rows"]:::dig
  keys([buttons]):::ext -.-> buf["74HC541 column buffer"]:::dig -.-> cpu
  tapein([tape in, footswitch]):::ext -.-> cmp["LM339 comparators"]:::ana -.-> cpu
  cpu --> tapeout([tape out, click out]):::ext
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: inside the 80C31, stock firmware

From our reading of the 1.11 image (code), with the jobs the service manual gives the 8031.

```mermaid
flowchart LR
  subgraph A["80C31 program, 1.11"]
    direction LR
    isr["serial interrupt: in and out rings, 256 bytes each"]:::dig --> rx["parser: jump tables by status byte; dump receiver"]:::dig
    rx --> rec["recorder: parts of 8 tracks"]:::dig
    rec --> play["player: parts and songs, 96 ticks a beat"]:::dig
    clk["tick counter: timer 0, tape sync interrupt, MIDI Clock"]:::dig -.-> play
    scan["key scan, LCD, LEDs"]:::dig -.-> rec
  end
  play --> tx["out ring, serial interrupt, MIDI out"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Logical: modified firmware

Three replacement programs run on the same hardware (reported): [OpenMMT-8](https://github.com/uAdvanced/openmmt-8)
(a new sequencer written in C, with or without tape), [JAM-8](https://altstrument.org/firmware/alesis-mmt-8/jam-8/)
(a loop player and pattern generator, from the [same repository](https://github.com/uAdvanced/openmmt-8)) and
[SLOP-8](https://github.com/ewanuno/SLOP-8) (the 1.11 program patched for loop overdub and a MIDI remote control).

```mermaid
flowchart LR
  rom["27C256 at U12"]:::dig --> o["OpenMMT-8: new C program, own dump header F0 7D 4F 4D 38"]:::dig
  rom --> j["JAM-8: loops, scenes, pattern generator"]:::dig
  rom --> s["SLOP-8: patched 1.11, remote control on one channel"]:::dig
  classDef dig fill:#cfe2ff,stroke:#1d4ed8,color:#0b1f4d
  classDef ana fill:#ffdf9e,stroke:#b45309,color:#3b1d00
  classDef conv fill:#d9f2d0,stroke:#2f7d32,color:#0f3311
  classDef ext fill:#f3f4f6,stroke:#6b7280,color:#111827
```

### Block by block

| ID | Block | How it works | Made in | Tag |
|---|---|---|---|---|
| K1 | Sequencer | the 8031 records and plays MIDI events from battery SRAM; events are timed in clocks of 1/384 note, 96 to a beat | digital (80C31) | documented (service manual, MIDI implementation); also [Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238) |
| K2 | MIDI | the 8031's own UART; in through an opto-isolator, out through a Darlington pair | digital, analogue interface | documented |
| K3 | Tape | out from a port pin through a pull-up and divider; in through a comparator | analogue, digital | documented |
| K4 | Keys | a polled matrix: rows driven low one at a time by a latch, columns read through a buffer, diodes protecting the row outputs | digital | documented |
| K5 | Reset | a comparator holds the 8031 in reset until the raw supply is steady, and again at power-off, so the SRAM is not written at random | analogue | documented |
| K6 | Sound | none | — | documented (no sound circuit) |

## Specifications

| ID | Item | Value | Tag |
|---|---|---|---|
| P1 | CPU | 80C31 (8031 in the text), 12 MHz ceramic resonator | documented |
| P2 | Program memory | 27C256 EPROM, 32 KB, U12 | documented |
| P3 | RAM | two 32 KB SRAMs (U9, U10), battery backed: system variables and user data | documented; 64 KB in the data space reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P4 | Sequencer | 100 parts of 8 tracks, 100 songs | documented |
| P5 | Display | 2 lines of 16 characters, backlit (HD44780 in MAME) | reported ([Music Technology, Feb 1988](https://www.muzines.co.uk/articles/alesis-mmt8-sequencer/2238), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| P6 | Battery | lithium cell, 3 to 3.6 V; standby current checked across R76 (under 80 mV) | documented |

## Chips

| ID | Part | Role | Address | Tag |
|---|---|---|---|---|
| H1 | 80C31 | CPU; MIDI on its serial port; tape and footswitch on port 3 | — | documented; the serial port runs at 31250 baud from timer 1 (TMOD `21`, TH1 `FF`, SCON `70`, 12 MHz), code |
| H2 | 27C256 EPROM (U12), part 2-19-0256 | program, V1.11 in the parts list | program `0000`–`7FFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H3 | 2 × 32 KB SRAM (U9, U10) | user memory and variables; Sony 58256-PM parts drained the battery in a year, 58256-LP or Hitachi 62256ALP replace them | data `0000`–`FFFF` | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H4 | 74HC573 (U11) | latches the low address byte of the multiplexed bus | — | documented |
| H5 | 74HC138 | I/O decode: active with A15 low and a write; A8–A10 pick the latch | — | documented |
| H6 | 3 × 74HC574 | output latches: LEDs and key rows | `FF02`–`FF06` | documented (parts list); addresses reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)) |
| H7 | 74HC541 | key column buffer | port 1 | documented (parts list); port reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| H8 | 6N138 | MIDI In opto-isolator | — | documented (parts list) |
| H9 | LM339 | comparators: reset, tape in | — | documented |
| H10 | LCD module | display | data `FF08`–`FF09` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |

## Memory map

From the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) and the `hw.h` header of
[OpenMMT-8](https://github.com/uAdvanced/openmmt-8), and the I/O table of [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) (all reported); the user-memory layout is documented by Alesis
([file-formats.md](https://wiki.jamtronix.com/mmt-8/file-formats/index.md)). The I/O sits at the top of the SRAM's range, so those bytes are not user memory.

| ID | Space, range | Contents | Tag |
|---|---|---|---|
| A1 | program `0000`–`7FFF` | EPROM, not bit-swapped (unlike the HR-16's) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| A2 | data `0000`–`03FF` | system variables (inferred: below the dump's start); in 1.11 `0000`–`00FF` is the MIDI out ring, `0100`–`01FF` the MIDI in ring, and `02FE`–`02FF` hold the signature `27 B5` that marks memory as set up | code; the rest inferred |
| A3 | data `0400`–`05FF` | the dump's first `200` bytes: part pointers at `0400`, free-memory pointers, song pointers at `0502`, settings bytes not described; in 1.11 `05E0`–`05FF` holds the two screen lines | documented (dump offset + `0400`); the screen lines code. [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) keeps its own key-scan and dump state in `05CA`–`05FF`; that is its use, not the stock program's (reported) |
| A4 | data `0600`–`FEFF` | part and song records, packed in order | documented |
| A11 | data `FF00` | LED control latch, written once at boot | reported ([audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)); 1.11 writes `01` there once, at reset (code) |
| A5 | data `FF02` | track LEDs 1–8, active low; the self test lights them one at a time | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)); [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) reads it as LED data for the bank `FF04` selects |
| A6 | data `FF04` | PLAY, RECORD, PART, EDIT, SONG, ECHO, LOOP LEDs, active low; 1.11 reads the address back far more often than it writes it, so the RAM under the latch serves as its copy (inferred) | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)); [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) reads it as a bank select for the LED data at `FF02` |
| A7 | data `FF06` | key row select, active low: the reset scan writes `FE`, `FD`, `FB`, `F7`, `EF`, `DF` and reads port 1 after each | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)) |
| A8 | data `FF08`, `FF09` | LCD command, data; the reset writes `38`, `06`, `0E`, `01` to `FF08` | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)) |
| A9 | port 1 | key columns in | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| A10 | port 3 | tape in (bit 2), start/stop footswitch (bit 3), tape out (bit 4), click out (bit 5) in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp); the service manual puts tape out on P3.2 | reported; documented; the two disagree. The 1.11 tape test drives bit 4 and waits for external interrupt 0 (bit 2), as MAME has it (code) |
| A12 | port 2 | the high address byte for `MOVX @R0` and `@R1`: the code sets it before each block of RAM work | code |
| A13 | data `FF0A`, `FF0E`, `FF0F`, `FF1A`–`FF1C` | written and read back as variables: the reset sets `FF0E` to 0 and `FF0F` and `FF1A` to 1, and Start, Continue and Stop are acted on only when `FF0E` and `FF1A` both read 1 | code; what each holds not traced |

## Interrupts and timers

All rows: code (1.11).

| ID | Source | Use |
|---|---|---|
| N1 | serial (`0023`) | MIDI: a received byte goes into the in ring (register bank 3); a sent byte is taken from the out ring (bank 2) |
| N2 | timer 0 (`000B`) | internal tempo: reloaded from internal RAM `7E` and `7F`, then adds 1 to the tick counter at `7D` |
| N3 | external interrupt 0 (`0003`) | tape sync in: adds 1 to the same tick counter |
| N4 | MIDI Clock (`F8`, in the parser) | adds 4 to the tick counter, so 24 clocks make 96 ticks |
| N5 | timer 1 (`001B`) | the baud clock, in auto-reload; its vector jumps to `76B2` |
| N6 | external interrupt 1 (`0013`) | returns at once |
| N7 | at start-up | IE `92` (serial and timer 0 on), IP `01`, TCON `51` (both timers running, interrupt 0 on an edge) |

## Sources

Our reading of the 1.11 image; the instruction manual's panel drawing; the service manual's sections 2 to 8 and its parts list; the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp); [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)'s I/O table; [OpenMMT-8](https://github.com/uAdvanced/openmmt-8)'s hardware header. Full list in [sources.md](https://wiki.jamtronix.com/mmt-8/sources/index.md).
