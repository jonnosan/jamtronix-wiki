# Doepfer Schaltwerk: file and filesystem formats

The Schaltwerk has no disk or card. Its user data lives in internal memory and leaves only as SysEx dumps (see
[midi-documented.md](https://wiki.jamtronix.com/schaltwerk/midi-documented/index.md#dumps)), kept on a computer as `.SYX` or MIDI files. Doepfer lists the fields
of each record, not their bytes.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Non-volatile internal memory (type not stated) | 128 patterns and 16 songs | Pattern Tools, Song Tools; SysEx | documented |
| M2 | The same | the pattern links (1~2, 1~2~3~4) and the remote settings (channels, program-change tables, hold controllers) | the link keys, the Remote menu | documented |
| M3 | Edit buffers | the edit pattern, the pattern clipboard, the song edit buffer; overwritten by every pattern or song recall and by song play | the panel | documented |
| M4 | Volatile settings | the sync menu | lost at power-off | documented |

## Formats

### Pattern

Eight tracks, each with these settings ([manual](https://doepfer.de/pdf/sw_man.pdf)); the [Regelwerk](https://wiki.jamtronix.com/regelwerk/file-formats/index.md#pattern)
reads and writes the same records, editing only some of the fields.

| ID | Field | Range or values | Tag |
|---|---|---|---|
| T1 | Event type | note, poly aftertouch, controller, mono aftertouch, pitch bend | documented |
| T2 | MIDI channel | 1–16 | documented |
| T3 | Program change | off, 1–128 (from 1.1) | documented |
| T4 | Base note (or controller number) | 0–127 | documented |
| T5 | Base velocity (or value) | 0–127 | documented |
| T6 | Step time, gate time, delay time | in MIDI clocks (6 = a sixteenth) | documented |
| T7 | Start step, end step | 1–16 | documented |
| T8 | Run mode | up (forward), down (backward), alternate, pendulum, each also with 1 to 5 octaves of automatic transposition | documented |
| T9 | Effects | arpeggiator, record-step, overdub, transpose, chord trigger (each off or an input), gater | documented |
| T10 | Per step (16) | on or off; a note offset added to the base; a velocity multiplied with the base | documented |
| T11 | Track mutes | on or off per track | documented |
| T12 | Tempo | 50–240 BPM, stored with the pattern | documented |

### Song

| ID | Field | Values | Tag |
|---|---|---|---|
| G1 | Steps | 128 a song | documented |
| G2 | Pattern | 1–128 | documented |
| G3 | Repeats | 1–127; 0 ends the song; 128 makes the step a jump to another song step | documented |
| G4 | Track mutes | per step, used only in song mode; the pattern's own mutes stay unchanged | documented |

### Files on a computer

| ID | Format | What it is | Tag |
|---|---|---|---|
| F1 | `.SYX` | received dumps; Werkmap renumbers patterns, songs, chunks and tracks in them | documented ([Regelwerk download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) |
| F2 | MIDI or `.SYX` preset files | Doepfer's demonstration patterns, each loading into the pattern slot fixed in its dump and overwriting it | documented ([Regelwerk download page](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) |
