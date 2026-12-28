# Alesis HR-16 and HR-16B: file and filesystem formats

What user data the HR-16 stores and how. The SysEx wrapping is in [midi-documented.md](https://wiki.jamtronix.com/hr-16/midi-documented/index.md). Everything
here is from the service manual's memory description ([pages 24–27 of the manual](https://www.manualsdir.com/manuals/46570/alesis-hr-16.html?page=30))
and is documented; offsets are in the decoded dump.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery SRAM, 32 KB | settings, patterns, songs | the panel | documented |
| M2 | Cassette | the whole memory, or one pattern or song loaded back | TAPE pages ([menu-map.md](https://wiki.jamtronix.com/hr-16/menu-map/index.md#states)) | documented |
| M3 | SysEx dump | the whole memory (command `00`); one pattern or song by copy (`05`) | MIDI | documented |

## Formats

### Memory layout

Pointers are CPU addresses; subtract `8200` for the dump offset. "Don't alter" areas must be sent back as received.

| ID | Offset | Contents | Tag |
|---|---|---|---|
| L1 | `0C8` | MIDI channel | documented |
| L2 | `0C9`, `0CA` | receive, transmit drum notes (0 off, 1 on) | documented |
| L3 | `0CB`–`0DB` | MIDI notes of CLICK, KICK, SNARE, CLS HAT, MID HAT, OPEN HAT, CLAPS, PERC 3, PERC 4, TOM 1–4, RIDE, CRASH, PERC 1, PERC 2 | documented |
| L4 | `0DC`–`0E6` | echo, program select, clock mode (0 MIDI and internal, 1 internal, 2 tape), clock out, auto start, click value, click in play, manual voice/tune/mix, pad dynamics (0–`0A`), song loop, SysEx enable | documented |
| L5 | `0E7`–`0EB` | software version, five ASCII bytes: a space or `B`, then for example `2.00` | documented |
| L6 | `0FE`, `0FF` | fixed values `27`, `B5` | documented; that they mark valid memory inferred |
| L7 | `100`–`187` | the global voice settings, used when manual voice/tune/mix is on | documented |
| L8 | `200`–`2C7` | pointers to patterns 00–99, high byte first; 0 for an empty one | documented |
| L9 | `2CD`–`2CE` | pointer to the first byte after song 99 (start of free memory) | documented |
| L10 | `2D1`–`2D2` | free memory: `FF00` less the pointer in L9 (the manual writes `0CD`, `0CE`; `2CD`, `2CE` inferred) | documented |
| L11 | `2D5` | shuffle 0–24 (0 = 50 %) | documented |
| L12 | `2D8` | tempo 20–255 | documented |
| L13 | `2D9`, `2DA` | quantize clock count and value 0–9 (96, 64, 48, 32, 24, 16, 12, 8, 6, 1 clocks) | documented |
| L14 | `302`–`3C9` | pointers to songs 00–99 | documented |
| L15 | `400` on | patterns 00–99 then songs 00–99, in order, with no gaps; empty ones skipped | documented |

Song 99 must exist and point to an empty song, `03 00 FF`, at the end of memory (documented).

### Pattern

| ID | Offset | Contents | Tag |
|---|---|---|---|
| P1 | `00`–`01` | length in bytes, low byte first, header included | documented |
| P2 | `02`–`03` | beats in BCD, low byte first; 0 = empty | documented |
| P3 | `04`–`33` | 16 voice blocks of 3 bytes, in the order KICK, SNARE, CLS HAT, MID HAT, OPN HAT, CLAPS, PERC 3, PERC 4, TOM 1–4, RIDE, CRASH, PERC 1, PERC 2: sound number (0–`30`); output in bit 7 and volume 0–99 in bits 0–6; pan in bits 5–7 (0 left, 6 right) and pitch in bits 0–4 (0 = −16, `1F` = +15) | documented |
| P4 | `34` on | events: `0ddd nnnn` plays drum n (0–15) at dynamic d (0–7); `1xxx xxxx` waits x clocks (0–126); `FF` ends the pattern | documented |

At 96 clocks a beat an empty 8-beat pattern is six waits of 126, one of 12, then `FF` (documented).

### Song

| ID | Offset | Contents | Tag |
|---|---|---|---|
| G1 | `00`–`01` | length in bytes, low byte first | documented |
| G2 | `02` on | one byte a step: 0–99 a pattern; 100–250 a tempo change of 50–200 %; 251–254 tempo 201–204 %, not reachable from the panel. At most 255 steps | documented |
| G3 | end | `FF` | documented |

### Cassette

Not decoded here. Tape out is a pulse train from the 8031's P3.2; tape in passes an integrator and comparator to an interrupt
(documented). Alesis advises one channel of a stereo deck, normal-bias tape and no noise reduction (documented).
[schlae/ProcessAlesisHR16Tape](https://github.com/schlae/ProcessAlesisHR16Tape) reports a 1200 Hz leader, a zero as one cycle of 1200 Hz and a one as one cycle of 2400 Hz, and blocks that start with
about 32 zero bits and the sync bits `0101 0101`, then a block number and a two-byte length, low byte first (reported).
[rogerkl/MMHR](https://github.com/rogerkl/MMHR) reads HR-16 tape WAVs and knows them by the bytes `55 81 01` (`55 80 01` on the MMT-8) (reported).
