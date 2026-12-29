# Antares ATR-1a Auto-Tune: file and filesystem formats

The unit has no disk or card, and no MIDI Out, so nothing it stores ever leaves it. What it stores can be written into
it as SysEx records, whose byte layout the manual gives; those tables are in
[midi-documented.md](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#system-record) and are only summarised here.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | EEPROM | 50 programs, 20 songs, the system settings, the owner message, the last mode | the panel; SysEx records X5 to X7 write it | documented |
| M2 | Program chip (socketed) | the firmware; whether it also holds the factory programs (E1, E2) for a reset is not known | read only | reported ([Sound On Sound, 2001](https://www.soundonsound.com/reviews/antares-atr1a-autotune-intonation-processor)) |

## Formats

### Records

| ID | Record | Size | Fields | Tag |
|---|---|---|---|---|
| R1 | System | 14 data bytes | channel, sustain, program change, note mode, bend, mod wheel, footswitch, three controller numbers, step, sensitivity, detune and its direction ([table](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#system-record)) | documented |
| R2 | Program | 31 data bytes | number, speed, 12 scale notes, vibrato wave, depth, rate and delay, 13-character name ([table](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#program-record)) | documented |
| R3 | Song | 34 data bytes | number, speed, vibrato wave, depth, rate and delay, 13-character name, 15 steps ([table](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#song-record)) | documented |

How these are laid out inside the EEPROM is not known.

### Factory programs

| ID | Programs | Contents | Tag |
|---|---|---|---|
| E1 | 1 | chromatic | documented |
| E2 | 2–13 | the twelve major scales from C up by semitones (each also the relative natural minor) | documented |
| E3 | 14–50 | user | documented |

### Names

Programs and songs have 13-character names, the owner message 20; the character set is space, A–Z, a–z, punctuation,
digits, ¥ and two arrow characters (documented). Over SysEx a name is ASCII from `20` to `7F` (documented); which codes
the ¥ and arrows take is not stated.
