# TT-606: documented MIDI implementation

What Cyclone Analogic document for RezOSDrum v1.0 (the manual's MIDI chapter and implementation chart), restated in
our own words, and where the unit differs.

## Sources

| ID | Document | Covers |
|---|---|---|
| A1 | Cyclone Analogic, *TT-606 / TT-78 manual* (RezOSDrum v1.0) | Lesson 20 (MIDI, channels, filtering), the MIDI implementation chart (pp. 52–55), the rear panel |

Details in [sources.md](https://wiki.jamtronix.com/tt606/sources/index.md).

## Conventions

All rows: documented (A1), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| V1 | Ports | DIN MIDI IN; DIN MIDI OUT that becomes THRU with a rear switch; no USB |
| V2 | Channels | IN and OUT channels set separately, 1–16 (FUNC + MIDI IN / MIDI OUT, then a step key); CLEAR instead of a channel ignores (or stops sending) notes and CCs. Clock and sync ignore the channel setting |
| V3 | Mode | 4 (Omni off, mono) |

## Messages

### Notes

All rows: documented (A1), unless a row says otherwise.

| ID | Voice | Note (manual) |
|---|---|---|
| N1 | BD | 36 |
| N2 | SD | 38 |
| N3 | LT / HT | 43 / 48 |
| N4 | CY | 51 |
| N5 | OH / CH / CH+OH | 46 / 42 / 44 |
| N6 | RS / CP | 37 / 39 (but see D1) |

Velocity 1–111 is a normal hit, 112–127 an accent; sent as 64 (normal) and 127 (accent).

### Control changes (received; the "tone" ones also sent)

All rows: documented (A1), unless a row says otherwise.

| ID | CCs | Function |
|---|---|---|
| C1 | 16 / 17 / 18 | auto-fill interval (0/1/2/4/8/16) / flam time / shuffle |
| C2 | 20, 28, 36, 44, 52–53, 60, 68, 76, 84 | each voice's tone (BD, SD, LT, HT, CY decay and pitch, OH, CH, RS, CP) |
| C3 | per voice, after its tone CC | "nuance" shape (0–31), nuance amount, gate/mute; CY, OH, CH also an instrument select |

### Other messages

All rows: documented (A1), unless a row says otherwise.

| ID | Message | Detail |
|---|---|---|
| O1 | Clock | sent and received; it always follows incoming clock |
| O2 | Start / Stop / Continue | received; Start and Stop sent |
| O3 | Program change, SPP, Song Select | not recognised: it can't be cued to a bar |
| O4 | SysEx | pattern backup and restore, and firmware updates (the format isn't documented: see [midi-undocumented.md](https://wiki.jamtronix.com/tt606/midi-undocumented/index.md)) |

## Where the unit differs from the documents

| ID | Topic | What the unit does | Tag |
|---|---|---|---|
| D1 | **RS and CP notes** | swapped against the chart: **37 plays the clap, 39 the rimshot**, and it sends them that way too | measured 22 Nov 2026 |
| D2 | RS / CP tone CCs | 76 is the rimshot and 84 the clap, as the chart says: not swapped, unlike the notes | measured 12 Dec 2026 |
| D3 | HT tone | the chart labels CC 44 "LT Tone" a second time; it is HT | documented (error); measured 12 Dec 2026 |
| D7 | CC 53 (cymbal pitch) | documented as the cymbal's second tone CC; **nothing audible** changed when it was sent | measured 12 Dec 2026 |
| D8 | Nuance amount at CC value 0 | the manual puts zero nuance depth at the middle of the TONE knob, so whether an amount CC of 0 means off or full depth is open | documented (the knob); not tried |
| D4 | **Clock when idle** | when it receives no clock it **sends its own continuously, even when stopped**. Don't merge its MIDI OUT into another clock source's path | measured 22 Nov 2026 |
| D5 | Clock inside SysEx | because of D4, its SysEx replies arrive with clock bytes (`F8`) interleaved, which a reader must strip (MIDI allows real-time bytes inside SysEx) | measured 22 Nov 2026 |
| D6 | Rear switch | must be on OUT, not THRU, for the unit's SysEx replies to reach a computer | measured 22 Nov 2026 |
