# Drumtraks: file and filesystem formats

What user data the Drumtraks stores and how. The messages that carry the dump are in
[midi-documented.md](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#program-dump).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM, 8 KB | patterns, songs, MIDI channel | the panel | documented |
| M2 | Cassette | the whole memory; save, verify and load, about 1/2 to 2 1/2 minutes depending on memory used | CASSETTE SAVE, CASSETTE LOAD, with SONG # selected | documented |
| M3 | MIDI program dump | the same 7,680 bytes | ENTER + 3 on the receiver, or `F0 01 00 F7` | documented |
| M4 | Sound ROMs | the 13 sounds | the channels only | documented |

## Formats

### Program dump

All from Sequential's MIDI implementation of 17 December 1983 (documented: [operation manual](https://polynominal.com/site/studio/gear/drum/sci_drumtraks/sequential-drumtraks-manual.pdf)). Each byte travels as two nibbles, low first.
Pointers are two bytes, low byte first, and hold memory addresses.

All rows: documented (the operation manual's MIDI implementation), unless a row says otherwise.

| ID | Offset | Size | Contents |
|---|---|---|---|
| L1 | `0x000` | 100 words | song pointers, songs 00–99; song 00's is always `0x2392` |
| L2 | `0x0C8` | 100 words | pattern pointers, patterns 00–99 |
| L3 | `0x190` | 1 word | the address after song 99 |
| L4 | `0x192` | to n | song data |
| L5 | n+1 to m−1 | — | free memory, dumped as it is |
| L6 | m to `0x1DFF` | — | pattern data |

Songs and patterns live at `0x2392`–`0x3FFF`, songs from the bottom and patterns from the top. All of it is dumped,
and the pointers must stay consistent or the unit can crash (documented). In the firmware the dump is RAM
`0x2200`–`0x3FFF` sent as it is, so an offset is its address less `0x2200`; after a dump is received the unit
restarts (code, [W7](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W7), [W8](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W8)). The nibbles are packed plainly, right-justified, low nibble first, as documented (code, [W10](https://wiki.jamtronix.com/drumtraks/midi-documented/index.md#W10)).

### Song

All rows: documented (the operation manual's MIDI implementation), unless a row says otherwise.

| ID | Byte | Meaning |
|---|---|---|
| G1 | first byte `0ttttttt` | initial tempo 0–127 (coded); `10000000` = none |
| G2 | step `0ppppppp` | play pattern 0–99 |
| G3 | step `100vvvvv` | relative volume change ±15 |
| G4 | step `101ttttt` | relative tempo change ±15 |
| G5 | step `11100000` | empty step |
| G6 | `11000000` | end of song |

An empty song is two bytes: its tempo byte and the end (documented).

### Pattern

A three-byte prologue, then events (documented):

All rows: documented (the operation manual's MIDI implementation), unless a row says otherwise.

| ID | Byte | Meaning |
|---|---|---|
| P1 | prologue 0, `Dnnnnnnn` | beats a bar 1–99 (the signature's numerator) in the low seven bits; the top bit is bit 2 of D |
| P2 | prologue 1, `Dssseeee` | swing 0–5 and error correct 0–9; the top bit is bit 1 of D |
| P3 | prologue 2, `Dmmmmmmm` | measures 1–99; the top bit is bit 0 of D, the beat value 0–7 (the denominator) |
| E1 | event byte 1 | time 0–255 in 1/96 notes (24 a quarter); measured from the previous event, with E2's overflow bit for longer gaps (inferred) |
| E2 | event byte 2, `00EAdddd` | E = time overflow, A = accent, d = drum; two bytes in all |
| E3 | event byte 2, `01EAdddd`, then `vvvvpppp` | the same with volume 0–15 and pitch 0–15: three bytes |
| E4 | end, `tttttttt 1000xxxx` | the time to the end, then the end mark |

An empty pattern is five bytes: the prologue and the end (documented). The codes for drums, error correct, swing and beat
value are in the manual's table 7, not restated here.

### Cassette

Saving gives a pilot tone for setting the record level; when done, CASSETTE LOAD blinks as a cue to verify. Verify and
load use CASSETTE LOAD: the light goes out when good and blinks on an error (documented). The tape coding is not given.
