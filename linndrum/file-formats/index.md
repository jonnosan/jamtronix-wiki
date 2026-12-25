# LinnDrum: file and filesystem formats

Klaus Michael Indlekofer worked these formats out and published them with working code as [linndrumcass](https://sourceforge.net/projects/linndrumcass/). This page summarises that code; rows tagged
*code* were also found in the 3.1 program.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 8 KB battery-backed RAM | patterns, songs | the panel | documented |
| M2 | cassette | everything, or one song with its patterns | STORE, LOAD, verify | documented |
| M3 | sample EPROMs | the drums | read by the drum circuits only | documented |

## Formats

### Memory layout

From `0x20EF`; words are low byte first.

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| L1 | `0x0000` | 98 words | address of each pattern | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)); code |
| L2 | `0x00C4` | 49 words | address of each song | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)); code |
| L3 | `0x0126` | 1 word | start of free memory | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)); code |
| L4 | `0x0128` | up to the free address | the patterns, then the songs | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)); code |

A song is one byte a step, a pattern number (reported: [linndrumcass](https://sourceforge.net/projects/linndrumcass/)).

### Pattern

One byte of settings, then three bytes an event, low byte first (reported: [linndrumcass](https://sourceforge.net/projects/linndrumcass/)).

| ID | Field | Meaning | Tag |
|---|---|---|---|
| P1 | settings, bits 0–1 | error correct: 0 = 1/8, 1 = 1/8 triplet, 2 = 1/16 | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| P2 | settings, bits 2–7 | timing A to F, as 0 to 5 | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E1 | event, bits 0–6 | how long to wait after it, less one, in 1/48 of a quarter note | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E2 | bit 7 | cowbell | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E3 | bits 8–11 | bass (0–2) + 3 × snare (0–3, or 4 = sidestick) | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E4 | bits 12–13 | hi-hat: soft, loud, open | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E5 | bit 14, bit 15 | claps, crash | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E6 | bits 16–20 | cabasa (0–2) + 3 × tambourine (0–2) + 9 × ride (0–2) | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| E7 | bits 21–23 | 1 low conga, 2 high conga, 3 low, 4 mid, 5 high tom | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |

So a drum's loudness is stored as one of a few levels, and drums that can't sound together share a field.

### Tape

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Signal | Manchester code, about 1,305 bits a second (2 MHz ÷ 1,532); ten bits a byte | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| T2 | First byte | `0xA4` = everything, `0xA5` = one song | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)); code |
| T3 | Everything | a length word, the memory from `0x20EF`, a checksum byte | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |
| T4 | One song | four bytes (pattern data size, number of patterns, number of steps), then the patterns, then the steps | reported ([linndrumcass](https://sourceforge.net/projects/linndrumcass/)) |

### Old tapes

The older layout has 49 patterns, starts at `0x20BE`, and so its first pattern address is `0x2184` (reported: [linndrumcass](https://sourceforge.net/projects/linndrumcass/)). After loading, the program
looks for exactly that value. If it is there, it moves everything after the first 49 addresses up, points the 49 new patterns at an empty one and corrects the rest
(code: 3.1 `0x1A9D`, 2.1 `0x19E7`).

### Sample EPROMs

Raw converter codes, one byte a sample, no header (code). The top bit is the sign, the next three the step size, the last four the position in the step
(reported: [ivop/am6070towav](https://github.com/ivop/am6070towav), [linn9000fs](https://sourceforge.net/projects/linn9000fs/)). [ivop/am6070towav](https://github.com/ivop/am6070towav) turns such chips into WAV files.
