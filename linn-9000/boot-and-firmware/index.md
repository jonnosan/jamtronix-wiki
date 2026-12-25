# Linn 9000: boot and firmware

## Firmware images

| ID | Version | Text in it | Size | Tag |
|---|---|---|---|---|
| V1 | 5.17 | Linn Electronics, 1985 | 5 × 16,384 bytes | code |
| V2 | 6.62 | Linn Electronics, 1986; names Forat Electronic as contact, and asks for Forat's SMPTE card and a memory upgrade | 5 × 16,384 bytes | code |
| V3 | 3.19 | not seen | — | reported ([Music Technologies Group](http://www.musictechnologiesgroup.com/mtg_eproms.htm)) |

The program is said to be mostly Forth, with machine code where speed mattered (reported: [Wikipedia](https://en.wikipedia.org/wiki/Linn_9000)). Hashes are in [sources.md](https://wiki.jamtronix.com/linn-9000/sources/index.md).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | reset at `0xFFFF0` jumps to the start of EPROM C, which jumps to the set-up code | code (5.17) |
| B2 | the version and copyright are shown, then the Select Sequence screen | code (the text); documented |

| ID | Keys | Result | Tag |
|---|---|---|---|
| K1 | RECORD and ERASE held while switching on, after ten seconds off | **clears all memory**; also the maker's cure for a frozen unit | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | replace the program EPROMs; there is no loader | documented; code |

The disk format has a file type for programs ([list](https://wiki.jamtronix.com/linn-9000/file-formats/index.md#file-types)), but nothing found suggests the operating system can be loaded from disk.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the disk's program files are for |
| Q2 | Whether 6.62 runs on a unit without Forat's cards |
