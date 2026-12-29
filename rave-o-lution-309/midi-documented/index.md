# Quasimidi Rave-O-Lution 309: documented MIDI implementation

Quasimidi's German owner's manual gives the channel layout, the System/MIDI settings, a list of the controllers the
unit sends and receives, the three dump functions and a MIDI implementation chart. Its SysEx section is not in the only
copy found: the owner who retyped the manual in 2001 says he left it out (reported: [the retyped manual's foreword](https://www.vintagesynth.com/sites/default/files/2017-05/309Man.pdf)).
No English manual was found. Everything below is restated from the German manual unless a row says otherwise.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | Rave-O-Lution 309 Bedienungs-Anleitung (German owner's manual), as scanned and retyped by an owner, without its safety, SysEx and warranty pages ([Vintage Synth Explorer](https://www.vintagesynth.com/sites/default/files/2017-05/309Man.pdf)) | manual 1997; transcription 16 Sep 2001 | documented |
| R2 | Sound On Sound review ([May 1997](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309)) and upgrades article ([December 1997](https://www.soundonsound.com/node/4922609)) | 1997 | reported |

Details in [sources.md](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | one per section, five in a row from the System channel: kick on the System channel, then snare, hi-hat, percussion, bass/lead. Factory System channel 1, so channels 1 to 5 | documented |
| N2 | Channel 10 | not used for drums unless the System channel puts a section there | documented (by the rule in N1); reported ([Sound On Sound](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309)) |
| N3 | Mode | the chart lists a multi mode, called 3b; mode messages are neither sent nor recognised | documented |
| N4 | SysEx | sent and received only as the dump functions (chart footnote); the message format is not in the copy found | documented |
| N5 | Maker ID | not documented in the copy found; a forum example starts `F0 3F` (see [midi-undocumented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-undocumented/index.md#messages)) | reported ([Cycling '74 forum](https://cycling74.com/forums/raveolution-309-sysex)) |

## Messages

### System/MIDI settings

Eight pages of the System edit menu (EDIT, page 4, [System]) set what is sent and received.

| ID | Page | Setting | Effect | Source | Tag |
|---|---|---|---|---|---|
| Y1 | 1 | Sys.Chan | the System channel, 1–16; moves all five section channels (N1) | R1 | documented |
| Y2 | 2 | Local | OFF parts the panel and sequencer from the sound engine: they go to MIDI OUT only | R1 | documented |
| Y3 | 3 | MidiSync | INT or EXT; on EXT the unit starts, stops and takes its tempo only from incoming clock | R1 | documented |
| Y4 | 4 | RxPrgChg | receive program changes on or off | R1 | documented |
| Y5 | 5 | RxParam | receive sound-parameter controllers on or off | R1 | documented |
| Y6 | 6 | TxPrgChg | send program changes on or off | R1 | documented |
| Y7 | 7 | TxParam | send sound-parameter controllers on or off | R1 | documented |
| Y8 | 8 | TxClock | send MIDI clock on or off; on at the factory | R1 | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, off | notes 36–96, on the section's channel; with velocity; note-off velocity not used | R1 (chart) | documented |
| C2 | Pitch bend | sent and received; the chart marks the low bit as recognised but not sent | R1 (chart) | documented |
| C3 | Aftertouch, poly or channel | neither sent nor recognised | R1 (chart) | documented |
| C4 | Program change | selects the section's sound; sending and receiving each switched in System (Y4, Y6) | R1 | documented |
| C5 | Controllers | the sound parameters in the next table, sent from the knobs and received, each way switched in System (Y5, Y7) | R1 | documented |
| C6 | Controllers 120, 121, 123 | all sounds off, reset all controllers, all notes off | R1 | documented |
| C7 | Controller 122 | Local Off below 64, Local On at 64 and above | R1 | documented |

### Sound-parameter controllers

The same numbers on every section's channel; what each does on a drum section is set by that section's parameters.

| ID | Controller | Parameter | Tag |
|---|---|---|---|
| K1 | 1 | mod wheel; by default the LFO's depth on pitch | documented |
| K2 | 5 | glide time | documented |
| K3 | 7 | mix level | documented |
| K4 | 10 | pan | documented |
| K5 | 11 | sound level | documented |
| K6 | 12 | instrument (drum sample) or wave | documented |
| K7 | 14 | tune | documented |
| K8 | 15 | VCF drive | documented |
| K9 | 16 | VCF cutoff | documented |
| K10 | 17 | VCF resonance | documented |
| K11 | 18–21 | EG attack, decay, sustain, release | documented |
| K12 | 22 | EG to VCA (gate) on or off | documented |
| K13 | 23 | EG to VCF amount (envelope modulation) | documented |
| K14 | 24 | velocity to VCF amount | documented |
| K15 | 25 | accent (velocity response) | documented |
| K16 | 26 | LFO depth | documented |
| K17 | 27 | LFO wave, five shapes: sine, saw up, saw down, square, random | documented |
| K18 | 28 | LFO rate, up to 10 Hz | documented |
| K19 | 29–31 | LFO to VCO pitch, to VCF, to VCA | documented |
| K20 | 64 | hold pedal | documented |
| K21 | 91, 93 | effect 1 send, effect 2 send | documented |

The chart also marks controllers 64 and 65 in the 32–63 row, which looks like a misprint for the hold pedal (inferred).

### Dumps

Reached with WRITE (labelled DUMP too), then PAGE to the page, then F1 to send.

| ID | Write page | Dump | Holds | Tag |
|---|---|---|---|---|
| D1 | 7 | Send Temp | the settings in use: the selected pattern and the current sound settings | documented |
| D2 | 8 | Send Sounds | the whole sound memory of every section | documented |
| D3 | 9 | Send Songs | the whole song memory | documented |
| D4 | — | receiving | a recorded dump is played back into MIDI IN; no receive page or switch is described | documented |

### System and real-time messages

| ID | Message | Function | Tag |
|---|---|---|---|
| T1 | `F8` clock | sent (switchable, Y8) and received on EXT sync (Y3) | documented |
| T2 | `FA`, `FC` and the other real-time commands | sent and received, switchable in System | documented |
| T3 | Song position pointer | not recognised (chart); OS 2.0 recognises it when synced | documented; reported ([Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| T4 | Song select, tune request | neither sent nor recognised | documented |
| T5 | Active sensing, system reset | neither sent nor recognised | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The chart predates OS 2.0, which added song position pointer (T3) and lets a track play
the internal sound and MIDI OUT together, where the first OS allowed one or the other (reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)).
