# Oberheim DPX-1: file and filesystem formats

What user data the device stores and how. The DPX-1 reads other makers' disks and converts them. How the 2.2
program tells the formats apart, and what it reads from each, is [below](#how-the-22-code-reads-each-format), read
from the code with no unit; the source machines' own formats are described in their folders where they exist.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample RAM, 1 MB | the loaded sounds and presets; lost at power-off | — | documented |
| M2 | 5.25" floppy | Emulator II performance disks | LOAD DISK | documented |
| M3 | 3.5" floppy | Prophet 2000-series, Mirage, Akai S900 and DPX backup disks | LOAD DISK | documented |
| M4 | CD-ROM (CDS3) | Optical Media's libraries, loaded as if from floppy; the drive starts the load | the CDS3's keypad | documented |
| M5 | HDX-20 hard disk | 20 MB in 19 banks | its own manual (not seen) | documented |

## Formats

### What it reads

The display shows the format found while loading (documented).

| ID | Format | Display | Data on the source | Notes | Tag |
|---|---|---|---|---|---|
| R1 | E-mu [Emulator II](https://wiki.jamtronix.com/emulator-ii/file-formats/index.md) | `E2` | 8-bit companded | performance disks only: library disks lack data the DPX-1 needs | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| R2 | Sequential [Prophet 2000, 2002, 2002+](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md) | `P2` | 12-bit linear | disks of samples without presets cannot be used; dynamic allocation, mode 4 and the 2002+'s fixed outputs are reproduced; a bad block can be skipped by pressing EXECUTE again | documented |
| R3 | Ensoniq Mirage (DSK-8, DMS-8) | `En` | 8-bit | all three of a disk's setups load at once; mono mode mapped to fixed voices | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| R4 | [Akai S900](https://wiki.jamtronix.com/s900/file-formats/index.md) | not stated | 12-bit | from 2.1; one-shot, reverse, velocity to filter and bend range from 2.2 | documented |
| R5 | CD-ROM | `Cd` | the library's own | | documented |
| R6 | Sample dump | `UF` | universal format | received over MIDI, not a disk | documented |
| R7 | DPX backup | `dP`, or the source's code with the right-hand decimal point lit | Oberheim's own | from 2.2; the left decimal point shows saved settings | documented |

### The DPX backup disk

Written from 2.2, on 3.5" double-sided double-density disks only, after formatting them in the unit (about two
minutes, with a verify). It holds the samples and their playback settings in Oberheim's own layout, so only a DPX-1
reads it; it loads faster than the source disk. The SP function adds the panel settings: patch number, channel and
omni, fine tune, controllers, MIDI echo, filter limit, dual oscillator, filter and transpose offsets. The layout itself
is not published (documented: [addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)).

### Floppy emulators

Owners recommend HFE images for every format, IMG being enough for S900 disks; an Emulator II image cannot be loaded
from an emulator fitted in the 3.5" bay, so Emulator II sounds are kept as DPX backups ([r-massive.com](https://zine.r-massive.com/oberheim-dpx-1-archive/)) (reported).

The DPX-1's own disk format, presumably that of its backup disks (inferred), is 80 cylinders on two sides at
250 kbit/s MFM, with six sectors a track of mixed sizes, five of 1,024 bytes and one of 512 (IDs 0 to 5), which a PC
floppy controller does not write; [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) takes it as a `.DPX` image (reported: [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=2669)).

## How the 2.2 code reads each format

Read from the 2.2 program; nothing was loaded on a unit. Six format objects, numbered 0 to 5, sit in two method arrays
(`0x4029a8` and `0x4029f0`), each record 18 bytes: a format ID byte, then a load method, a detect method and two more
operations. The dispatcher `FUN_0040374a` asks each detect method in turn whether the first sector of the disk, or the
SysEx buffer at `0x1370` for MIDI, is its format; the first to answer yes loads it (code). The Mirage detector always
says yes, so it is in effect the fallback, tried last (code). The CD-ROM is read as if it were a floppy (documented).

The code identifies three of the six formats outright, the sample dump standard, Oberheim's backup and the E-mu
frame. The other three are named here by what their detectors look for and by what the documents say the unit
reads; the label is tagged inferred until each format's directory code is read end to end.

Every loader fills one internal recording form, the one the voice code plays (code):

| ID | Offset | Field | Tag |
|---|---|---|---|
| E1 | `+0x06` | sample start, an address in sample memory (`0x800000` up) | code |
| E2 | `+0x0a` | sample end; the length in words is (end − start) / 2 + 1 | code |
| E3 | `+0x0e` | direction: 0 forward, anything else reverse | code |
| E4 | `+0x0f`, `+0x11`, `+0x1a` | loop-mode flags | code |
| E5 | `+0x12`, `+0x16` | loop 1 start and end | code |
| E6 | `+0x1c`, `+0x20` | loop 2 start and end | code |

Presets and key zones go into a buffer in work RAM from about `0xa266`: a header, then preset records of `0x271` bytes
from `0xa282` and zone records of `0x24` bytes from `0xa463`, indexed by preset number 0 to `0x2f` (code). A sample's
playback rate is not among the fields traced.

### Emulator II

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G1 | Format ID, label | `0x07`; E-mu (the frame carries E-mu's maker ID `0x18`); its loader is the one for Emulator II sounds | code; reported (the label) |
| G2 | Detect | the buffer starts `F0 18` and ends `F7`; tested on the SysEx buffer at `0x1370` | code |
| G3 | Directory, headers | parsed by the format's own load method, inside the E-mu frame; the fields are not traced | code |
| G4 | Samples | 8-bit companded on the source; expanded into the 12-bit word store; the expansion routine is not traced | inferred (the source's depth, from the format's label; the routine) |

The same detector is what makes the unit take an `F0 18` SysEx without complaint
([midi-undocumented.md](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md#U1)).

### MIDI sample dump standard

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G5 | Format ID, label | `0x06`; the MIDI sample dump standard, shown as `UF` | code; documented (the display) |
| G6 | Detect | the buffer starts `F0 7E`; the byte at `+3`, `0x01` or `0x03`, picks the dump-header or data-packet handling (tables at `0x403104` and `0x40310a`) | code |
| G7 | Headers | the standard's own dump header: sample format, period, length and loop points | code; documented (the standard) |
| G8 | Samples | the standard allows any resolution; the unit keeps 12 bits in each 16-bit word | code |

### Oberheim DPX-1 backup

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G9 | Format ID, label | `0x0a`; Oberheim's own backup disk | code |
| G10 | Detect | the first sector holds the 27-byte text `(c)1987 Oberheim/ECC DPX-1` (the copy in ROM is at `0x4152a6`); a second routine also scans the raw track for `A1 A1 FE` address marks | code |
| G11 | Headers | the original format's code in the byte at sector `+0x1c` (the one shown with the decimal point lit); sample pointers in the bytes at `+0x52` and `+0x5a`; a disk-type byte of `0x09` takes a path of its own | code |
| G12 | Samples | already in the unit's own 12-bit form, so loaded almost as they are | code |

### Akai S900

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G13 | Format ID, label | `0x03`; Akai S900 by the detector's test and the directory's shape | code (the ID); inferred (the label, strongly) |
| G14 | Detect | 11 spaces (`0x20`) at offset `0x17b`, a space-padded directory name; needs at least `0xE00` bytes read | code |
| G15 | Directory | read in blocks of `0xE00` (3,584) bytes, addressed from a base of `0x9600`; an allocation map at buffer `+0x2CF`, each byte times `0x100` giving a 256-byte block address; the directory at `+0x332` | code |
| G16 | Sample start, length | the data pointer little-endian at `+0x4C0`–`+0x4C1`, the length or end as 24 bits at `+0x4C2`–`+0x4C4` | code |
| G17 | Samples | 12-bit on the source; repacked into the 12-bit word store; the repacking routine is not traced | inferred (the source's depth, from the format's label; the routine) |

### Prophet 2000, 2002, 2002+

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G18 | Format ID, label | `0x01`; the Prophet 2000 series, the format left once the others are placed | code (the ID); inferred (the label) |
| G19 | Detect | the byte at sector offset 6 is `0x00` and the byte at `0x0e` is `0x7e` (`~`); needs at least `0x400` bytes | code |
| G20 | Headers | fields around offsets 6 and `0x0e`; the full directory parse is not traced | code |
| G21 | Samples | 12-bit on the source; repacked almost directly | inferred (the source's depth, from the format's label; the repacking) |

### Ensoniq Mirage

| ID | Item | What the code does | Tag |
|---|---|---|---|
| G22 | Format ID, label | `0x05`; the Mirage, whose disks carry no signature to test | code (the ID); inferred (the label) |
| G23 | Detect | none: the method always matches, so it is the fallback, tried last | code |
| G24 | Directory | voice and allocation methods at `0x40b562` and `0x40b292` walk a list; the directory parse is not traced | code |
| G25 | Samples | 8-bit linear on the source; shifted up to 12 bits | inferred (the source's depth, from the format's label; the shift) |

### Load errors

| ID | Display | Meaning | Tag |
|---|---|---|---|
| G26 | `bS` | bad sample: an error in the sample data | documented |
| G27 | `dE` | disk error, in the control data | documented |
| G28 | `SE` | MIDI sample error | documented |
| G29 | `IE` | internal error, in the conversion | documented |

## Open questions

| ID | Question |
|---|---|
| Q1 | Each format's conversion loop, from disk to `0x800000`: the expansion of the 8-bit Emulator II and Mirage data and the repacking of the 12-bit Prophet and Akai data |
| Q2 | The Akai S900, Prophet and Mirage labels, by reading each format's directory code end to end |
| Q3 | How an Emulator II performance disk reaches the detector that tests for an E-mu SysEx frame |
| Q4 | Where each format's sample rate lands in the recording form |
