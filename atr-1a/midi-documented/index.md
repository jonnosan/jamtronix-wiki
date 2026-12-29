# Antares ATR-1a Auto-Tune: documented MIDI implementation

The ATR-1a has a MIDI In and nothing else: it sends nothing, so every message below is received only. Antares's
owner's manual describes the MIDI pages of the System menu, the controllers they assign, a SysEx set for mode, bypass
and whole parameter records, worked examples of those records and a MIDI chart. Everything below is restated from that
manual unless a row says otherwise. The ATR-1 takes SysEx for nearly all its parameters too (reported:
[Sound On Sound, October 1998](https://www.soundonsound.com/reviews/antares-atr1)); whether its set is the same is
not known.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | ATR-1a owner's manual, Rev 1.0, 54 pages: the System Edit MIDI pages, the SysEx formats and examples appendix, the MIDI chart (headed version 1.13) ([barryrudolph.com](https://www.barryrudolph.com/recall/manuals/antaresatr-1.pdf)) | October 2000 | documented |
| R2 | Sound On Sound reviews of the ATR-1 ([October 1998](https://www.soundonsound.com/reviews/antares-atr1)) and ATR-1a ([July 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) | 1998, 2001 | reported |

Details in [sources.md](https://wiki.jamtronix.com/atr-1a/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | one receive channel, 1–16 or OMNI, on MIDI page 1; controllers count only on that channel | documented |
| N2 | SysEx frame | `F0 00 01 26 dd mm … F7`: `00 01 26` is the Antares ID, `dd` the SysEx device number 0–15 set on MIDI page 5, `mm` the message number | documented |
| N3 | Device number | must match the unit's; sixteen units can be told apart on one cable | documented |
| N4 | Record length | the three record messages carry a length byte after `mm`: `0E` (14) system, `1F` (31) program, `22` (34) song; it counts the data bytes that follow | documented; the count checked against the field lists (inferred) |
| N5 | Values | one value per byte, 7-bit, no nibble packing, no checksum; names are ASCII from `20` to `7F`, 13 characters | documented |
| N6 | Range checks | none: an out-of-range value gives unpredictable results | documented |
| N7 | Pacing | at least 200 ms after each system, program or song record, while the unit writes its EEPROM | documented |
| N8 | Replies | none; there is no MIDI Out, so no dumps, no handshake and no identity reply | documented |

## Messages

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 00 01 26 dd 00 F7` | Program mode | R1 | documented |
| X2 | `F0 00 01 26 dd 01 F7` | Song mode; the manual's example is device 3: `F0 00 01 26 03 01 F7` | R1 | documented |
| X3 | `F0 00 01 26 dd 02 F7` | bypass on | R1 | documented |
| X4 | `F0 00 01 26 dd 03 F7` | bypass off | R1 | documented |
| X5 | `F0 00 01 26 dd 04 0E` + 14 bytes + `F7` | system record (next table); used at once | R1 | documented |
| X6 | `F0 00 01 26 dd 05 1F` + 31 bytes + `F7` | program record (below); stored in EEPROM, in effect when the program is next selected | R1 | documented |
| X7 | `F0 00 01 26 dd 06 22` + 34 bytes + `F7` | song record (below); stored in EEPROM, in effect when the song is next selected | R1 | documented |

A program or song record does not change the mode. To hear a stored record, select the mode (X1 or X2) and then send a
program change for that number (documented).

### System record

The 14 data bytes of X5, in order.

| ID | Byte | Field | Values | Tag |
|---|---|---|---|---|
| Y1 | 1 | MIDI channel | 1–16; 0 = OMNI | documented |
| Y2 | 2 | Sustain pedal followed | 0 off, 1 on | documented |
| Y3 | 3 | Program change received | 0 off, 1 on | documented |
| Y4 | 4 | Note mode (MIDI notes are the scale) | 0 off, 1 on | documented |
| Y5 | 5 | Pitch bend received | 0 off, 1 on | documented |
| Y6 | 6 | Mod wheel to vibrato depth | 0 off, 1 on | documented |
| Y7 | 7 | Footswitch | 0 bypass, 1 step | documented |
| Y8 | 8 | Speed controller | 14–31; 13 = off | documented |
| Y9 | 9 | Vibrato rate controller | 14–31; 13 = off | documented |
| Y10 | 10 | Vibrato delay controller | 14–31; 13 = off | documented |
| Y11 | 11 | Step by controller 96 | 0 off, 1 on | documented |
| Y12 | 12 | Sensitivity | 1–25 (the panel offers 0–25) | documented |
| Y13 | 13 | Detune amount | 0–100 cents | documented |
| Y14 | 14 | Detune direction | 0 sharp, 1 flat | documented |

Bass mode, the LCD contrast, the device number itself and the owner message are not in the record (documented by
their absence from the list).

### Program record

The 31 data bytes of X6, in order.

| ID | Byte | Field | Values | Tag |
|---|---|---|---|---|
| P1 | 1 | Program number | 1–50 | documented |
| P2 | 2 | Speed | 0–25; 0 is the fastest | documented |
| P3 | 3–14 | Scale, one byte per note from C up to B | 0 removed (Blank), 1 tune, 2 bypass | documented |
| P4 | 15 | Vibrato wave | 0 off, 1 sine, 2 square, 3 saw | documented |
| P5 | 16 | Vibrato depth | 0–100 cents | documented |
| P6 | 17 | Vibrato rate | 1–97, tenths of a hertz (0.1–9.7 Hz) | documented (the appendix says seconds; the Vibrato page gives hertz) |
| P7 | 18 | Vibrato delay | 0–25, a step of the delay table (V1 to V26) | documented |
| P8 | 19–31 | Name | 13 ASCII characters | documented |

### Song record

The 34 data bytes of X7, in order.

| ID | Byte | Field | Values | Tag |
|---|---|---|---|---|
| G1 | 1 | Song number | 1–20 | documented |
| G2 | 2 | Speed | 0–25; overrides the programs' own | documented |
| G3 | 3 | Vibrato wave | 0 off, 1 sine, 2 square, 3 saw | documented |
| G4 | 4 | Vibrato depth | 0–100 cents | documented |
| G5 | 5 | Vibrato rate | 1–97, as P6 | documented |
| G6 | 6 | Vibrato delay | 0–25, as P7 | documented |
| G7 | 7–19 | Name | 13 ASCII characters | documented |
| G8 | 20–34 | Steps 1–15 | 0 empty; 1–50 a program (its scale only); `7C` bypass; `7D` loop to step 1; `7E` end (bypass, stop stepping); `7F` link to the next song | documented |

### Vibrato delay table

The delay that each value of P7 and G6 gives (the panel's Dly field shows the milliseconds).

All rows: documented (the manual's vibrato delay table), unless a row says otherwise.

| ID | Value | Delay, ms | Value | Delay, ms |
|---|---|---|---|---|
| V1 | 0 | 0 | 13 | 510 |
| V2 | 1 | 10 | 14 | 600 |
| V3 | 2 | 20 | 15 | 710 |
| V4 | 3 | 45 | 16 | 830 |
| V5 | 4 | 70 | 17 | 970 |
| V6 | 5 | 100 | 18 | 1140 |
| V7 | 6 | 140 | 19 | 1340 |
| V8 | 7 | 190 | 20 | 1575 |
| V9 | 8 | 230 | 21 | 1850 |
| V10 | 9 | 270 | 22 | 2170 |
| V11 | 10 | 315 | 23 | 2550 |
| V12 | 11 | 370 | 24 | 3000 |
| V13 | 12 | 435 | 25 | 3500 |

The manual's table says it is for the controller values too, so a controller set for vibrato delay presumably uses
the same 26 steps (inferred).

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on and off, any note | with Note mode on, the notes held at each moment are the scale, replacing the program's; with no note held all audio passes uncorrected; on the Make Scale page, each note played is added to the program's scale | R1 | documented |
| C2 | Sustain pedal (controller 64) | with Sustain on, notes held when the pedal goes down stay in the scale until the pedal or the note is released, whichever is later | R1 | documented; the number inferred (the manual names the pedal, not the number) |
| C3 | Mod wheel (controller 1) | scales the vibrato from none to the depth set in the program or song; needs a depth above 0 and a wave | R1 | documented; the number inferred |
| C4 | Pitch bend | ±200 cents, on top of correction, vibrato and detune; switched on MIDI page 2 | R1 | documented |
| C5 | A controller from 14 to 31 | overrides the speed while the program or song is active (MIDI page 3) | R1 | documented |
| C6 | A controller from 14 to 31 | overrides the vibrato rate (MIDI page 4) | R1 | documented |
| C7 | A controller from 14 to 31 | overrides the vibrato delay (MIDI page 4) | R1 | documented |
| C8 | Controller 96, data increment | steps to the next program (Program mode) or the next non-empty song step (Song mode); switched on MIDI page 3 | R1 | documented |
| C9 | Program change 1–50 | selects that program, in Program mode | R1 | documented |
| C10 | Program change 1–20 | selects that song, in Song mode; numbers outside the range do nothing | R1 | documented |

The scaling of C5 to C7 (how a controller value maps to the speed, rate or delay) is not stated, apart from the delay
table's note above.

### Not recognised

| ID | Message | Tag |
|---|---|---|
| Z1 | Aftertouch (poly or channel), mode messages, local, all notes off | documented (chart) |
| Z2 | System common (song position, song select, tune request) | documented (chart) |
| Z3 | System real time (clock, start, stop), active sensing, reset | documented (chart) |

## Where the unit differs from the documents

Nothing has been tried on a unit. Within the manual itself: the start-up screen shows version 1.3 and the chart is
headed 1.13; the vibrato rate is given in seconds in the SysEx appendix and in hertz on its page; and the panel's
sensitivity starts at 0, the SysEx record's at 1 (documented).
