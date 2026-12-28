# Lexicon LXP-15 and LXP-15 II: documented MIDI implementation

What Lexicon documents, restated in our own words. Nothing was tried on a unit.

## Sources

Chapter 6 (MIDI operation) and chapter 7 (MIDI implementation data) of the [LXP-15 manual](http://www.midimanuals.com/manuals/lexicon/lxp-15/owners_manual_english/lxp-15_owners_original.pdf)
and the [LXP-15 II manual](http://www.midimanuals.com/manuals/lexicon/lxp-15ii/owners_manual_english/lxp-15-ii_owners_original.pdf).
Details in [sources.md](https://wiki.jamtronix.com/lxp-15/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 06 06`: Lexicon's maker ID, then the LXP-15's product ID; the LXP-15 II uses the same | documented |
| N2 | Status byte | `0tttnnnn`: high nibble the message type (below), low nibble the MIDI channel 0–15 | documented |
| N3 | Data | 7-bit bytes; dumps carry a byte count and end with a check byte over the data bytes (the LXP-15 manual calls it a sumcheck); how it is formed is not spelled out | documented |
| N4 | Program change | 0–127 reach programs 1–128 (one higher); the II adds a MIDI map from program change to preset or register | documented |
| N5 | Slaving | two units on the same channel, Out to In, follow each other's edits and loads; Store-page changes are not passed on | documented |

## Messages

### SysEx

| ID | Type | Bytes after `F0 06 06` | Function | Tag |
|---|---|---|---|---|
| X1 | 0 | `0n 7B` 123 data bytes, check, `F7` | active setup data: the current setup and the global parameters | documented |
| X2 | 1 | `1n pp 43` 67 data bytes, check, `F7` | one stored program (register pp 0–127); received programs go to register 1 unless an event request says otherwise | documented |
| X3 | 2 | `2n pp vv F7` | small parameter adjust: parameter pp to value vv; sent when ADJUST turns | documented |
| X4 | 3 | `3n ee pp F7` | data request: ee = 60 active setup, 61 one register (pp), 62 small parameter (pp), 64 all user data, 65 big parameter (pp), 66 MIDI map (II only) | documented |
| X5 | 4 | `4n 43 00` 8,576 data bytes, check, `F7` | all user data: the 128 registers | documented |
| X6 | 5 | `5n pp ll mm F7` | big parameter adjust: a 14-bit value, low then high, for parameters wider than 7 bits, such as delay times | documented |
| X7 | 6 | `6n ee pp F7` | event request: ee = 70 store the edit buffer to register pp, 71 recall register pp | documented |
| X8 | 7 | `7n 00 02` 256 data bytes, check, `F7` | MIDI map data (LXP-15 II) | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change | loads a preset or register; the II's map can send any number to any setup | chapter 6 | documented |
| M2 | Controllers, notes, velocity, aftertouch, pitch bend, clock | Dynamic MIDI sources: about 70 to 78 MIDI and pedal sources can be patched to parameters through four patches per program and global patches | chapter 4, 6 | documented; the count reported ([Sound On Sound](https://www.soundonsound.com/reviews/lexicon-lxp15-ii)) |
| M3 | Panel dumps | the MIDI page sends one parameter, one register or all registers | chapter 6 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit.
