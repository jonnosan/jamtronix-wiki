# Akai S01: boot and firmware

## Firmware images

OS 1.0, the only version seen: the dump's labels give it, and so do an owner's 2011 notes on the floppy format
(reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=12827)). No build list or maker's update was found. The image is an owner's dump of two 27C256
EPROMs, read off line ([sources.md](https://wiki.jamtronix.com/s01/sources/index.md#firmware-builds-read)).

| ID | Part | Contents | Tag |
|---|---|---|---|
| L1 | the two chips | 32,768 bytes each, **not byte-interleaved**: joining them in alternate bytes gives less structured content than either chip alone, so they are two separate 8-bit chips, not a low and high pair | code |
| L2 | the second chip | the CPU program, at `0x8000`–`0xFFFF`: the vectors at the top (reset at `0xFFFC` gives `0x8002`), a tail of handler words that default to `0xB30D`; about 40 % used, 77 functions and about 5.8 KB of code, the rest tables (a `0123456789ABCDEF` digit table, a rising curve) and erased `0xFF` | code |
| L3 | the first chip | data tables, no vectors, ending in erased bytes; its head is a run of records with a rising index byte and a value each, a parameter, preset or pitch table not yet identified | code |
| L4 | strings | a full pass over the printable runs of both chips finds no test, diagnostic or service text, and the image carries no date, version or product string: the display is driven by codes, not ASCII | code |

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | reset at `0x8002`: `SEI`, `CLD`, then `CLT` (`0x12` at `0x8004`, a MELPS 740 instruction a stock 6502 does not have), the stack set to the top of `0x0100` | code |
| B2 | the I/O registers at `0x06`–`0x0F` set with `LDM`; zero page from `0x40` and the stack page cleared; 23-byte (`0x17`) records from `0x11F` set up; flag bits set with `SEB` and `CLB` | code |
| B3 | two set-up routines called (`0x9ACC`, `0x9C2F`): plain state set-up, with **no RAM or ROM self-test and no key read**, so no power-on key combination is acted on there | code |
| B4 | power on with a disk in the drive: the file ALL1 is loaded, then Play mode | documented ([operator's manual, p. 20](https://www.manualslib.com/manual/3337195/Akai-S01.html?page=20)) |
| B5 | power on with no disk, or a disk with no ALL1 file (S1000/S1100 library disks among them): a **default program held in the unit**, with a **test tone in bank 1**, then Play mode | documented ([operator's manual, p. 20](https://www.manualslib.com/manual/3337195/Akai-S01.html?page=20)) |
| B6 | no key held at power-on is documented | documented |
| B7 | settings marked as kept are those saved to disk; the chart notes which are | documented |
| B8 | an E34 error at start-up was traced by one owner to a floppy-emulator ribbon cable fitted the wrong way round | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=12827)) |

No test or service mode was found: not in the strings, not on the reset path. One entered from the main loop's key
scan is not ruled out, as that scan was not traced in full (code).

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | none from the maker is known; changing the program means a new program EPROM, which the CPU runs from `0x8000`. No loader over MIDI or from disk was found in the code | inferred; code (no loader found) |
| U2 | the EXM01 memory board is the only option | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | The exact MELPS 740 part and its clock, from a board photo |
| Q2 | Whether any version other than 1.0 was sold, and whether the unit shows its version anywhere |
| Q3 | Whether the main loop's key scan opens a test mode, as on Akai's larger samplers |
| Q4 | Where the CPU sees the data EPROM, and what its tables are |
