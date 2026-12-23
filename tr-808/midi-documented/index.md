# Roland TR-808: documented MIDI implementation

**None: the TR-808 has no MIDI.** It predates MIDI; the stock unit has no MIDI circuit and its program has no
serial routine (documented: no MIDI in the service notes' circuits or the owner's manual's specifications; code).
This file restates instead what Roland documents for the 808's external control: the **DIN SYNC** socket, the two
pedal jacks and the three trigger outputs, then where the program differs from those documents.

Page references: **OM p.N** is a PDF page of the owner's manual scan, **SN p.N** a page of the service notes (both
linked in [sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md)). "inferred (emulator run)" is explained in the [README](https://wiki.jamtronix.com/tr-808/index.md).

## Sources

- TR-808 Owner's Manual (Roland; 42-page scan): connections and sync on OM p.8–9, specifications on OM p.24.
- TR-808 Service Notes (Roland, first edition June 1981; scan with the 1983 and 1986 reprint marks): the DIN
  wiring on the main-board schematic, SN p.8; tempo and sync circuits, SN p.5; trigger-out specification, SN p.1.

Facts are paraphrased, not quoted. Details in [sources.md](https://wiki.jamtronix.com/tr-808/sources/index.md).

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
