# Alesis DM Pro: documented MIDI implementation

What Alesis documents, restated in our own words. Nothing was tried on a unit.

## Sources

Alesis's [DMPro MIDI Sysex Specification v1.00](https://www.alesis.com/rscdn/1578/documents/dmprosysex_v10.pdf) and the
[reference manual](https://www.alesis.com/rscdn/1578/documents/DM_Pro_RefManual.pdf). Details in [sources.md](https://wiki.jamtronix.com/dm-pro/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 00 00 0E 19 cc`: Alesis, the DM Pro family byte `19`, the opcode; no device ID byte | documented |
| N2 | Packing | seven 8-bit bytes travel as eight 7-bit bytes, taken as one 56-bit word, least significant bits first into each byte | documented |
| N3 | Global data | not packed: one parameter per byte, signed values in two's complement | documented |
| N4 | Pacing | the unit leaves 4.25 ms between dumps when it sends a whole set; it needs no gap when receiving | documented |
| N5 | Channel | a basic channel 0–15 and a channel per note, set on the MIDI page | documented |

## Messages

### SysEx

| ID | Opcode | Bytes after the header | Function | Tag |
|---|---|---|---|---|
| X1 | `00` / `01` | `pp` data / `pp` | user drum program dump (190 data bytes = 166 bytes, 198 in all) / its request | documented |
| X2 | `02` / `03` | `ee` data / `ee` | edit-buffer program dump / its request | documented |
| X3 | `06` / `07` | `nn` data / `nn` | effects dump (28 data bytes = 24 bytes) / request | documented |
| X4 | `08` / `09` | data / — | trigger data dump (375 = 328 bytes) / request | documented |
| X5 | `0A` / `0B` | data / — | global data dump (16 = 14 bytes) / request | documented |
| X6 | `0C` | — | all-dump request: 128 programs, 64 effects, 64 kits, global and triggers, 69,525 bytes | documented |
| X7 | `0E` / `0F` | `kk` data / `kk` | drum kit dump (640 = 560 bytes), kit 0–63 or 64 for the edit buffer / request | documented |
| X8 | `10` | four bytes: mode, function, page, sound, drum, value | edit one parameter (mode 0 global, 1 kit, 2 drum program, 3 effects, 4 triggers); the display follows; out-of-range values are limited | documented |
| X9 | `11` | `ss` | erase 128 KB sector 0–63 of a flash card; wait for ACK or NACK, up to 10 s | documented |
| X10 | `12` | `ss bb` 1,171 data bytes, sum | write 1 KB block 0–127 of a sector; the block must be erased first | documented |
| X11 | `13` | `ss bb` | read a block back: the unit answers with an `12` message, or `15` with no card | documented |
| X12 | `14` | — | ACK, sent by the unit only | documented |
| X13 | `15` | `ee` | NACK, sent by the unit only: 0 no card or not flash, 1 write-protected, 2 erase timeout, 3 bad checksum, 4 programming failed | documented |
| X14 | `18` | `nn` | note chase: the display jumps to note nn (33–96 do something), whether or not Note Chase is on; the specification's opcode summary gives `19` for the same command, while its section heading and example give `18`; firmware 2.00 takes `18` and discards `19` | documented; code (2.00) |

### Universal

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 7E 7F 06 01 F7` | the reply is `F0 7E 7F 06 02 00 00 0E 19 00 00 00` then four ASCII digits of the version (`30 31 30 30` for 1.00) and `F7` | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Notes | play drums, 33–96 | manual | documented |
| M2 | Program change | selects a kit; received and sent by global switches | spec, global data | documented |
| M3 | Controllers A–D, aux and hi-hat pedal | four assignable controller numbers (0–120), the pedals' own numbers and channels | spec, global data | documented |
| M4 | Local control | CC 122 | chart | documented |
| M5 | Clock, Start | MIDI Start enable is a global switch; card sequences play from the slot | spec, manual | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The specification calls the erase unit a 128 KB sector in one place and requires 64 KB
sectors in the card notes; both are as written there (documented).
