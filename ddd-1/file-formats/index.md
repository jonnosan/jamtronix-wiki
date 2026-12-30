# Korg DDD-1: file and filesystem formats

What user data the DDD-1 stores and how. The SysEx messages are in [midi-documented.md](https://wiki.jamtronix.com/ddd-1/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal RAM, battery backed | 100 patterns, 10 songs, six instrument settings, system settings | the panel | documented |
| M2 | RAM card | the whole memory; protect switch; an eight-letter name | DATA TRANSFER f-1 | documented; the name and switch reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442)); card types MCR-02 and MCR-03 reported ([Polynominal](https://www.polynominal.com/Korg-DDD-1)) |
| M3 | Cassette | the whole memory | DATA TRANSFER f-2 | documented |
| M4 | SysEx, or an SQD-1's Quick Disk through MIDI | the whole memory as sequence data | DATA TRANSFER f-3 | documented |
| M5 | ROM cards | up to eight voices each, read only; about 30 to 45 titles made | the four card slots | documented; titles reported ([Music Technology, Nov 1986](https://www.muzines.co.uk/articles/korg-ddd1/970); [Polynominal](https://www.polynominal.com/Korg-DDD-1)) |
| M6 | DSB-1 sample memory | one or two samples, kept about ten days on the board's battery; not saved anywhere | SYSTEM SETTING f-6 | documented ([DSB-1 manual](https://www.korg.com/us/support/download/manual/1/345/3733/)); not saved reported ([Sound On Sound, Dec 1986](https://www.muzines.co.uk/articles/dynamic-digital-drums/1442)) |

## Formats

### SysEx sequence data

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Blocks | `F0 42 30 12 48`, data, `F7`: 64 bytes each, so 56 data bytes, 57 in the first | documented |
| F2 | End | `F0 42 30 12 4F F7` | documented |
| F3 | Contents | patterns, songs and instrument settings; how they sit in the blocks, and how 8-bit memory becomes 7-bit MIDI, is not documented in the owner's manual | documented; not decoded |
| F4 | Packing | the SAVE packs 8-bit memory into 7-bit bytes with the routine at `644C`, and the LOAD unpacks with `6454`; the scheme is not decoded | code |
| F5 | Header check | the LOAD compares the first three bytes with `F0 42 30` and the format byte with `48` or `4F` (`13A8`–`13C5`) | code |
| F6 | DDD-5 | the same frames with model byte `16` in place of `12` | code (DDD-5 image) |

### Cards

From the [service manual](https://www.polynominal.com/Korg-DDD-1/korg-ddd1-service-manual.pdf)'s card-format pages; the scan's addresses are partly garbled.

| ID | Card | Part | Value | Tag |
|---|---|---|---|---|
| C1 | RAM card (16 KB) | ID part | a Korg ID, and the names given to the data from the panel | documented |
| C2 | RAM card | data part | patterns, songs and instrument settings, as in the unit; the byte layout is not given | documented; not decoded |
| C3 | Voice ROM card | `0000` | Korg ID | documented |
| C4 | Voice ROM card | `0010` | card recognition data, which tells cards apart | documented |
| C5 | Voice ROM card | `0020`–`009F` | eight "inst drive" records, one per sound (0–7), 16 bytes each | documented; the 16-byte spacing inferred from the legible addresses |
| C6 | Voice ROM card | from `0400` | PCM data | documented |
