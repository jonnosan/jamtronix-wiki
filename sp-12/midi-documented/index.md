# SP-12: documented MIDI implementation

What E-mu documents for the SP-12, restated. No MIDI implementation chart or SysEx document for the SP-12 was found.

## Sources

E-mu, SP-12 owner's manual, version 2.3 (1985), section 6 ([Wayback copy of the Emulator Archive's PDF](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf));
E-mu, SP-12 service manual 1.1 (1985), section 2 ([Wayback copy](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)).
Details in [sources.md](https://wiki.jamtronix.com/sp-12/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out, Thru: 7407 open-collector driver out, 6N138 opto-coupler in | documented |
| N2 | Channel and mode | SET-UP 22: a channel 1–16, then omni (any channel) or poly (that channel) | documented |
| N3 | Velocity | received velocity sets the sound's loudness | documented |
| N4 | SysEx | not described | documented |

## Messages

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| D1 | Note on, off | in | play sounds; the manual's map runs from C1 (Bass 1) to G3 (User 8): the 24 factory sounds, then the eight user sounds | documented |
| D2 | Note on, off | out | the play buttons are sent as notes (inferred from the SP-1200, which keeps the SP-12's MIDI) | inferred |
| D3 | Pitch keys | in | with "pitch keys" on, keys G#3 to B4 replay the held sound at the available pitches | documented |
| D4 | Clock | in | SYNC 2 runs the sequencer from MIDI clock | documented |
| D5 | Clock, start, stop | out | not stated | — |

### The note map

All rows: documented (the owner's manual), unless a row says otherwise.

| ID | Note | Sound | Note | Sound |
|---|---|---|---|---|
| T1 | C1 | Bass 1 | D#2 | Claps 2 |
| T2 | C#1 | Cowbell | E2 | Tom 4 |
| T3 | D1 | Bass 2 | F2 | El Tom 1 |
| T4 | D#1 | Rim | F#2 | Ride 1 |
| T5 | E1 | Snare 1 | G2 | El Tom 2 |
| T6 | F1 | Snare 2 | G#2 | Ride 2 |
| T7 | F#1 | Hi-hat 1 | A2 | El Tom 3 |
| T8 | G1 | El Snare 1 | A#2 | Crash |
| T9 | G#1 | Hi-hat 2 | B2 | El Tom 4 |
| T10 | A1 | El Snare 2 | C3–G3 | User 1–8 |
| T11 | A#1 | Hi-hat 3 | | |
| T12 | B1 | Tom 1 | | |
| T13 | C2 | Tom 2 | | |
| T14 | C#2 | Claps 1 | | |
| T15 | D2 | Tom 3 | | |

The manual gives these as Emulator II keyboard notes (documented); its C1 is MIDI note 36, as the SP-1200's range of 36 to
67 suggests (inferred) and OS 2.6 bears out ([W1](#W1), code). The map follows locations, so a swapped sound plays from the location's note (documented).

## Where the unit differs from the documents

Nothing was tried on a unit. How OS 2.6 handles the documented messages, from its MIDI parser at `0x173E` (code):

| ID | Message | What 2.6 does | Tag |
|---|---|---|---|
| W1 | Note on, off | notes `0x24`–`0x43` (36–67) play the 32 sound locations through a table at `0x18A1`; notes below 36 are ignored. This bears out C1 = note 36 in the manual's map | code |
| W2 | Pitch keys | notes `0x44`–`0x53` (68–83, G#3 to B4 with C1 = 36) take the pitch-keys path, only while pitch keys are on (a flag set from SET-UP 22) | code |
| W3 | Channel and mode | omni ignores the channel; otherwise the message's channel must match the basic channel. CC `7B`–`7D` (all notes off, omni off, omni on) are handled; other controllers are ignored | code |
| W4 | Song Select | not in the owner's manual 2.3; see [U3](https://wiki.jamtronix.com/sp-12/midi-undocumented/index.md#U3) | code |

Later software versions are reported to add MIDI functions (see [midi-undocumented.md](https://wiki.jamtronix.com/sp-12/midi-undocumented/index.md)).
