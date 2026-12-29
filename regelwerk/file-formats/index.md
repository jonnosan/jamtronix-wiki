# Doepfer Regelwerk: file and filesystem formats

The Regelwerk has no disk or card. Its user data lives in internal memory and leaves only as SysEx dumps (see
[midi-documented.md](https://wiki.jamtronix.com/regelwerk/midi-documented/index.md#dumps)); a computer keeps those as `.SYX` or MIDI files. Doepfer lists the
fields of each record and their defaults, not their bytes.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Non-volatile internal memory (type not stated) | 64 presets and 64 patterns, initialised as 128 locations | Preset/Pattern Tools; SysEx | documented |
| M2 | The same, dynamic area | strings, fader names and up to 128 snapshots, sharing one pool; Snap Tools shows its use as a percentage | String Edit, Snap Tools | documented |
| M3 | Edit buffers | the current preset and the edit pattern; changes are lost unless stored | the panel | documented |
| M4 | Volatile settings | the sync menu | lost at power-off | documented |

## Formats

### Preset

Per fader and key, 24 times; defaults in brackets as Doepfer gives them
([preset, pattern and snapshot note](https://doepfer.de/seq/Note_Pres_Patt_Snap.htm)).

| ID | Field | Default | Tag |
|---|---|---|---|
| P1 | Fader: MIDI channel | 0 (channel 1) | documented |
| P2 | Fader: event | controller | documented |
| P3 | Fader: number, or the string position of the value | the fader number minus one (0–23) | documented |
| P4 | Fader: value | the slider (`SLD`) | documented |
| P5 | Fader: string | 30 bytes, zeros | documented |
| P6 | Fader parameters: lower value, upper value, actuation mode, threshold, outputs, master or slave | 0, 127, immediate, 8, OUT 1 and 2, master | documented |
| P7 | Key on: channel, event, number, velocity, string | 0, note on, fader number minus one, slider, zeros | documented |
| P8 | Key off: the same fields | 0, note off, fader number minus one, slider, zeros | documented |
| P9 | Key parameters: mute value, demute value, switch mode | 0, 127, toggle | documented |

The fixed fields travel as the 1,034-byte preset dump and the strings and names as its chunk
([midi-documented.md](https://wiki.jamtronix.com/regelwerk/midi-documented/index.md#dumps)); the byte order is not documented.

### Pattern

| ID | Field | Default | Tag |
|---|---|---|---|
| T1 | Per track (8): MIDI channel | 10 | documented |
| T2 | Per track: note number (base) | 0 | documented |
| T3 | Per track: step time, gate time (MIDI clocks) | 6, 6 | documented |
| T4 | Per track: end step | 16 | documented |
| T5 | Per step (16 a track): on or off | off | documented |
| T6 | Per step: note number | 35 plus the track number | documented |
| T7 | Per step: velocity | 127 | documented |
| T8 | Tempo | stored with the pattern | documented |
| T9 | Other fields | the Schaltwerk's (its effects excepted): carried, not editable on the Regelwerk; Doepfer's PC editor can set controller, pitch-bend, program-change and aftertouch tracks and run modes | documented ([note](https://doepfer.de/seq/Note_Pres_Patt_Snap.htm), [Regelwerk Editor](https://doepfer.de/pub/regelwrk/RegelwerkEditor.htm)) |

### Snapshot

All faders' current events as MIDI events, not the preset's editable settings; sent as plain MIDI and stored in the
dynamic area (documented).

### Files on a computer

| ID | Format | What it is | Tag |
|---|---|---|---|
| F1 | `.SYX` | the dumps as received, one or more; Werkmap renumbers the presets, patterns, chunks, songs and tracks in them | documented ([download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) |
| F2 | `.MID` | Doepfer's and users' preset files wrap a dump in a MIDI file, played into the unit from a sequencer; each loads into the slot fixed in its dump (64 or 12 in the published ones) | documented ([download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) |
| F3 | Regelwerk Editor files | the PC editor loads and saves presets and patterns, and standard MIDI files; its own format is not described | documented ([Regelwerk Editor](https://doepfer.de/pub/regelwrk/RegelwerkEditor.htm)) |
