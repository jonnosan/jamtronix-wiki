# Roland R-8, R-8M and R-8 MkII: file and filesystem formats

What user data the three models store and how. How a dump travels over MIDI, with the address maps, is in
[midi-documented.md](https://wiki.jamtronix.com/r-8/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 32 KB (MkII 64 KB) | patterns, songs, instrument assignments, sound and performance parameters, macro notes, user functions, feel patches, MIDI settings (R-8M: patches, feel patches, set-up) | the panel | documented; size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)) |
| M2 | M-256E (or M-256D) RAM card | a copy of the memory, as SEQ, SETUP or both (R-8, MkII); 32 patches, 16 feel patches and a set-up (R-8M); formatted on first use; an R-8 card must be formatted again in a MkII, which can also load R-8 data and convert its instruments | Card mode: LOAD RAM, SAVE RAM, FORMAT | documented (owner's manuals) |
| M3 | SN-R8 sound ROM card | 26 instruments and a demo song | Card mode: LOAD ROM | documented |
| M4 | MIDI SysEx | everything in M1, by address | MIDI mode bulk dump; UTIL/BULK on the R-8M | documented |
| M5 | Internal sound ROMs | the instruments; not writable | — | documented |

## Formats

### Bulk dump groups (R-8, MkII)

| ID | Group | Contents | Tag |
|---|---|---|---|
| G1 | ALL | SEQ and SETUP | documented |
| G2 | SEQ | patterns and songs | documented |
| G3 | SETUP | instrument assignment, sound parameters (and card data), performance parameters, macro notes, user functions, metronome, sync mode, feel patches, MIDI settings | documented |
| G4 | 1-PTN | one pattern | documented |

### SN-R8 sound card

512 KB of mask ROM whose address and data lines are wired out of order: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) undoes it with a fixed bit
permutation of the 19 address bits and the 8 data bits (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp)).
After unscrambling (reported, same source; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_r8.cpp) marks some fields as unknown):

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| R1 | `0x80` | 1 | card ID: `00` for SN-R8-01, `01` for SN-R8-02, and so on | reported |
| R2 | `0x81` | 1 | number of tones | reported |
| R3 | `0x82` | 14 | padding, `FF` | reported |
| R4 | `0x90` | 112 | tone offsets, two bytes each, little-endian, from `0x100` | reported |
| R5 | `0x100` | 1,280 | tone list, 48 bytes a tone | reported |
| R6 | `0x600`, `0x1000` | | apparently the demo song's header and data | reported |
| R7 | `0x3000` | to the end | sample data | reported |

| ID | Tone record offset | Contents | Tag |
|---|---|---|---|
| T1 | `0x00` | name, 8 characters | reported |
| T2 | `0x0A` | rate (`E0` = 44.1 kHz) | reported |
| T3 | `0x0C` | sample A: bank bit, loop mode (normal, ping-pong either way) | reported |
| T4 | `0x0E`–`0x14` | sample A: start (with a 2.14 fixed-point fraction), loop and end addresses | reported |
| T5 | `0x16`–`0x1D` | probably envelope data | reported |
| T6 | `0x1E`–`0x2F` | sample B, the same fields; what it is for is not known | reported |

[MAME's card list](https://github.com/mamedev/mame/blob/master/hash/r8_card.xml) has eleven cards: SN-R8-01
Contemporary Percussion, 02 Jazz Brush, 03 Sound Effects, 04 Electronic, 05 Jazz, 06 Ethnic Percussion, 07 Mallet,
08 Dry Drums, 09 Power Drums U.S.A., 10 Dance and 11 Metallic Percussion (reported).

The demo songs on six of them are titled "Walkon" (04), "Summit*A" (06), "Avatar" (07), "Coconut" (09), "Swangin!" (10)
and "AsianGod" (11), read from the cards (reported: [dtech.lv, Roland wave cards](https://www.dtech.lv/techarticles_roland_exp.html)).

### Patterns and songs

The byte layout of pattern and song data (addresses `01 00 00 00` and up) is given in the owner's manuals' address
maps only as areas; the record inside each is not decoded here.
