# Alesis SR-16: file and filesystem formats

What user data the SR-16 stores and how. The SysEx dumps are listed in [midi-documented.md](https://wiki.jamtronix.com/sr-16/midi-documented/index.md#sysex-dumps).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 32 KB | user patterns, songs, user drum sets, settings | the panel | documented; the size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)) |
| M2 | Cassette | everything, or one pattern or song loaded back | BACKUP pages 2–6 | documented |
| M3 | SysEx | everything; one pattern, drum part or drum set | BACKUP page 1, COPY functions | documented |

## Formats

### Backup operations

| ID | Page | Operation | Moves | Tag |
|---|---|---|---|---|
| B1 | BACKUP 1 | SEND OUT MIDI? | patterns, songs, drum sets as SysEx | documented |
| B2 | BACKUP 2 | STORE TO TAPE? | all memory | documented |
| B3 | BACKUP 3 | VERIFY TAPE? | checks a tape against itself | documented |
| B4 | BACKUP 4 | LOAD IN TAPE? | all memory | documented |
| B5 | BACKUP 5 | LOAD IN PATT | one pattern from a full-memory tape | documented |
| B6 | BACKUP 6 | LOAD IN SONG | one song from a full-memory tape | documented |
| B7 | BACKUP 7 | FREE MEM | free memory as a percentage; Alesis advises saving below about 15 % | documented |

STOP during a tape transfer cancels it; stopping a full load leaves memory partly loaded (documented).

### Memory and dump layout

Not decoded. A pattern is copied before it is changed, so an edit needs free memory the size of the pattern (documented).
The [HR-16's published layout](https://wiki.jamtronix.com/hr-16/file-formats/index.md) is the nearest relative and may share its event format (inferred, untried).
