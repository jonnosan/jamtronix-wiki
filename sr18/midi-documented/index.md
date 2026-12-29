# SR18: documented MIDI implementation

What Alesis document in the SR18 reference manual, restated in our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | Alesis, *SR18 Reference Manual* | System Setup pages 1–17 (pp. 45–53), MIDI sync applications (p. 54), the MIDI chart (p. 57), specifications (p. 58) |

Details in [sources.md](https://wiki.jamtronix.com/sr18/sources/index.md).

## Conventions

All rows: documented (SR18 Reference Manual, W1), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | Ports | MIDI IN; one MIDI OUT. Setup p7 (MIDITHRU) merges what arrives at MIDI IN into MIDI OUT. No USB |
| V2 | Channels | one channel per layer (Drums, Perc, Bass): 1–16 or Omni |
| V3 | SysEx | Alesis `00 00 0E`; documented only as a whole-memory dump and restore |

## Messages

### Notes

All rows: documented (SR18 Reference Manual, W1), unless a row says otherwise.

| ID | Item | Detail |
|---|---|---|
| N1 | Receive | per layer: off, on (linear), or on with a boosted velocity curve (for controllers with limited velocity). All 127 velocities respond |
| N2 | Transmit | per layer on/off |
| N3 | Default map | Drums pads 1–12: 36, 38, 37, 42, 44, 46, 48, 47, 41, 49, 51, 53. Perc: 60, 61, 63, 64, 62, 75, 67, 68, 65, 66, 69, 80. Bass (fixed): 48–59 |
| N4 | Remapping | Drums and Perc notes reassignable, globally (all patterns) |
| N5 | Multi-drumset map | notes 0–119 = 12 pads × 10 User Drum Sets (pad 1 of each on a C); no MIDI recording into patterns while on |
| N6 | Pitch bend | Bass only |

### Other messages

All rows: documented (SR18 Reference Manual, W1), unless a row says otherwise.

| ID | Message | Detail |
|---|---|---|
| P1 | Program change | selects the Drum Set (setup option), also during playback. Bank select: MSB 0, LSB 0 = preset kits, LSB 1 = user kits |
| P2 | Control change | none listed |
| P3 | Clock | in (CLOCK IN) and out (CLOCKOUT). With both on, it generates its own clock that follows the incoming one; clock is never passed through. 30–300 BPM internally, 96 ppq |
| P4 | Song Position Pointer | chart: sent, not recognised (its remark: output only); the specifications say clock with SPP |
| P5 | Song Select | chart: sent, not recognised |
| P6 | Real-time commands | chart: neither sent nor recognised |
| P7 | STOP pressed twice | MIDI panic, internally and out of MIDI OUT |
| P8 | SysEx dump | Setup page 17 "SEND OUT MIDI?" sends all patterns and songs. Restore: power on holding SAVE/COPY, then send the file; it overwrites all patterns and songs |

## Where the unit differs from the documents

| ID | Topic | What the unit or its firmware does | Tag |
|---|---|---|---|
| D1 | **Start, Stop, Continue** | received, **only with CLOCK IN on**: they start, stop or continue the current pattern or song; Continue only while stopped. Start was seen on a unit: it starts when a recorder on its MIDI IN presses PLAY. The SR18 also sends them. The chart marks real-time commands as neither sent nor recognised | code; measured 26 Nov 2026 (Start) |
| D2 | **Song Position Pointer** | **received**, with CLOCK IN on and **only while stopped**: in a song it finds the step and the offset in it; in a pattern it takes the position modulo the pattern's length (so on a one-bar pattern a locate can look like nothing happened). The chart says it is sent only. An owner recalls it following SPP in Song mode but not in Pattern mode, which the modulo would explain. Seen on a unit: stopped on a pattern, `F2 06 00` placed it at tick 144 (6 × 24) and `F2 28 00` at 960; with CLOCK IN off it was ignored | code; measured 21 Dec 2026 (pattern mode; the wrap at the pattern's end and Song mode not tested); reported |
| D3 | Notes and program change | the chart marks note numbers, velocity and program change as not recognised; the body text says they are, and the code receives all three (below) | documented (body text over chart); code |
| D4 | MIDI panic on the wire | CC 123 (All Notes Off) and CC 120 (All Sound Off), value 0, on **all 16 channels** (32 messages) | code (image 0x4C5F2); measured 15 Dec 2026 |
| D5 | SysEx | the chart says SysEx is recognised only in RESTORE mode. The firmware accepts **six** commands, two of them ungated: see [midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md) | code |
| D6 | **Control change** | **only CC 0 and CC 32 are read**, as a 14-bit bank per channel for Program Change; every other CC is ignored. No NRPN/RPN (CC 98 appears nowhere in the image), no CC to parameter, no CC to transport | code |
| D7 | Program change | selects the drum set (drums and perc) or bass program for **every layer whose channel matches**, when the bank is 0 (preset) or 1 (user); a bank of 2 or more is ignored. **It selects kits only, never a pattern or a song.** Gated by Setup p8 | code |
| D8 | **Song Select** | **ignored**: parsed and dropped. Nothing selects a pattern or song over MIDI. The chart also marks it as sent; no transmit path sends it | code |
| D9 | **MTC quarter frame (`F1`)** | **a firmware bug: taken as a Program Change on channel 2.** The receive state machine rests in the program-change state after an `F1` status, so the data byte runs the program-change action with the status byte's low nibble (1) as the channel. With PROG CHANGE on and a layer listening on channel 2 or Omni, a quarter frame changes that layer's kit to the frame's data value. Seen on a unit: drums on channel 2, `F1 26` selected kit 38; with PROG CHANGE off, nothing. A further lone data byte after it did **not** act again, so there is no running status into it: each quarter frame is one kit change. The MTC action itself is unreachable | code; measured 21 Dec 2026 |
| D10 | Program change transmit | the chart lists program change as sent; no transmit path sends one | code |
| D11 | Setup changes | lost at power-off unless saved (SAVE/COPY + REC) | documented |
| D12 | Setup page 1's channel | governs **transmit as well as receive**: moving a layer's channel moved its transmitted notes. The manual describes the page in terms of reception only | measured 15 Dec 2026 |
| D13 | Device Inquiry | not answered | measured 15 Dec 2026 |

### How the firmware handles each received message

All read from the code; **runtime** addresses. A UART interrupt fills a 256-byte ring (`0x42F1C0`) and the main loop
drains it one byte per pass (`0x4354`). Real-time bytes are taken out there, before any parsing. Everything else goes
to one running-status state machine (`0x3FA0`, `midi\midi.c`): a status byte is classified into a type, a 32-state ×
16-type transition table at `0x401070` gives the next state, and the 33-entry table at `0x42540C` is the switch on
that state. Both tables are fixed data, not built at run time. Each action posts a message on the firmware's message
bus, and the subsystems listening for that message act on it.

All rows: code (the receive state machine and its tables), unless a row says otherwise.

| ID | Received | What the SR18 does | Gate |
|---|---|---|---|
| R1 | Note on (`9n`, velocity > 0) | for each layer whose channel and note-receive setting match (`0xED9A`): applies that layer's velocity curve (`0xEE82`); drums and perc find the **pad** whose note matches (NOTE MAP normal) or take kit = note ÷ 12, pad = note mod 12 for notes below 120 (multi-drumset); bass plays the note. The hit plays, and is recorded when recording or entered at the cursor in step edit | per-layer channel, Setup p2 |
| R2 | Note off, or note on with velocity 0 | a note-off for each matching layer | as R1 |
| R3 | Poly pressure (`An`), channel pressure (`Dn`) | nothing | — |
| R4 | Control change (`Bn`) | CC 0 and CC 32 kept as the channel's bank (`0x42EBFC`); everything else ignored (D6) | — |
| R5 | Program change (`Cn`) | kit or bass program selection, as D7 (`0xF6F2`, `0xA9A8`) | Setup p8 (`0x42EED7`) |
| R6 | Pitch bend (`En`) | a bend for the bass voices, if the bass layer's channel matches | bass channel |
| R7 | Clock `F8` | advances the sequencer 4 ticks (96 ppq) | CLOCK IN on, and only after a Start or Continue |
| R8 | Start `FA`, Continue `FB`, Stop `FC` | transport for the current pattern or song player (`0x15276`, `0x1534E`, `0x1530E`); Continue only while stopped. **After a Start the sequencer waits for `F8`** (transport state `0x42F0B4` = 1) and never falls back to its own tempo, even if CLOCK IN is then switched off: running, display frozen, silent until clock arrives [measured 19 Dec 2026] | CLOCK IN on (`0x42EED4`); with it off all three are ignored |
| R9 | Song Position Pointer `F2` | position in 16ths × 24 ticks; locates the song (`0x10C6C`) or the pattern, modulo its length (`0x932E`) | CLOCK IN on, only while stopped |
| R10 | Song Select `F3` | nothing | — |
| R11 | MTC quarter frame `F1` | the program-change action on channel 2 (D9) | as R5 |
| R12 | Tune Request `F6`, undefined `F4`/`F5`, `F9`/`FD`, Active Sensing `FE`, System Reset `FF` | nothing | — |
| R13 | SysEx `F0`…`F7` | fed byte by byte to the SysEx parser ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)) | — |

**Velocity curve V2** (Setup p2, "ON V2"): a velocity *v* above 50 becomes 50 + (*v* − 50) × 77/38, capped at 127;
V1 passes velocity through [code].

**MIDITHRU** (Setup p7, flag `0x42EED6`) is a software merge: every received message is retransmitted as parsed,
real-time bytes at once and SysEx after its `F7` (from a 64 KB buffer). It echoes the messages that are otherwise
ignored too [code].

**What it transmits** [code]: there is one routine that writes the UART (`0x1569C`), and its callers are: notes
from the sequencer and the pads on each layer's channel, with their timed note-offs; bass pitch bend; MIDI panic (D4);
clock, Start, Stop, Continue and SPP; the MIDITHRU echo; and SysEx — the backup, and a `07` property batch from the
hidden effect-edit pages ([midi-undocumented.md](https://wiki.jamtronix.com/sr18/midi-undocumented/index.md)). **Nothing sends the display, key
events, program changes or any state on request.** The panel's own buttons send nothing; striking pads sends notes
when that layer's transmit is on [measured 15 Dec 2026].

## Factory defaults, measured on a reset unit (15 Dec 2026)

The manual states **no defaults** for any of this. These were read off a unit immediately after a factory reset
(SAVE/COPY + ERASE held at power-on), by striking every pad and capturing what it sent. The firmware's defaults
routine writes the same values ([file-formats.md](https://wiki.jamtronix.com/sr18/file-formats/index.md), the saved setup) [code].

| ID | Setting | Factory value | Tag |
|---|---|---|---|
| F1 | Transmit enables, all three layers | **OFF** — a factory-fresh unit sends no notes at all until they are switched on | measured 15 Dec 2026 |
| F2 | Drums MIDI channel | **10** | measured 15 Dec 2026 |
| F3 | **Perc MIDI channel** | **10 — the same as Drums** | measured 15 Dec 2026 |
| F4 | Bass MIDI channel | **1** | measured 15 Dec 2026 |
| F5 | Drums pad map | 36, 38, 37, 42, 44, 46, 48, 47, 41, 49, 51, 53 — **matches the documented default** (N3) | measured 15 Dec 2026 |
| F6 | Perc pad map | 60, 61, 63, 64, 62, 75, 67, 68, 65, 66, 69, 80 — **matches the documented default** (N3) | measured 15 Dec 2026 |
| F7 | Pad map order | positions 1–6 are the **bottom** row, 7–12 the top, for both layers | measured 15 Dec 2026 |

- **F3 is worth knowing before anything else.** Perc ships on the drums' channel, with nothing on the panel to
  warn you, so perc hits arrive indistinguishable from drum hits and a capture looks nonsensical until one layer
  is moved. Setup page 1 sets each layer's channel separately.
- **The Bass pads do not send the documented 48–59.** The firmware's bass pad table is 52–63 (bottom row 53, 55, 57,
  59, 60, 62; top row 52, 54, 56, 58, 61, 63), moved by octaves with the octave setting [code]. A factory-reset unit
  sent exactly that table an octave down: 40, 42, 44, 46, 49, 51 on the top row, 41 and 50 at the bottom corners
  [measured 15 Dec 2026; that the octave setting was −1 is inferred]. The saved setup has a bass pad map field, but
  the firmware does not use it [code].
