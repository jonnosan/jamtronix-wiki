# Yamaha TX16W: documented MIDI implementation

Yamaha's owner's manual gives a MIDI chart and the panel settings that govern MIDI; it does not give the SysEx layout. It says that
programmers writing editors could ask Yamaha for it. No copy of that document was found in public archives.

## Sources

The TX16W owner's manual (English), with its MIDI implementation chart, version 1.0, dated 24 Oct 1987; a copy is on
[polynominal.com](https://www.polynominal.com/yamaha-tx16w/). Details in [sources.md](https://wiki.jamtronix.com/tx16w/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `43` (Yamaha's ID in the MIDI specification). No TX16W message layout using it was found | documented (the ID); the layout not found |
| N2 | Device number | System Setup, job 6: off, 1–16 or all. It sets the channel SysEx is received on and the channel bulk dumps go out on; with "all", dumps go out on channel 1 | documented |
| N3 | Memory protect | System Setup, job 7. Must be off to store edits or to receive bulk data; it is off after power-on | documented |
| N4 | Receive channels | each of the up to 16 voices of a performance has its own receive channel | documented |
| N5 | Basic mode | the chart lists OMNI on by default, channel 1–16 or OMNI selectable; nothing is transmitted except bulk data | documented |

## Messages

### Channel messages (receive only)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, note off | notes 0–127 accepted, 19–108 sound; velocity on note on only | chart | documented |
| D2 | Channel aftertouch | received | chart | documented |
| D3 | Pitch bend | up to 12 semitones, 9-bit resolution, when the pitch-bend switch is on | chart | documented |
| D4 | Control changes 1, 2, 4, 7, 64, 96, 97 | modulation wheel, breath, foot, volume, sustain, data increment and decrement; the numbers can be reassigned (System Setup, job 4), each class switched on or off (job 3) | chart; manual | documented |
| D5 | Program change 0–127 | selects one of the 32 performances: a table (job 5) or, with the table off, the number taken in turns of 32 | chart; manual | documented |
| D6 | Active sensing | received | chart | documented |
| D7 | Clock, start, stop, song position, song select, tune, local, all notes off, reset | not recognised | chart | documented |

### System exclusive

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | Front-panel switch messages | exist, in and out; format not given | manual (MIDI dump job) | documented (existence only) |
| E2 | Parameter changes | exist; format not given | manual | documented (existence only) |
| E3 | Bulk data of the voices and other memories | sent by Utility, job 7, MIDI Dump, to another TX16W; received with protect off | manual; chart | documented (existence only) |
| E4 | Wave data | sent as a MIDI Sample Dump Standard dump, with the standard's handshake | manual; chart note 4 | documented |

The sample dump messages are the universal ones (`F0 7E …`); their layout is in the MIDI specification and, as the first instrument to use them
shipped them, on the [Prophet 2002](https://wiki.jamtronix.com/prophet-2002/midi-documented/index.md#sample-dump-standard) page.

## Where the unit differs from the documents

Nothing was tried on a unit. With Typhoon loaded instead of Yamaha's OS, the MIDI handling is Typhoon's: see
[midi-undocumented.md](https://wiki.jamtronix.com/tx16w/midi-undocumented/index.md#messages).
