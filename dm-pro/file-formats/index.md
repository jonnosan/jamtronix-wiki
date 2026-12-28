# Alesis DM Pro: file and filesystem formats

The SysEx frames are in [midi-documented.md](https://wiki.jamtronix.com/dm-pro/midi-documented/index.md#sysex); the full parameter tables are in Alesis's
[specification](https://www.alesis.com/rscdn/1578/documents/dmprosysex_v10.pdf).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal user memory | 64 kits, 128 drums, 64 effects, 4 trigger setups, globals | panel; SysEx | documented |
| M2 | SRAM or flash card | user banks (a 512 KB card holds 8); Sound Bridge projects of samples, a kit bank and up to 50 sequences | Store functions; SysEx `11`–`13` | documented |
| M3 | ROM QCard | Alesis samples, used by drums that point at them | read only | documented |

## Formats

### Dump sizes

| ID | Item | Unpacked bytes | MIDI data bytes | Tag |
|---|---|---|---|---|
| R1 | Drum program | 166 | 190 | documented |
| R2 | Effects | 24 | 28 | documented |
| R3 | Drum kit | 560 | 640 | documented |
| R4 | Trigger data | 328 | 375 | documented |
| R5 | Global data | 14 | 16 | documented |
| R6 | Card block | 1,024 | 1,171 | documented |

### Global data

| ID | Byte | Parameter | Range | Tag |
|---|---|---|---|---|
| G1 | 0 | basic MIDI channel | 0–15 | documented |
| G2 | 1–4 | controller A–D numbers | 0–120 | documented |
| G3 | 5, 6 | receive, send program change | 0–1 | documented |
| G4 | 7 | trigger setup | 0–3 | documented |
| G5 | 8, 9 | aux pedal controller, channel | 0–120, 0–16 | documented |
| G6 | 10, 11 | hat pedal controller, channel | 0–120, 0–16 | documented |
| G7 | 12 | local on/off | 0–1 | documented |
| G8 | 13 | MIDI Start enable | 0–1 | documented |

The kit, drum, effect and trigger layouts are bit-packed; Alesis gives each field's bit address (documented).
