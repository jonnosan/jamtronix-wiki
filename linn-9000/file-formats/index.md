# Linn 9000: file and filesystem formats

Klaus Michael Indlekofer worked these out and published them with working code: [linn9000fs](https://sourceforge.net/projects/linn9000fs/) for the disk, [linn9000cass](https://sourceforge.net/projects/linn9000cass/) for tape. This page
summarises that code.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery-backed RAM | sequences, songs, settings | the panel | documented |
| M2 | cassette | sequences, sounds, sound kits | DISK/CASSETTE STORAGE | documented |
| M3 | 3.5-inch floppy (option), 720 KB | the same, as files | DISK/CASSETTE STORAGE | documented; reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| M4 | sample EPROMs | the drums | read by the voices only | documented |

## Formats

### Disk

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | Geometry | 160 tracks (80 × 2 sides) of 9 sectors of 512 bytes, as a PC's 720 KB disk | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| D2 | Cluster | 8 sectors, 4,096 bytes; 180 on a disk | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| D3 | Directory | 64 entries of 32 bytes: name (6 letters), 4 unknown bytes, type, in-use mark, block number, size (3 bytes), 16 cluster numbers | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| D4 | File size | up to 256 KB, in blocks of 64 KB with one directory entry each | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |

It is not a DOS disk, though a PC drive can read it.

### File types

| ID | Type | Name | Holds | Tag |
|---|---|---|---|---|
| Y1 | `0x50`, `0x60` | DSQ, DSX | one drum sequence, old and new form | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| Y2 | `0x0A`, `0x6A` | MSQ, MSX | one MIDI sequence | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| Y3 | `0x5A`, `0x75` | ALL, ALX | headers of all sequences | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| Y4 | `0x55`, `0xAA`, `0xA5`, `0x7A` | ADS, AMS, ASQ, ASX | the data that goes with Y3 and Y5 | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| Y5 | `0x5B`, `0x7B` | ALM, AMX | the same from a LinnSequencer | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| Y6 | `0x51`, `0x11` | SND, KIT | one custom sound; a set | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| Y7 | `0xCC`, `0xEE` | PGM, ENV | a program; settings, note map and song | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |

### Custom sound (SND)

| ID | Offset | Size | Contents | Tag |
|---|---|---|---|---|
| N1 | `0x00` | 2 | length in bytes, low byte first | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| N2 | `0x02` | 6 | name | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| N3 | `0x08` | 1 | version | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| N4 | `0x0A` | 1 | the pad it belongs to | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |
| N5 | `0x10` | to the end | samples in AM6070 code, one byte each | reported ([linn9000fs](https://sourceforge.net/projects/linn9000fs/)) |

### Sequences

Each has a 56-byte header (addresses, name, tuning and mix or track settings, size, bars, loop bar), then events with waits of up to 127 steps, 48 to the
quarter note. A drum event is one byte: drum in the low five bits, loudness (1–8) in the top three; the hi-hat's decay is an extra byte
before it. A MIDI event is six bytes. Tempo and time signature changes are events too (reported: [linn9000fs](https://sourceforge.net/projects/linn9000fs/)).

### Tape

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Signal | one cycle a bit: 2 kHz = 0, 1 kHz = 1 | reported ([linn9000cass](https://sourceforge.net/projects/linn9000cass/)) |
| T2 | Block | 256 data bytes and a two-byte checksum | reported ([linn9000cass](https://sourceforge.net/projects/linn9000cass/)) |
| T3 | First packet | 6 bytes: tape type (as the disk's file types), sequence number, size | reported ([linn9000cass](https://sourceforge.net/projects/linn9000cass/)) |

### Sample EPROMs

Raw AM6070 codes, no header, 8 KB a chip (code). They were compared with the LinnDrum's:

| ID | Drum | Result | Tag |
|---|---|---|---|
| E1 | Hi-hat, 16 KB | the LinnDrum's four chips joined, byte for byte | code (dumps compared) |
| E2 | Conga, 8 KB | the LinnDrum's two chips joined | code (dumps compared) |
| E3 | Cabasa, 8 KB | the first half is the same as a 4 KB cabasa chip that circulates with LinnDrum sets | code (dumps compared) |
