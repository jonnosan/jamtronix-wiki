# Linn 9000: documented MIDI implementation

The manual explains MIDI use but has no implementation chart.

## Sources

The Linn 9000 owner's and service manual (details in [sources.md](https://wiki.jamtronix.com/linn-9000/sources/index.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Receive channel | all; what arrives is recorded into the current track | documented |
| N2 | Send channel | 1–16, set for each of 32 tracks; drums have a channel of their own | documented; code (the drum setting's text) |
| N3 | SysEx | none described | documented |

## Messages

| ID | Message | Direction | Meaning | Tag |
|---|---|---|---|---|
| D1 | Note on, off, velocity | in, out | recorded and played by the MIDI sequencer | documented |
| D2 | Aftertouch, pitch bend, modulation, sustain | in, out | recorded and played; each can be switched off in MIDI PARAMETERS | documented; code (the menu text) |
| D3 | Program change | in, out | recorded; PROGRAMMED PRESET CHGS puts them in a sequence | documented |
| D4 | Echo | in to out | passes what arrives to the current track's channel | documented |
| D5 | Drum notes | in, out | drums can be sent and played by MIDI; the program holds this map | documented; code |

The map is at `0xF033C` in 5.17 and `0xF0374` in 6.62 (code). In both programs, one note for each of the 18 drums (code; that the order is the one [linn9000fs](https://sourceforge.net/projects/linn9000fs/) gives, and that it is the default, is inferred):

All rows: code (the map in 5.17 and 6.62), unless a row says otherwise.

| ID | Drum | Note | Drum | Note |
|---|---|---|---|---|
| T1 | Tom 1 | 48 | Ride 1 | 54 |
| T2 | Tom 2 | 47 | Ride 2 | 56 |
| T3 | Tom 3 | 45 | Crash 1 | 49 |
| T4 | Tom 4 | 43 | Crash 2 | 51 |
| T5 | Conga 1 | 55 | Tambourine | 58 |
| T6 | Conga 2 | 53 | Cabasa | 61 |
| T7 | Snare | 38 | Claps | 39 |
| T8 | Sidestick | 37 | Cowbell | 63 |
| T9 | Bass | 36 | Hi-hat | 42 |

## Where the unit differs from the documents

Nothing was tried on a unit. Clock and transport depend on the program version: see [midi-undocumented.md](https://wiki.jamtronix.com/linn-9000/midi-undocumented/index.md#messages).
