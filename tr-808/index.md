# Roland TR-808 Rhythm Composer

The TR-808 has no MIDI. It is here as the oldest of Roland's three classic TR machines (808, 909, 707), read so
the three programs can be compared. Its only external control surface is the 5-pin DIN SYNC socket and two pedal
jacks, and that is where its one undocumented "port" is: a hidden factory loader that fills the pattern memory
through the sync lines.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland (service notes first edition June 1981) |
| I2 | Model(s) covered | the stock TR-808 (CPU NEC uPD650C-085). Retrofits and replacement CPUs are listed for comparison only |
| I3 | Firmware studied | the **uPD650C-085** mask program (2,048-byte image; the part is rated 2,000 bytes). It is the only mask code in any document read. Addresses in this folder are byte addresses in that image (`0x000`–`0x7FF`); `sub_xxx` is the routine at `0xxx`, `$nn` a cell of the CPU's internal 4-bit RAM. Roland's TR-606 program (uPD650C-128) was read alongside for comparison |
| I4 | Units examined | **none**: no unit examined; the program was also run on a software model of the board. Nothing here was sent to or measured on a real TR-808 |
| I5 | Findings as of | 16 Dec 2026 |

Provenance tags are the repo's usual ones, plus one form used throughout this folder: **inferred (emulator run)**
means the stock program was executed on a software model of the 808's main board (CPU, panel matrix, encoders,
sync lines, tempo clock, the four RAM chips, the MODE switch's write cut, a log of the trigger line), written for
this read. It is only as good as that model: where it disagrees with a real 808, the model is the first suspect.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | **none: the TR-808 has no MIDI.** The DIN SYNC socket, pedal jacks and trigger outs restated instead, with where the program differs from the documents | [midi-documented.md](midi-documented.md) |
| S2 | Undocumented MIDI | no MIDI surface. Undocumented: a **factory RAM loader on the sync lines**, an unreached chip-test-like tail, the use of DIN pins 4 and 5, and a long list of sequencer behaviour explained from the code | [midi-undocumented.md](midi-undocumented.md) |
| S3 | Hardware and memory map | complete: chips, the port map (the CPU has no address bus), the interrupt, the internal RAM | [hardware.md](hardware.md) |
| S4 | Boot and firmware update | complete: reset sequence, the loader's entry, no power-on keys, no update path (mask ROM) | [boot-and-firmware.md](boot-and-firmware.md) |
| S5 | File and filesystem formats | **the battery-RAM layout in full** (patterns, step counts, pre-scale, rhythm tracks) and how each write path changes it | [file-formats.md](file-formats.md) |
| S6 | Menu map | complete from the manual and the code: 13 states, and what turning MODE while running does (it can overwrite a track); nothing to navigate remotely | [menu-map.md](menu-map.md) |

## Main findings

1. **No MIDI, no tape, no cartridge, no data port.** The program reads exactly four external lines: START/STOP,
   TAP/FILL IN, RESET & START and TEMPO CLOCK, from the DIN SYNC socket and the pedal jacks. It has no serial
   routine. (documented; code)
2. **A hidden factory RAM loader.** At reset, if port line PB0 is held high (by a fixture: no panel key can do it),
   the CPU never enables its interrupt and instead writes all 4,096 pattern-RAM nibbles from the four sync lines,
   one nibble per PB0 strobe, then halts. Write-only: nothing is read back. Roland's TR-606 program has the same
   loader. (code; inferred (emulator run): strobed nibbles land in order. That Roland loaded the factory patterns
   this way is inferred)
3. **An unreached 49-byte tail** at `0x7CF`–`0x7FF`, byte-identical in the TR-606 image, that reads like a chip
   test; nothing jumps to it. (code; its purpose inferred)
4. **No user-reachable test mode, no power-on key combination, no remote-panel path.** (code)
5. **The battery-RAM layout is complete**: a step is 12 bits across three 4-bit chips; the fourth chip holds step
   counts, pre-scale and the 12 rhythm tracks. (code; inferred (emulator run))
6. **DIN pins 4 and 5 are used**: pin 4 is a level-sensitive measure reset, pin 5 is FILL IN (the TAP line). The
   owner's manual lists only pins 1–3. (documented in the service notes; code)
7. **The trigger line pulses only while running**, not while stopped as the service notes describe. (code;
   inferred (emulator run))
8. **Sequencer behaviour the manual does not give**, explained from the code: one step write per step (a key lock),
   TAP quantised to clocks 1, 3 and 5 of a step, fills of one beat or less never ending, a TAP in beat 1 starting
   the fill at beat 2, PLAY running the compose code (live, unstored overrides), auto fill recorded into a track
   while composing. (code; inferred (emulator run))

## Standing goals

| ID | Goal | TR-808 |
|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**: the factory RAM loader (fixture on PB0) and an unreached test-like tail. **Absent** as a panel or power-on test mode (code) |
| G2 | Remote panel: read the screen | **absent**: nothing sends LED or memory state out (code) |
| G3 | Remote panel: inject a key | **absent** as such: the only drivable inputs are the four sync lines (TAP into the selected instrument in write modes) and the write-only loader (code) |
| G4 | Anything else undocumented | yes: see [midi-undocumented.md](midi-undocumented.md) |

## Sources

[sources.md](sources.md). Provenance tags are explained in the [top-level README](../README.md#provenance).

## Compared with the TR-707 and TR-909

The 808 is the 4-bit, port-addressed, all-analogue end of the line: a 2 KB program inside the CPU, no address bus,
one accent level per step, 24 tempo clocks per quarter note counted from an analogue oscillator, and no MIDI,
tape or cartridge. The three programs are compared row by row in
[compare-tr-707-808-909.md](../tr-707/compare-tr-707-808-909.md).


# Roland TR-808: documented MIDI implementation

**None: the TR-808 has no MIDI.** It predates MIDI; the stock unit has no MIDI circuit and its program has no
serial routine (documented: no MIDI in the service notes' circuits or the owner's manual's specifications; code).
This file restates instead what Roland documents for the 808's external control: the **DIN SYNC** socket, the two
pedal jacks and the three trigger outputs, then where the program differs from those documents.

Page references: **OM p.N** is a PDF page of the owner's manual scan, **SN p.N** a page of the service notes (both
linked in [sources.md](sources.md)). "inferred (emulator run)" is explained in the [README](README.md).

## Sources

- TR-808 Owner's Manual (Roland; 42-page scan): connections and sync on OM p.8–9, specifications on OM p.24.
- TR-808 Service Notes (Roland, first edition June 1981; scan with the 1983 and 1986 reprint marks): the DIN
  wiring on the main-board schematic, SN p.8; tempo and sync circuits, SN p.5; trigger-out specification, SN p.1.

Facts are paraphrased, not quoted. Details in [sources.md](sources.md).

## Conventions

None: the TR-808 has no MIDI, so there are no header bytes, IDs or checksums. The conventions of its sync
interface instead:

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | Connector | one 5-pin DIN socket, **SYNC**, with a rear switch choosing INPUT or OUTPUT. In INPUT the 808's own tempo and start/stop circuits are replaced by the socket's signals; the switch must be at OUTPUT for the 808 to run on its own | documented (SN p.5, p.8; OM p.9) |
| C2 | Clock rate | TEMPO CLOCK at **24 pulses per quarter note** | documented (SN p.5, p.14) |
| C3 | Tempo range (own oscillator) | 40–300 BPM, analogue oscillator with a fine control; 8.33 ms clock period at 300 BPM | documented (SN p.5, p.14; OM p.24) |
| C4 | Pedal jacks | two 1/4-inch pedal-switch jacks, for remote START/STOP and FILL IN (the TAP function) | documented (OM p.9) |
| C5 | Trigger outs | three jacks, CB, CP (MA) and AC: **+15 V, 20 ms** pulses, 1 kΩ, following the programmed CB, CP and AC rows | documented (SN p.1; OM p.9, p.24) |
| C6 | Multi outs | plugging a voice's individual output removes that voice from the mix | documented (OM p.8) |

## Messages

None: the TR-808 has no MIDI. The signals on the DIN SYNC socket take their place:

### DIN SYNC pins

| ID | DIN pin | Signal | In the owner's manual | In the service notes | Tag |
|---|---|---|---|---|---|
| D1 | 1 | START/STOP | yes | yes | documented (OM p.24; SN p.8) |
| D2 | 2 | ground | yes | yes (through R21) | documented (OM p.24; SN p.8) |
| D3 | 3 | TEMPO CLOCK, 24 per quarter note | yes | yes | documented (OM p.24; SN p.8) |
| D4 | 4 | RESET & START | **no** | yes | documented (SN p.8) |
| D5 | 5 | FILL IN (the same line as the TAP button and the FILL IN pedal) | **no** | yes | documented (SN p.8, as we read the drawn crossing of pins 4 and 5; the code fits, see X1) |

### Trigger outputs

| ID | Jack | Follows | Pulse | Tag |
|---|---|---|---|---|
| T1 | CB | the cowbell row | +15 V, 20 ms | documented (SN p.1; OM p.9) |
| T2 | CP (MA) | the hand-clap row | +15 V, 20 ms | documented (SN p.1; OM p.9) |
| T3 | AC | the accent row | +15 V, 20 ms | documented (SN p.1; OM p.9) |

### MIDI retrofits (not Roland's)

For comparison only; none is part of a stock 808, and none was examined here.

| ID | Product | What it does | Tag |
|---|---|---|---|
| R1 | [Kenton TR-808 MIDI retrofit](https://kentonuk.com/product/roland-tr-808-midi-retrofit-kit/) ([instructions](https://kentonuk.com/wp-content/uploads/2025/06/TR882000-20250619.pdf)) | a board in the base: notes in and out (default channel 10), MIDI clock and Start/Stop in (clock needs PRE SCALE 3), the decoded clock also put on the DIN socket | reported ([Kenton](https://kentonuk.com/product/roland-tr-808-midi-retrofit-kit/)) |
| R2 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | an AT90USB1286 board in the uPD650C socket: new firmware with GM-map MIDI, clock master/slave, a SysEx editor; a "combined" build emulates the owner's own -085 program. Ships no Roland image | reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| R3 | [Tubbutec TR-8oh8](https://tubbutec.de/tr-8oh8/) | replacement CPU: MIDI through the DIN socket or the pedal jacks, extra sounds from partial triggering | reported ([Tubbutec](https://tubbutec.de/tr-8oh8/)) |
| R4 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a replacement for the D650C (TB-303, TR-606, TR-808) running an emulator of the original program, which the user uploads as SysEx | reported ([sunflowr/recpu](https://github.com/sunflowr/recpu)) |

## Where the unit differs from the documents

What the program does with the documented signals, read from the code; nothing here was checked on a real unit.

| ID | Item | What the program does | Tag |
|---|---|---|---|
| X1 | Which line is which | the four signals reach the CPU on port A while no panel column is driven: PA0 = START/STOP (pin 1), PA1 = TAP/FILL IN (pin 5), PA2 = RESET & START (pin 4), PA3 = TEMPO CLOCK (pin 3). The interrupt turns PA1 into the fill request, which matches pin 5 = FILL IN. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)'s `controls.h` puts FILL IN on bit 2 instead; a meter on CPU pins 34 and 35 would settle it | documented (SN p.8, our reading); code; the other assignment reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| X2 | Pin 4, RESET & START | **level-sensitive measure reset**: while it is high and the 808 is running, the clock, step and measure counters are held at 0, so step 1 replays; it also zeroes the auto-fill count; ignored while stopped (`0x15B`–`0x166`) | code; inferred (emulator run) |
| X3 | Pin 1, START/STOP | read as a level: low sends the main loop to the stop handler (`0x158`). **START needs no edge**: the first clock edge seen with START/STOP high plays step 1 (or the armed intro). STOP (`0x2F7`–`0x338`) runs once, writes the track length if recording, and resets the counters | code |
| X4 | First step after START | the service notes say the tempo oscillator pauses for 9 ms on START (SN p.5), so with the internal clock the first step comes about 9 ms plus the trigger delay (X6) after START | documented (SN p.5); timing inferred |
| X5 | Pin 3, TEMPO CLOCK | rising edges counted (sub_004 keeps the last level in flag F0). The line is sampled once per 1.9 ms interrupt, so **a pulse shorter than the sampling gap can be missed, and two edges between samples count once** | code (`0x042`, sub_004); the consequence inferred, not run |
| X6 | Clock to trigger | one high sample after a low one starts a step; from that sample to the trigger pulse the work is fixed, about 140–150 machine cycles (mostly three RAM reads), 1.10–1.22 ms on the model. From the clock edge at the CPU pin: minimum about 1.1–1.3 ms, maximum about 3.0–3.1 ms, mean about 2.1 ms, at 40–300 BPM. There is **one sample, not two** | code; inferred (emulator run) |
| X7 | [Tubbutec's timing article](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/) | reports the 808 sampling the clock twice, with 2.9 ms latency and 1.9 ms jitter. The code has a single sample. The two fit if their 2.9 ms is the worst case (our maximum is about 3.0–3.1 ms), or if the real machine cycle is slower than the 8 µs assumed here; the second reading rests on the service notes' interrupt timings, which fit no single cycle time, so it is weak. A scope on DIN pin 3 against CPU pin 32 would settle it | reported ([Tubbutec](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/)); code; inferred |
| X8 | Pin 5, FILL IN / TAP | the interrupt sets the fill request whenever the line is high. While stopped, each press toggles the intro flag; in the write modes it is the real-time TAP (sub_700) | code (`0x043`, `0x13F`–`0x14A`, sub_700) |
| X9 | **The trigger line pulses only while running** | the service notes say the CPU's common trigger runs regardless of START/STOP and of the pattern (SN p.3). In the code every trigger site (`0x6B8`, `0x440`) sits behind the START/STOP checks (`0x158`, `0x3CA`): a pulse every step while running, empty or not, and none while stopped. On the model, no trigger in 2 s stopped, in any mode | code; inferred (emulator run); contradicts SN p.3 |
| X10 | Trigger outs while stopped | follows from X9: the CB, CP and AC jacks fire only while the sequencer runs | inferred |
| X11 | TAP in beat 1 | the owner's manual says a fill comes at the end of the measure in which TAP was pressed (OM p.14). The program applies a pending fill at its first-beat check, so a TAP in beat 1 starts the fill at beat 2 of the same measure | code (`0x1B2`–`0x1CF`); inferred (emulator run) |


# Roland TR-808: undocumented MIDI

**There is no MIDI surface on a stock TR-808**: no MIDI circuit, no serial routine in the program, and no other
data port (documented; code). What this file records instead is everything the uPD650C-085 program does through
its real external lines (the four DIN SYNC / pedal signals and one port line) that no Roland document describes,
and the sequencer behaviour that the code explains and the owner's manual does not.

Nothing here was tried on a real TR-808. "inferred (emulator run)" means the stock program was run on a software
model of the board (see the [README](README.md)). OM / SN page references are to the owner's manual and the
service notes ([sources.md](sources.md)).

## Summary

- **No MIDI, no SysEx, no remote panel.** The only externally drivable inputs are the four sync lines (START/STOP,
  TAP/FILL IN, RESET & START, TEMPO CLOCK) and, at reset only, port line PB0. (code)
- **A hidden factory RAM loader**: with PB0 held high at reset, the CPU fills all 4,096 nibbles of pattern RAM
  from the four sync lines, one nibble per PB0 strobe, then halts. It needs a fixture; no panel key can raise PB0
  at that moment. The TR-606 program has the same loader. (code; inferred (emulator run))
- **An unreached 49-byte tail** shared byte for byte with the TR-606 image, coherent code that looks like a chip
  test. (code; purpose inferred)
- **Three MODE codes the switch cannot produce** are still decoded, one of them a second track mode. (code;
  inferred (emulator run))
- **The sequencer's undocumented rules**, from the code, most also run on the model: one step write per step, TAP
  quantisation, fills of one beat or less that never end, PLAY running the compose code, auto fill recorded into
  tracks, the TRACK knob re-read at the loop point, a level-sensitive RESET line, the trigger pulsing only while
  running.

### Standing goals

| ID | Goal | Present? | Detail | Tag |
|---|---|---|---|---|
| G1 | Factory / test / service modes | **present, not user-reachable**; **absent** as a panel or power-on test mode | the factory RAM loader (L1–L8 below) and the unreached test-like tail (K1–K4). Before the main loop only PB0 is read, with no panel column driven; the only key combinations decoded are the documented CLEAR uses and TAP; there is no RAM test and no diagnostic LED pattern. The service notes give only analogue adjustments (SN p.14) | code; inferred (emulator run, coverage); documented (SN p.14) |
| G2 | Remote panel: read the screen | **absent** | the 808 has no screen, and nothing sends LED or memory state out. The outputs are the LED matrix, two lamps, and the trigger and instrument lines; the trigger outs and multi outs expose pattern rows only by playing them | code (every output port and its uses) |
| G3 | Remote panel: inject a key | **absent** as such | the only drivable inputs are the four sync lines (in write modes TAP is real-time entry into the selected instrument, which is the nearest thing to a remote key) and the write-only loader, which needs a fixture on PB0 | code |
| G4 | Anything else undocumented | **present** | the tables under Messages | code; inferred (emulator run) |

## Messages

No MIDI messages: the TR-808 has no MIDI. The undocumented "messages" are signals on the sync lines and the
behaviour behind the panel.

### The factory RAM loader (sync lines + PB0)

| ID | Item | Detail | Tag |
|---|---|---|---|
| L1 | Entry | at reset, with all scan columns high (PH = 1111), the program tests PB0 (`0x0CF`–`0x0D3`). If it is high, the interrupt is never enabled and the loader runs instead of the sequencer | code |
| L2 | Setup | the loader (`0x239`–`0x23E`, `0x2B9`–`0x2BD`) zeroes the RAM address held in `$03` (PD: A3–A0), `$04` (PE: A9–A8 and chip select) and `$05` (PF: A7–A4) | code |
| L3 | Strobe | for each nibble it waits for PB0 high, then low (`0x4B4`–`0x4B9`) | code |
| L4 | Data | it then reads **port A**, which with no column driven carries the four sync lines: DIN pin 1 (bit 0), pin 5 (bit 1), pin 4 (bit 2), pin 3 (bit 3), and writes it to RAM (sub_53E) | code; the pin order from SN p.8 as we read it (see Q1) |
| L5 | Address order | it steps PF, then PE, then PD (`0x6F4`–`0x6FD`) | code |
| L6 | End | after 4,096 writes it halts in a one-instruction loop at `0x6FE`. Nothing is read back out | code |
| L7 | On the model | strobed nibbles land in RAM in that order; with the MODE switch on MANUAL PLAY the switch's write cut blocks them | inferred (emulator run) |
| L8 | What it was for | loading the factory patterns at Roland, through DIN SYNC plus a PB0 strobe. The service notes' production change 4b names CPU pin 37 (PB0) in a fix at DIN pin 2, but their schematic shows pin 2 only to ground through R21: a lead, not a finding | inferred; documented (SN p.15, p.8) |

The TR-606 program carries the same loader (`0x0F7` → `0x7C0`), stepping its address in the order PF, PD, PE
(code, from the 606 image; not run).

### The unreached tail

| ID | Item | Detail | Tag |
|---|---|---|---|
| K1 | Where | `0x7CF`–`0x7FF`, 49 bytes, past the 2,000 bytes NEC rates the part for | code; documented (NEC data book) |
| K2 | Shared | byte-identical to the same range of the TR-606 image, although the two images agree in only 98 of 2,048 positions overall | code (byte comparison of the two images) |
| K3 | What it is | coherent code: port reads and adds, `5` / `A` (0101 / 1010) patterns written to ports, a three-deep call chain `0x7E8` → `0x7F3` → `0x7F8` → `0x7FD` (the uCOM-43's full stack), a `JPA` to `OCD $00` + `CZP $000`. Nothing jumps in, and `0x7CD` is a `JMP`, so it is never reached | code |
| K4 | Purpose | most likely NEC's chip test. Running it through the TEST pin is **not** supported by what is known: [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) reports that the related uPD553's TEST mode puts ROM bytes out on ports C and D and runs no code, and NEC's data book only labels pin 20 a factory test pin | inferred; reported ([lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools)); documented (NEC data book p.161) |

### MODE codes the switch cannot produce

The MODE switch gives codes 1, 3, 5, 6 and 7 (hardware.md, panel encoders). The program also decodes the others
(code; inferred (emulator run); "development leftover" inferred). Harmless with the stock switch.

| ID | Code | Acts as | Tag |
|---|---|---|---|
| M1 | 0 | MANUAL PLAY | code; inferred (emulator run) |
| M2 | 4 | PATTERN WRITE 1ST PART | code; inferred (emulator run) |
| M3 | 2 | a second track mode that keeps entries in columns 13–15 only, with its length at RAM chip 3, A3–A0 = 0, A9–A8 = 3 (sub_566 `0x56E`–`0x574`, sub_5C8 `0x5D6`–`0x5E0`, sub_52E) | code; inferred (emulator run) |

Dead code: `0x6CC`–`0x6DA`, an inverse variant of the "no 2nd part" test of sub_6C3, has no caller (code).

### Panel and key handling

| ID | Behaviour | Detail | Tag |
|---|---|---|---|
| P1 | **One step write per step** | a step-key write happens only at a step's first clock and only if a key lock (flag F1) is clear. The write sets F1 (`0x3E4`, and `0x3DC` whenever CLEAR is held); F1 is released at clock 3 or 5 only if all four key cells are empty (`0x49C`–`0x4A4`). The interrupt re-latches a held key, so presses latched after clock 1 and still in the cells at the last release check are dropped. On the model, 16 presses at 60/100 ms gave 10 writes, at 10/10 ms gave 1 | code; inferred (emulator run) |
| P2 | Debounce | the code has the key lock of P1 and no three-sample debounce. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) reports dropped fast presses (consistent with P1) and a debounce of three samples 7.6 ms apart | code; reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| P3 | Key cells | each interrupt slot latches its column's keys into a key cell **only if the cell is empty**; when the cell is full the slot jumps past the store (JCP at `0x055` / `0x075` / `0x08D` / `0x0A5`) and leaves it. Cells are emptied only by the main program (sub_5A8). [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)'s emulator notes (`src/d650/emu/ucom4_hle.h`) model a slot that zeroes a full cell instead | code |
| P4 | Chords | the lowest key wins, both for rhythm keys (lowest per column, then lowest overall, sub_600) and step keys (sub_67D), so a chord writes one step. On the model, a chord of steps 3 and 7 wrote step 3 | code (`0x600`–`0x630`, `0x67D`–`0x69A`); inferred (emulator run) |
| P5 | When rhythm keys are read | every 11 ms while stopped (a timer), on every pass of the write-mode stopped loop, and at every clock from 3 on while running | code |
| P6 | **Tempo flash while stopped** | the selected rhythm's LED flashes once per beat at the set tempo (lit 16, dark 8 of 24 clocks; sub_554, driven by TEMPO CLOCK edges). On the model: 1,001 / 500 / 250 ms at 60 / 120 / 240 BPM | code; inferred (emulator run) |
| P7 | **Chase LED is 2 clocks long** | toggled at clock 1 (sub_666), redrawn from clock 3 (sub_631): 41.7 ms at 120 BPM on the model. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) models it the same way | code; inferred (emulator run); reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| P8 | Write-mode LEDs | the selected instrument's steps are drawn at clock 2 (sub_766) | code |
| P9 | A/B and 1ST/2ND lamps | RC-averaged from PE1 / PE0 (SN p.8); the program parks PE at `$0E` between RAM accesses (bit 0 part, bit 1 variation), so on the model PE1 is high 99 % of the time with B, about 33 % with AB, 0 % with A | documented (SN p.8); code (sub_020, sub_549); inferred (emulator run) |

### Writing quirks

The byte-level effect of each write path is in [file-formats.md](file-formats.md).

| ID | Behaviour | Detail | Tag |
|---|---|---|---|
| W1 | **TAP is quantised** | TAP is checked at clocks 1, 3 and 5 of each step, so a tap after the last check lands on the next step (6 clocks per step: clocks 1–4 → this step, 5–6 → next; 3 clocks per step: 1–2 / 3). A new note found at clock 3 or 5 is sounded at once (`0x41F`–`0x443`) | code (sub_700); inferred (emulator run, tap-position sweep) |
| W2 | **CLEAR of variation B arms the intro** | it leaves F1 = 1 (`0x396`), and the stopped MANUAL loop copies F1 to the fill request (`0x14C`), so the next START plays the INTRO/FILL IN rhythm once first. Not after clearing A or AB | code; inferred (emulator run: after CLEAR-B, START played rhythm 13 for one measure, then the basic rhythm) |
| W3 | **START does nothing in PATTERN CLEAR** | the running loop is entered only for other MODE codes (`0x37C` / `0x381`). The press is kept by a latch outside the CPU, so the unit starts as soon as MODE is turned to another position | code; inferred (emulator run) |
| W4 | **STOP keeps the partial measure** | when composing, STOP writes the track length and also the rhythm of the measure STOP fell in (`0x303`–`0x307` → `0x323`, sub_5A0), with or without CLEAR | code |
| W5 | **TRACK re-read at the loop point** | in track PLAY and edit, the program re-reads the TRACK knob when it loops (`0x2A9`–`0x2AD`, sub_566), so turning TRACK changes the track at the loop point | code (not run) |
| W6 | **PLAY runs the compose code** | MODE code 3 means both PLAY and COMPOSE (the CPU cannot tell them apart); it always takes the compose path, calling sub_5A0 at each measure end, which pulses the write line. In PLAY the MODE switch's second deck cuts that line (SN p.8), so the owner's manual's memory protection holds (OM p.5). The result: in PLAY a rhythm key pressed in beat 1 replaces that measure live, a key after beat 1 replaces the next measure (`0x2B4`), neither is stored; and CLEAR before START in PLAY plays the manual selections for that run | code; documented (SN p.8, OM p.5); inferred (emulator run) |
| W7 | Write line in PLAY | follows from W6: the CPU's write line should pulse once per measure while running in PLAY, but the switch blocks it. [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) reports the line low only in PATTERN CLEAR (a sampled measurement with a held step key, in `src/d650/emu/d650_host.h`); that fits this code, since a held key writes once and the PLAY pulse is short and only while running | code; reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)); inferred |
| W8 | **Turning MODE while running doesn't select the new mode** | there are two running loops: the write loop (`0x3C9`–`0x4FA`) looks only at MODE bit 0, the play loop (`0x157`–`0x2B7`) only at bit 1, and the rest of the knob is read after STOP. Turned from MANUAL PLAY to COMPOSE or a write position, the unit **writes the playing rhythm's number into track memory** (`0x280`, sub_5A0). Every case is in [menu-map.md](menu-map.md) M16–M24 | code; inferred (emulator run) |

### Sequencer behaviour

| ID | Behaviour | Detail | In the owner's manual? | Tag |
|---|---|---|---|---|
| B1 | Step engine | `$0C` counts TEMPO CLOCK edges: clock 1 plays (sub_69B) and moves the chase; clock 2 nothing; clock 3 on keys and LEDs; the step ends at the clocks-per-step value in `$1C`; part and measure ends at `0x1A0`–`0x237` | in effect | code |
| B2 | First-beat rule | in the 1st part, when the step reaches one beat (sub_522), the rhythm is re-selected (`0x1B2`–`0x1CF`): a change made in beat 1 takes over at beat 2 of the same measure | yes (OM p.11) | code; inferred (emulator run, every step at three pre-scales) |
| B3 | **TAP in beat 1** | the same check applies a pending fill, so a TAP in beat 1 starts the fill at beat 2 of that measure, not at the measure's end | **differs** (OM p.14) | code; inferred (emulator run) |
| B4 | **Fills of one beat or less never end** | the fill request is cleared only at the first-beat check (`0x1CC`) or at stop, and the part-end test (`0x1AE`) comes first, so a fill whose 1st part is one beat or shorter loops; holding TAP repeats fills. 3- and 4-step fills loop on the model, 5 returns | extends OM p.22 note 3 (fills shorter than a quarter note cannot be programmed) | code; inferred (emulator run) |
| B5 | Rhythms of one beat or less | never reach the first-beat check, so in a track mode a key override (`$0A` bit 0) is never released until stop | no | code; inferred (emulator run, 4-step rhythms) |
| B6 | Auto fill | a measure counter (`$19` / `$1A`, 0–47) and a compare chain request a fill on measures N, 2N, …; an armed intro presets 47 so the intro is not counted (`0x504`–`0x50C`) | positions yes (OM p.14) | code; inferred (emulator run, all positions) |
| B7 | **Auto fill is recorded** | auto fill also runs while composing from the start, and the fill is written into the track (`0x285` → `0x20C`); track playback and edit skip it. Composing with AUTO FILL 2 recorded 2, 13, 2, 13 on the model | no | code; inferred (emulator run) |
| B8 | Auto-fill count after a mode change | switching from a track mode to MANUAL PLAY while running zeroes the count at the next manual measure end (`0x200`–`0x209`) | no | code (effect not run) |
| B9 | Variation | switched at measure end (`0x1D9`–`0x1EE`); AB restarts on A after stop (`0x0F6`–`0x0FD`); I/F rhythms use I/F VARIATION, and the basic variation is restored at `0x1C6` | yes (OM p.14) | code; inferred (emulator run) |
| B10 | **Write modes play both parts** | the MODE part bit only picks where keys write and what the LEDs show (`0x024`, `0x766`); a 4 + 2-step rhythm played 1.1–1.4 then 2.1–2.2 | no | code; inferred (emulator run) |
| B11 | **RESET & START is a level** | DIN pin 4 held high while running holds the counters at 0 (midi-documented.md X2) | no (pin not in the OM) | code; inferred (emulator run) |
| B12 | **Trigger only while running** | no trigger pulse at all while stopped (midi-documented.md X9) | contradicts SN p.3 | code; inferred (emulator run) |
| B13 | Track continuation | at 64 measures recording moves on to the next track, and after track 12 it wraps to track 1 (`0x5C2`–`0x5C4`, sub_52E) | no | code (not run) |
| B14 | `$12` scratch window | sub_766 rewrites `$12` (the copy of the INSTRUMENT knob) in place with interrupts off (`0x77C`–`0x77F`) and leaves it for up to 7.6 ms until the interrupt rewrites it; a latent hazard, no fault seen in TAP tests at 300–500 BPM on the model | no | code; inferred (emulator run); hazard inferred |
| B15 | Interrupts off | only around the trigger pulse (`0x6B7`–`0x6BB`, `0x43F`–`0x443`) and the `$12` scratch, so the pulse width is fixed while the delay to it varies | no | code |

## How it was found

- The 2,048-byte image was disassembled with a small uCOM-43 disassembler written for this read, ported from
  [MAME's uCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) and checked
  against MAME's own disassembler, compiled from source, on all 65,536 opcode / next-byte pairs. Ghidra has no
  uCOM-43 processor module.
- The flow was followed from reset (`0x000`), the interrupt (`0x03C`) and its `JPA` slots. Every port access was
  listed, which is how the complete set of inputs (four sync lines, PB0 at reset, the panel matrix) and outputs
  was established.
- The program was then run on a software model of the main board, built for this read on a uCOM-43 instruction
  emulator with [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) semantics and cycle counts: panel matrix and encoders, the sync lines, the tempo clock, the
  four RAM chips, the MODE switch's write cut, and a log of the trigger line. Each behaviour above tagged
  "inferred (emulator run)" is an experiment on that model (timing, layout, clear, step counts, play, fill, auto
  fill, variation, track, reset, the loader, MODE codes, LEDs, lamps, keys, code coverage).
- Most findings were derived a second time by an independent linear decoder built from [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) opcode table, and
  the DIN and encoder wiring was re-read from a 300 dpi rendering of the service notes' schematic page.
- Roland's TR-606 program was read beside it (not run) to separate what is the 808's own from what the two
  share.

## Open questions

Each needs a real TR-808.

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Are status bits 1 and 2 TAP/FILL IN and RESET & START (the code and our reading of SN p.8), or TAP and FILL IN ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808))? | meter CPU pins 34 and 35 while pressing TAP and pulsing DIN pin 4 |
| Q2 | The minimum clock-to-trigger delay: about 1.1–1.3 ms (one sample, the code) or 2.9 ms ([Tubbutec](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/))? | scope DIN pin 3 against CPU pin 32 |
| Q3 | Does the trigger line (pin 32) pulse while stopped (SN p.3: yes; the code: no)? | scope CPU pin 32 while stopped |
| Q4 | Does the write line (pin 30) pulse once per measure while running in PLAY, as the code predicts? | scope pin 30, running in PLAY |
| Q5 | Where PB0's row line and the TEST pin (20) go on the board, and how Roland's fixture fed the loader (DIN SYNC plus a PB0 strobe is inferred; SN p.15 change 4b ties pin 37 to DIN pin 2) | off line: trace the schematic sheets; on a unit: a board photo |
| Q6 | Is the `0x7CF`–`0x7FF` tail NEC's test code? | compare other uPD650 / uPD553 images (the TB-303's `d650c-133`, the uPD553 images listed by [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools)) for the same bytes |


# Roland TR-808: hardware

OM / SN page references are to the owner's manual and the service notes; NEC's 1982 data book is cited for the
CPU ([sources.md](sources.md)). "inferred (emulator run)" is explained in the [README](README.md).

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
| P13 | status lines on PA | — | in | PA0 = START/STOP (DIN pin 1), PA1 = TAP/FILL IN (DIN pin 5), PA2 = RESET & START (DIN pin 4), PA3 = TEMPO CLOCK (DIN pin 3) | documented (SN p.8, as we read the drawing; see [midi-documented.md](midi-documented.md) X1); uses code |
| P14 | TEST | 20 | — | NEC's factory test pin; where it goes on the 808 board is not traced | documented (NEC data book p.161) |

### Battery RAM

Four 1K × 4 chips, addressed by chip, A9–A0. Chips 0–2 hold the steps (one bit per instrument row plus accent);
chip 3 holds step counts, pre-scale and the rhythm tracks. The full layout is in
[file-formats.md](file-formats.md) (code; inferred (emulator run)).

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
manual, and NEC's 1982 data book for the uPD650. No board was examined. See [sources.md](sources.md).

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | The real machine-cycle time. 8 µs is assumed (the 2 µs clock, 4 clocks per cycle); SN p.3's interrupt timings fit no single value | scope TP1, or the PH pins through one interrupt |
| Q2 | Where PB0's row line and the TEST pin go on the board | trace the schematic sheets off line; on a unit, a board photo |


# Roland TR-808: boot and firmware

"inferred (emulator run)" is explained in the [README](README.md); SN page references are to the service notes
([sources.md](sources.md)).

## Firmware images

The program is a **mask ROM inside the CPU** (NEC uPD650C, mask code 085): 2,048 bytes of uCOM-43 code, with no
external program memory and no way to change it short of replacing the chip (documented SN p.3, p.16; NEC data
book).

| ID | Item | Detail | Tag |
|---|---|---|---|
| V1 | Mask code | uPD650C-**085** in every document read; none of the production changes listed in the service notes touches the CPU or its program | documented (SN p.3, p.15, p.16) |
| V2 | Image | 2,048 bytes. MAME's ROM set lists it as `d650c-085.ic4` (CRC32 `06f0c405`, SHA-1 `eddac7af6396c3f220914d9cad2c9e398872b034`), in [MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) since 0.238 (2021). The copy read here matches those hashes; its SHA-256 is in [sources.md](sources.md) | code ([MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp)); hashes computed |
| V3 | Siblings | TR-606 = uPD650C-128 (read here for comparison), TB-303 = uPD650C-133 (not read) | reported ([notebook.zoeblade.com, uPD650](https://notebook.zoeblade.com/UPD650.html)); the 606 image code |
| V4 | Did the mask program ever change? | unknown: only one dump is known, and no document names a second mask code | — |

The image has no header, checksum or version string; it is the uCOM-43 program from address `0x000`. Beyond the
2,000 bytes NEC rates the part for sits an unreached 49-byte tail (`0x7CF`–`0x7FF`) shared with the TR-606, see
[midi-undocumented.md](midi-undocumented.md) K1–K4. Padding (NOP / `00`) fills many short gaps (`0x134`–`0x13E`,
`0x2F3`–`0x2F6`, `0x26F`–`0x27F`, `0x5FB`–`0x5FF` and more) (code).

## Boot sequence

### Reset

From `0x000` to `0x0B6`–`0x0F2`, read twice independently (code):

| ID | Step | Detail | Tag |
|---|---|---|---|
| R1 | Write line | /WE (PI0) high | code |
| R2 | Clear | internal RAM `$00`–`$1F` and the flags cleared | code |
| R3 | Defaults | INTRO/FILL IN selection = rhythm 13 (`$15` = 12); interrupt slot = 3; PH = 1111 (status gate open) | code |
| R4 | **Factory-loader test** | PB0 read at `0x0CF`; if high, the factory RAM loader runs and the sequencer never starts ([midi-undocumented.md](midi-undocumented.md) L1–L8) | code; inferred (emulator run) |
| R5 | Parameter copy | the 48 per-rhythm parameter nibbles of RAM chip 3 (step counts and pre-scale) are copied into internal RAM `$20`–`$4F` (sub_72F, called only from here) | code |
| R6 | Start | interrupts enabled (`0x0EE`); a wait of about 10.6 ms | code |
| R7 | No RAM test | none at reset (see below) | code |

After R5 every write updates both copies, so a battery-RAM change made behind the CPU's back is not seen until the
next reset (inferred (emulator run)).

### Power-on keys and hidden modes

**None reachable from the panel.** Before the main loop the program reads only PB0, with no panel column driven,
so no key held at power-on is seen; the only key combinations decoded anywhere are the documented CLEAR uses and
TAP. There is no RAM test and no diagnostic LED pattern (code, `0x0B6`–`0x0F2`; inferred (emulator run, code
coverage)). The service notes' own procedure is analogue only: CPU clock at TP1 (2 µs), interrupt at TP2
(1.9 ms), tempo at TP3 (8.33 ms at maximum), noise at TP4 (130 mV rms), the hand-clap offset, the cowbell
frequencies, then a voice table and a troubleshooting order (supplies, switch scan, RAM, trigger pulse, CPU last)
(documented SN p.14).

The two hidden paths are not user-reachable: the factory RAM loader (a fixture on PB0 at reset) and the unreached
tail (no entry at all). Both are in [midi-undocumented.md](midi-undocumented.md).

### Compared with the TR-606

Roland's TR-606 program (uPD650C-128) was read for comparison (code, not run). It shares the slot-dispatched
interrupt, the RAM strobe conventions, the same bit-test table (in reverse order), the same PB0 factory loader
(`0x0F7` → `0x7C0`, though it steps PF, PD, PE where the 808 steps PF, PE, PD) and the identical tail. It differs in that the 606's interrupt
detects the clock and TAP edges itself and **raises its trigger inside the interrupt** (`0x03F`–`0x051`), tying
its triggers to the 1.9 ms grid; the 808 does both in the main loop.

## Firmware update

**None.** The program is a mask ROM in the CPU: there is no loader for code, no update path and no recovery mode
(documented; code). The only loader in the image fills the pattern RAM, not the program.

Changing the program means replacing the CPU. Boards that drop into the uPD650C socket, for comparison only (none
examined here):

| ID | Product | Approach | Tag |
|---|---|---|---|
| U1 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) | an AT90USB1286 board with new firmware; a "combined" build emulates the owner's own -085 program; ships no Roland image | reported ([bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808)) |
| U2 | [Tubbutec TR-8oh8](https://tubbutec.de/tr-8oh8/) | a replacement CPU with MIDI and extra sounds | reported ([Tubbutec](https://tubbutec.de/tr-8oh8/)) |
| U3 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that runs an emulator of the original program, uploaded by the user as SysEx | reported ([sunflowr/recpu](https://github.com/sunflowr/recpu)) |

## Open questions

| ID | Question | What would settle it |
|---|---|---|
| Q1 | Is the `0x7CF`–`0x7FF` tail NEC's test code? | compare other uPD650 / uPD553 images (the TB-303's `d650c-133`, the uPD553 images listed by [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools)) |
| Q2 | Was there ever a second mask code for the 808? | a dump from a late unit |
| Q3 | How Roland's fixture fed the factory loader (DIN SYNC plus a PB0 strobe is inferred) | trace PB0 on the schematic sheets; a board photo |


# Roland TR-808: file and filesystem formats

The firmware image is in [boot-and-firmware.md](boot-and-firmware.md). The TR-808 has no MIDI and no data port,
so its stored data never travels anywhere: this file is the layout of the battery RAM, as the program reads and
writes it. "inferred (emulator run)" is explained in the [README](README.md); OM / SN page references are to the
owner's manual and the service notes ([sources.md](sources.md)).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | battery RAM: 4 × 1K × 4 static CMOS (4,096 nibbles), kept by three 1.5 V cells | the 32 patterns (16 rhythms × A/B), their step counts and pre-scale, the 12 rhythm tracks | the panel only; at the factory, the hidden RAM loader ([midi-undocumented.md](midi-undocumented.md) L1–L8) | documented (SN p.4, p.13, p.16); code |
| S2 | tape, cartridge, data port | **none** | — | documented (OM, SN: no such circuit); code (no such routine) |

The RAM chips sit on the CPU's ports, not on a bus: an address is a chip number (PE2–PE3) plus A9–A0 (PE0–PE1,
PF, PD), and each cell is one nibble ([hardware.md](hardware.md)).

## Formats

Read from the code (sub_69B, sub_590, sub_5C8, `0x0D5`–`0x0EC`) and checked by running every write path on the
model (inferred (emulator run)). No filesystem: fixed addresses.

### Battery RAM layout

| ID | Chip (IC) | Address | Holds | Tag |
|---|---|---|---|---|
| R1 | 0 (IC8) | A3–A0 rhythm 0–15, A7–A4 step 0–15, A8 part (0 = 1st, 1 = 2nd), A9 variation (0 = A, 1 = B) | bit 0 CH, bit 1 OH, bit 2 CY, bit 3 CB | code; inferred (emulator run) |
| R2 | 1 (IC10) | as R1 | bit 0 CP, bit 1 RS, bit 2 HT, bit 3 MT | code; inferred (emulator run) |
| R3 | 2 (IC7) | as R1 | bit 0 LT, bit 1 SD, bit 2 BD, bit 3 AC | code; inferred (emulator run) |
| R4 | 3 (IC9) | A3–A0 = 0, A7–A4 = rhythm, A9–A8 = 0 / 1 / 2 | 1st-part step count, 2nd-part step count (1–15, 0 = 16), pre-scale cell (bits 0–2 = clocks per step, 0 = 8; bit 3 = no 2nd part) | code; inferred (emulator run) |
| R5 | 3 | A3–A0 = 1, A7–A4 = track column, A8 = 0 / 1 | track length: a 6-bit index of the last measure (the low nibble plus 2 bits of the high one); high-nibble bit 3 = the composition continues in the next track | code; inferred (emulator run) |
| R6 | 3 | A3–A0 = 4–15 (track 1–12), A9–A4 = measure 0–63 | one nibble per measure: the rhythm number only (no variation) | code; inferred (emulator run) |
| R7 | 3 | A3–A0 = 2, 3, and parts of 0 / 1 | unused with the stock MODE switch (the unreachable MODE code 2 uses A3–A0 = 0, A9–A8 = 3; [midi-undocumented.md](midi-undocumented.md) M3) | code |

Which IC is which chip number is inferred from SN p.4, Fig. 4.

So a step is **12 bits over three chips**, one bit per instrument row plus accent. Rhythms 0–11 are BASIC RHYTHM
1–12 and 12–15 are INTRO/FILL IN 1–4 (code). SN p.4 Fig. 4 shows the same split by instrument (documented). A and
B share the step counts and the pre-scale; the two parts have their own counts (documented OM p.18, p.20; the code
agrees). Pre-scale cell values 0, 4, 6, 3 (from PRE SCALE 1–4) mean 8, 4, 6, 3 tempo clocks per step
([hardware.md](hardware.md) K2). The 48 cells of R4 are copied into the CPU at reset
([boot-and-firmware.md](boot-and-firmware.md)).

### How each write path changes it

| ID | Write | Effect on the layout | Tag |
|---|---|---|---|
| X1 | Step write (`0x3E4`–`0x3F7`) | toggles bit (code & 3) of chip (code >> 2), where code is the INSTRUMENT knob's code ([hardware.md](hardware.md) K3), at (playing rhythm `$17`, step key, part from MODE, variation `$0E` bit 1): read, exclusive-or, write. One per step ([midi-undocumented.md](midi-undocumented.md) P1) | code; inferred (emulator run); user view documented (OM p.15) |
| X2 | TAP write (sub_700) | only **sets** bits, never clears; quantised to clocks 1, 3 and 5 of a step ([midi-undocumented.md](midi-undocumented.md) W1) | code; inferred (emulator run) |
| X3 | Step count and pre-scale (write modes, running, CLEAR held; checked at clocks 3 and 5, `0x415`–`0x41B` → `0x448`) | CLEAR alone rewrites the pre-scale cell (bit 3 kept); CLEAR + a step writes that count into the 1st or 2nd cell and rewrites the pre-scale; in 2ND PART it clears bit 3, which creates the 2nd part (`0x448`–`0x49B`) | code; inferred (emulator run); documented (OM p.17–19) |
| X4 | PATTERN CLEAR (`0x374`–`0x3C4`, sub_6DB) | zeroes both parts × 16 steps × chips 0–2 for A, B or both (AB; I/F VARIATION for keys 13–16); sets the 1st count to 0 (16 steps); **keeps the pre-scale bits and sets bit 3 (no 2nd part)**; leaves the 2nd-count cell; repeats while CLEAR is held (`0x3BB`–`0x3C2`, `0x3AF`). On the model a stored pre-scale cell 0 became 8, 3 → B, 4 → C, 6 → E. So a clear gives pre-scale 1 only for a cell never set | code; inferred (emulator run); matches OM p.20 (after a clear, 1st part 16 steps, 2nd part 0) |
| X5 | Track record (COMPOSE + CLEAR; `0x280`–`0x2B7`, `0x300`–`0x321`, sub_5B0, sub_52E) | records from measure 1 into column 15 − TRACK code; each measure end writes the playing rhythm number and advances. At 64 measures the high length cell gets 8 (continues) and recording moves to the next column; after track 12 it wraps to track 1 (`0x5C2`–`0x5C4`) | code; inferred (emulator run at 8 / 64 / 65 / 70 / 130 measures); wrap not run; documented (OM p.21–22) |
| X6 | Track stop | STOP writes the length (8 measures → low 7, high 0) and also the rhythm of the partial measure STOP fell in, which is kept (`0x303`–`0x307` → `0x323`, sub_5A0), with or without CLEAR | code |
| X7 | Track edit (COMPOSE without CLEAR) | a one-measure replacement | code; inferred (emulator run) |
| X8 | I/F entries in a track | entries 12–15 make sub_57D set the fill request and play that I/F rhythm with I/F VARIATION; no variation is stored for any entry (`0x57A`–`0x58F`) | code; documented (OM p.21) |
| X9 | Auto fill while composing | recorded into the track like a played rhythm ([midi-undocumented.md](midi-undocumented.md) B7) | code; inferred (emulator run) |


# Roland TR-808: menu map

The TR-808 has no screen and no menus. The **MODE knob** says what it will do when it starts, and starting puts it into
one of six running states. The knob is only fully read while the unit is stopped: turning it while running doesn't
simply select the new mode, and from some positions it **overwrites memory** (M16–M24, and Take care).

Covers the stock unit, from the owner's manual and the CPU's program. No unit was examined; "inferred (emulator run)"
is explained in the [README](README.md). The sound controls (levels, tone, decay, tuning, instrument switches, accent,
volume) don't change the state and are left out. The format is explained in [the template](../TEMPLATE/menu-map.md).

## Panel

No control has a MIDI message. Three can be worked through sockets on the back, with the SYNC switch there at INPUT for
the DIN ones; see [midi-documented.md](midi-documented.md).

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | MODE | six positions: PATTERN CLEAR, PATTERN WRITE 1st PART, 2nd PART, MANUAL PLAY, PLAY, COMPOSE | none | documented |
| C2 | INSTRUMENT/TRACK | writing: which instrument the step buttons write (AC, BD, SD … CH). PLAY and COMPOSE: track 1–12 | none | documented |
| C3 | START/STOP | starts and stops | pedal jack; or DIN SYNC pin 1, which is a level (high = run) and replaces the button | documented |
| C4 | TAP | playing: an intro (stopped) or a fill (running). Writing: enters the selected instrument in real time | pedal jack; or DIN SYNC pin 5, which units from serial 010600 on may not accept at 5 V | documented; code; inferred (the 5 V doubt, from a changed resistor) |
| C5 | CLEAR | PATTERN CLEAR: erases. Writing: stores the pre-scale and, with a step, the length. PLAY and COMPOSE, stopped: arms (M14, M15) | none | documented; code |
| C6 | STEP 1–16 | playing: pick BASIC RHYTHM 1–12 or INTRO/FILL IN 1–4. Writing and running: the 16 steps | none | documented |
| C7 | BASIC VARIATION | A, AB or B | none | documented |
| C8 | I/F VARIATION | A or B, for the intro and fill rhythms | none | documented |
| C9 | AUTO FILL IN | MANUAL, or a fill every 16, 12, 8, 4 or 2 measures | none | documented |
| C10 | PRE SCALE | positions 1–4: 3, 6, 4 or 8 steps to a beat, stored with the pattern by CLEAR | none | documented; code |
| C11 | TEMPO, FINE | tempo; no effect on the state | DIN SYNC pin 3 (the clock) replaces it | documented |

## Overview

```mermaid
stateDiagram-v2
    off --> stopped: power on
    stopped --> running_manual_play: START
    stopped --> running_write_1: START
    running_write_1 --> running_write_2: turn MODE
    stopped --> running_play: START
    stopped --> running_compose_edit: START
    stopped --> running_compose_record: CLEAR, START
    running_manual_play --> running_play: PLAY
    running_manual_play --> running_compose_edit: COMPOSE (overwrites)
    running_play --> running_manual_play: MANUAL PLAY
```

Which START you get depends on the MODE knob; START/STOP leads back to `stopped` from all of them. Moves has every case.

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `stopped.manual-play` | knob at MANUAL PLAY. The rhythm that will start flashes at the tempo, the other one (basic or intro/fill) is lit. After power-on: BASIC 1 and INTRO/FILL IN 1 | (home) | the basic rhythm, the intro/fill rhythm, which of them starts (TAP) | documented; code (power-on selection) |
| S2 | `stopped.pattern-clear` | knob at PATTERN CLEAR. The selected rhythm is lit **without flashing** | MODE=PATTERN CLEAR | which rhythm CLEAR will erase | documented; inferred (emulator run) |
| S3 | `stopped.write-1` | knob at 1st PART. The selected rhythm flashes, nothing else is lit | MODE=1st PART | which rhythm will be written | documented; inferred (emulator run) |
| S4 | `stopped.write-2` | knob at 2nd PART. Otherwise as 1st PART, the part lamp too: it shows the part being played, not written | MODE=2nd PART | which rhythm will be written | documented; inferred (emulator run) |
| S5 | `stopped.play` | knob at PLAY. The first rhythm of the track flashes | MODE=PLAY | the track; the variations | documented; inferred (emulator run) |
| S6 | `stopped.compose` | knob at COMPOSE. The first rhythm of the stored track flashes | MODE=COMPOSE | the track | documented; inferred (emulator run) |
| S7 | `stopped.compose-ready` | knob at COMPOSE. Looks like MANUAL PLAY: one rhythm flashes, one is lit | MODE=COMPOSE, CLEAR | the rhythm the track begins with, or an intro first (TAP); the variations | documented; inferred (emulator run) |
| S8 | `running.manual-play` | a light runs along the steps; the selected rhythms stay lit; the A or B lamp | START/STOP | the next rhythm (takes over at the end of the measure, or at beat 2 if pressed in beat 1); fills (TAP) | documented; code |
| S9 | `running.write-1` | the written steps of the chosen instrument; a light runs along them while the 1st part plays, and turns a written step briefly **dark** | MODE=1st PART, START/STOP | steps 1–16 of the 1st part; its length (CLEAR+STEP); the pre-scale (CLEAR) | documented; code |
| S10 | `running.write-2` | the same for the 2nd part. No running light until the part has a length | MODE=2nd PART, START/STOP | steps 1–16 of the 2nd part; its length (CLEAR+STEP); the pre-scale (CLEAR) | documented; code; inferred (emulator run) |
| S11 | `running.play` | the running light, and which rhythm the track is playing | MODE=PLAY, START/STOP | nothing is stored. A rhythm button replaces a measure this once; another TRACK position takes over when the track repeats | documented; code; inferred (emulator run) |
| S12 | `running.compose-edit` | as `running.play` | MODE=COMPOSE, START/STOP | a rhythm button replaces a measure **in the stored track**; its length can't change | documented; code |
| S13 | `running.compose-record` | as `running.manual-play` | MODE=COMPOSE, CLEAR, START/STOP | the new track: every measure is recorded, automatic fills too | documented; code |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power-on | `stopped.*` | whatever the MODE knob is at. No key held at power-on has a special function | none | documented; code |
| M2 | `stopped.*` | MODE=MANUAL PLAY | `stopped.manual-play` | | none | documented |
| M3 | `stopped.*` | MODE=PATTERN CLEAR | `stopped.pattern-clear` | | none | documented |
| M4 | `stopped.*` | MODE=1st PART | `stopped.write-1` | | none | documented |
| M5 | `stopped.*` | MODE=2nd PART | `stopped.write-2` | | none | documented |
| M6 | `stopped.*` | MODE=PLAY | `stopped.play` | | none | documented |
| M7 | `stopped.*` | MODE=COMPOSE | `stopped.compose` | | none | documented |
| M8 | `stopped.manual-play`, `stopped.write-1`, `stopped.write-2`, `stopped.play` | START/STOP | `running.=` | | pedal; DIN pin 1 | documented |
| M9 | `stopped.compose` | START/STOP | `running.compose-edit` | without pressing CLEAR first | pedal; DIN pin 1 | documented; code |
| M10 | `stopped.compose-ready` | START/STOP | `running.compose-record` | records over the old track from measure 1 | pedal; DIN pin 1 | documented; code |
| M11 | `stopped.pattern-clear` | START/STOP | same | nothing plays, but the press is remembered: the unit **starts as soon as MODE is turned** to anything else | pedal; DIN pin 1 | code (`0x37C`, `0x381`); documented (the latch); inferred (emulator run) |
| M12 | `running.*` | START/STOP | `stopped.*` | the state the MODE knob is now at | pedal; DIN pin 1 | documented; code |
| M13 | `stopped.pattern-clear` | CLEAR | same | **erases** the selected rhythm (see H1) | none | documented; code |
| M14 | `stopped.compose` | CLEAR | `stopped.compose-ready` | turning MODE to anything but PLAY or COMPOSE cancels it | none | documented; code; inferred (emulator run) |
| M15 | `stopped.play` | CLEAR | same | the next START plays the rhythms you select, like MANUAL PLAY, instead of the track; nothing is stored | none | code; inferred (emulator run) |
| M16 | `running.write-1` | MODE=2nd PART | `running.write-2` | keeps running | none | documented |
| M17 | `running.write-2` | MODE=1st PART | `running.write-1` | keeps running | none | documented |
| M18 | `running.write-1` | MODE=any other | `running.write-2` | the pattern plays on and the panel acts as 2nd PART until STOP. Steps are still stored at PATTERN CLEAR and COMPOSE, not at MANUAL PLAY and PLAY | none | code (`0x3C9`–`0x4FA`); inferred (emulator run) |
| M19 | `running.manual-play` | MODE=PLAY | `running.play` | at the end of the measure; the track starts at measure 1 | none | code (`0x1FB`); inferred (emulator run) |
| M20 | `running.manual-play` | MODE=COMPOSE | `running.compose-edit` | the same at 1st and 2nd PART. **Overwrites memory on the way** (H3) | none | code (`0x280`); inferred (emulator run) |
| M21 | `running.play` | MODE=COMPOSE | `running.compose-edit` | the same at 1st and 2nd PART: the track plays on, but changes are now stored | none | code; inferred (emulator run) |
| M22 | `running.compose-edit` | MODE=PLAY | `running.play` | the track plays on, changes are no longer stored | none | code |
| M23 | `running.play`, `running.compose-edit` | MODE=MANUAL PLAY | `running.manual-play` | from the next measure; the same at PATTERN CLEAR | none | code (`0x1FB`); inferred (emulator run) |
| M24 | `running.manual-play` | MODE=PATTERN CLEAR | same | plays on; CLEAR does nothing, so nothing is erased | none | code; inferred (emulator run) |
| M25 | `stopped.manual-play`, `stopped.compose-ready` | TAP | same | swaps which rhythm starts: the intro or the basic one | pedal; DIN pin 5 | documented; inferred (emulator run) |
| M26 | `running.manual-play`, `running.compose-record` | TAP | same | plays the fill once, from the end of the measure, or from beat 2 if pressed in beat 1 | pedal; DIN pin 5 | documented; code |
| M27 | `running.play`, `running.compose-edit` | TAP | same | a fill, but only if pressed in beat 1; later presses are lost | pedal; DIN pin 5 | code; inferred (emulator run) |
| M28 | `running.write-1`, `running.write-2` | CLEAR+STEP | same | sets the number of steps in that part and stores the pre-scale; written steps stay | none | documented; code (`0x448`–`0x49B`) |
| M29 | `running.write-1`, `running.write-2` | CLEAR | same | stores the PRE SCALE setting with the pattern | none | documented; code (`0x448`–`0x49B`) |

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Play a rhythm | `stopped.manual-play` | press STEP 1–12; if it is lit but not flashing, TAP; START/STOP | documented |
| T2 | Start with an intro | `stopped.manual-play` | pick INTRO/FILL IN 1–4, TAP until it flashes, START/STOP | documented |
| T3 | Write a pattern | `stopped.pattern-clear` | pick the rhythm and variation, CLEAR, MODE=1st PART, START/STOP, set PRE SCALE and press CLEAR to store it, choose an instrument, press steps, START/STOP | documented |
| T4 | Set an odd length | `running.write-1` | hold CLEAR, press the last step | documented |
| T5 | Use more than 16 steps | `running.write-2` | hold CLEAR, press the last step of the 2nd part, then write it | documented |
| T6 | Compose a track | `stopped.compose` | pick the track, CLEAR, pick the first rhythm and the variations, START/STOP, change rhythms as it runs, START/STOP in the last measure | documented |
| T7 | Edit a track | `stopped.compose` | pick the track, **don't press CLEAR or a rhythm**, START/STOP, press the new rhythm at the measure to change | documented; inferred (emulator run: a rhythm pressed first lands on measure 1) |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| H1 | M13 | erases both parts of the pattern at once, with no second question. **A and B share their length**: clearing only A also sets B back to 16 steps with no 2nd part | documented; code; inferred (emulator run) |
| H2 | M10 | records over the old track; past 64 measures it goes on into the **next** track | documented; code |
| H3 | M20 | stop before turning MODE from MANUAL PLAY to COMPOSE or a write position. While running, the number of the playing rhythm is written over measure 1 of the track last used; if no track was used since power-on, the model wrote it over the length of BASIC RHYTHM 1 | code (`0x280`); inferred (emulator run) |
| H4 | Stopping a recording | the measure you stop in becomes the last one. If MODE is turned to PLAY before STOP, the new length is **not stored** | documented; code; inferred (emulator run) |
| H5 | Switching the power | only MANUAL PLAY and PLAY protect the memory; set the knob to one of them before switching off. Roland's service notes name switching on as a risk too, with more protection from serial 020800 | documented |

## Remote navigation

**No.** The MODE knob and the buttons can't be worked from outside, and nothing sends the LEDs or the state out
[code]. Start, stop, tempo and fills can be given through the DIN SYNC socket or the pedal jacks, so a controller can
play whatever the knob was left on. With the rear SYNC switch at INPUT the unit doesn't run on its own [documented].

## Open questions

| ID | Question |
|---|---|
| Q1 | Nothing here has been seen on a unit. The knob turns (M18–M24) and H3 most need it: they come from the code and a software model of the board |
| Q2 | The manual's first walk-through has rhythm 6 flashing at MANUAL PLAY; the code selects rhythm 1 at power-on |
| Q3 | What the MODE switch puts out between two positions, as it turns |


# Roland TR-808: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | TR-808 Owner's Manual (**OM**) | 42-page scan; page numbers in this folder are PDF pages | [Roland's manual archive](https://static.roland.com/assets/media/pdf/TR-808_OM.pdf) | controls and memory protection (p.5–6), outputs, pedals and sync (p.8–9), the first-beat rule (p.11), fills, auto fill and variation (p.13–14), writing, step counts, pre-scale and parts (p.15–20), the rhythm track (p.21–22), specifications (p.24) |
| D2 | TR-808 Service Notes (**SN**) | first edition 15 Jun 1981; this scan carries the 1983 and 1986 reprint marks; 16 pages, printed page = PDF page | [synthfool](http://www.synthfool.com/docs/Roland/TR_Series/TR808/TR808_service_manual.pdf) | specifications (p.1); CPU pins, interrupt and scan (p.3); RAM map, Fig. 4, and the trigger (p.4); tempo, sync and power-on (p.5); voices (p.5–7); the main-board schematic: ports, encoder diode matrices, DIN wiring (p.8); RAM backup (p.13); adjustments and voice table (p.14); production changes (p.15); parts (p.16) |
| D3 | TR-808 schematic sheets | six scanned sheets | [synthfool TR808 folder](http://www.synthfool.com/docs/Roland/TR_Series/TR808/) | cross-checking the main-board drawing |
| D4 | NEC Microcomputer data book | 1982; the uPD650 on printed pp.161–162 | [a copy on notebook.zoeblade.com](https://notebook.zoeblade.com/Downloads/Documentation/NEC/Microcomputer_data_book_1982.pdf) | the CPU: ROM and RAM size, pins, the TEST pin, instruction timing |
| D5 | Kenton TR-808 MIDI retrofit instructions | June 2025 | [Kenton](https://kentonuk.com/wp-content/uploads/2025/06/TR882000-20250619.pdf) | the retrofit's behaviour (comparison only) |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size (bytes) | SHA-256 | Where from |
|---|---|---|---|---|
| B1 | TR-808 program, NEC uPD650C-**085** mask ROM | 2,048 | `3d8814f6cf9fb93c2196590d5dee84a2466454a46dd7c5b24a0e36c3469a3860` | a community dump: MAME's ROM set lists it as `d650c-085.ic4` (CRC32 `06f0c405`, SHA-1 `eddac7af6396c3f220914d9cad2c9e398872b034`), in [MAME's TR-808 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) since 0.238. The copy read here matches MAME's CRC32 and SHA-1 |
| B2 | TR-606 program, NEC uPD650C-128 mask ROM (comparison only) | 2,048 | `4c1041440e19d7dbf60bd42cbb93a66e6c75da5ca2c6b392ae59f6abfe7d29d0` | a community dump: MAME's ROM set lists it as `d650c-128.ic4` in [MAME's TR-606 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr606.cpp) (CRC32 `eee88f80`, SHA-1 `ae605ce2b95adc2e0bacde3cd7ed0f39ac88b981`); the copy read here matches |

Roland never issued either program as a file. No firmware image, decoded image or dump is included in this
repository.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | a small uCOM-43 disassembler written for this read, ported from [MAME's uCOM-4 disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the listing, cross-references and port uses. Checked against MAME's own disassembler, compiled from source, on all 65,536 opcode / next-byte pairs: they agree |
| T2 | a uCOM-43 instruction emulator written for this read, with [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) instruction semantics and cycle counts, the interrupt and the timer | running the stock program |
| T3 | a software model of the 808 main board around T2: panel matrix and encoders, the four status lines, the tempo clock, the four RAM chips, the MODE switch's write cut, a log of the trigger line | every result tagged "inferred (emulator run)" |
| T4 | a second, independent linear decoder built from [MAME's uCOM-4](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) opcode table (not from T1) | re-deriving the findings |
| T5 | Ghidra | **not usable**: Ghidra has no uCOM-43 processor module, and no SLEIGH module for the uCOM-4 family was found |

## Prior art

| ID | Project / write-up | What it covers |
|---|---|---|
| R1 | [MAME `roland_tr808.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr808.cpp) | a skeleton driver: the ROM name and hashes, the CPU clock, the interrupt period. The 606 driver beside it lists the TR-606 image |
| R2 | [MAME uCOM-4 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/ucom4) (BSD-3-Clause) | the uCOM-4 family CPU core and disassembler; T1, T2 and T4 are built from it |
| R3 | [bjornlustic/SuperOS-808](https://github.com/bjornlustic/SuperOS-808) (read at commit `60ea50c5`) | replacement firmware on an AT90USB1286 board in the uPD650C socket, with a uCOM-43 emulator of the stock program used to measure stock behaviour: the socket pin map, encoder codes, scan driver, emulator notes. Our reading differs on three points, each stated where it arises: which status bit is FILL IN ([midi-documented.md](midi-documented.md) X1), whether a scan slot zeroes a full key cell ([midi-undocumented.md](midi-undocumented.md) P3), and a three-sample debounce (P2) |
| R4 | [Tubbutec: TR-808 timing, groove and jitter](https://tubbutec.de/blog/tr-808-timing-groove-and-jitter/) | a measured clock-to-trigger latency and jitter on real 808s ([midi-documented.md](midi-documented.md) X7) |
| R5 | [Tubbutec TR-8oh8](https://tubbutec.de/tr-8oh8/) | a replacement CPU with MIDI |
| R6 | [Kenton TR-808 MIDI retrofit](https://kentonuk.com/product/roland-tr-808-midi-retrofit-kit/) | a MIDI retrofit board that drives the DIN sync lines |
| R7 | [sunflowr/recpu](https://github.com/sunflowr/recpu) (RE-CPU) | a D650C replacement for the TB-303, TR-606 and TR-808 that emulates the original program |
| R8 | [lmiori92/ucom43-tools](https://github.com/lmiori92/ucom43-tools) | a uCOM-43 disassembler, a uPD553 ROM dumper through the TEST pin (and the finding that TEST mode outputs ROM bytes and runs no code), and NEC's uCOM-43 users' manual |
| R9 | [notebook.zoeblade.com, uPD650](https://notebook.zoeblade.com/UPD650.html) and [TR-808](https://notebook.zoeblade.com/TR-808.html) pages | the uPD650 mask codes of the TR-606, TR-808 and TB-303; technical notes and links |
| R10 | [MikeDX/uCOM43-dev](https://github.com/MikeDX/uCOM43-dev) | a uCOM-43 disassembler, assembler and decompiler (not used for the findings) |
| R11 | [pcornier/ucom43](https://github.com/pcornier/ucom43) | a Verilog uCOM-43 core (not used for the findings) |
