# Yamaha SPX990: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 32 KB SRAM, battery-backed (CR2032) | user programs U01–U99 and U00, the four program-change tables, the system setup, two user scales | the panel; bulk dumps | documented |
| M2 | 1 Mbit EPROM | the program and the 80 presets; presets survive a flat battery | a chip change | documented |
| M3 | RAM card (MCD32 or MCD64) | up to 100 programs; not the tables or system setup | the card slot | documented |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | User program | 298 bytes in its bulk dump; not decoded | documented (the size) |
| R2 | Program-change table | 256 bytes per bank: 128 program numbers to memory numbers, so very probably two bytes each | documented (the size); inferred (the split) |
| R3 | System setup | 18 bytes after a two-byte software version; not decoded | documented (the size) |
| R4 | User scales | one tune byte, then 72 bytes for each of six scales | documented |
| R5 | Bulk frame | `F0 43 0n 7E`, count, `LM  8A21` and a data name, data, checksum, `F7` ([midi-documented.md](https://wiki.jamtronix.com/spx990/midi-documented/index.md)) | documented |
| R6 | Card | Yamaha's RAM card format, written by the card Format function; not decoded | documented (that it exists) |
