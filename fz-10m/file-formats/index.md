# Casio FZ-10M: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/fz-10m/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | wave RAM, 2 MB | voices, banks, effect settings, samples | lost at power-off (not stated) | documented |
| M2 | 3.5-inch 2HD floppy | full, bank, voice and effect dumps; program files | Data Dump sub-mode | documented |
| M3 | MIDI or the 25-pin port | the same dumps, to another FZ or a computer | Data Dump sub-mode, device MIDI or PORT | documented |
| M4 | SCSI disk (FZ-20M) | the same, through HDD Operator | the optional program | reported ([Sound On Sound, August 1989](https://www.muzines.co.uk/articles/casio-fz20m-sampler/5621)) |

## Formats

### Disk

| ID | Item | Value | Tag |
|---|---|---|---|
| D1 | Geometry | 80 tracks, 2 sides, 8 sectors of 1,024 bytes; 1,280 sectors, 1,310,720 bytes | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); documented (programmer's reference) |
| D2 | Interleave | 3:1 | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| D3 | Logical sector | track × 16 + side × 8 + sector | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)); documented (FZ-1 service manual) |
| D4 | Drive | spins at 360 rpm, so a PC drive needs a changed speed to read it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp), [Rainer Buchty](http://www.buchty.net/casio/)) |
| D5 | Formatting | a low-level format alone is not enough: the three management sectors must be written | reported ([Rainer Buchty](http://www.buchty.net/casio/)) |

### Management sectors

| ID | Sector | Contents | Tag |
|---|---|---|---|
| G1 | first | disk name (12 bytes), a name tag, a copy of the name, then an allocation table: one word a track, one bit a sector, the high byte for side 1 | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| G2 | second | directory, files 1–32 | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| G3 | third | directory, files 33–64 | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |

Each directory entry has a 12-byte name, a type byte, a disk number and the number of the file's first sector (reported: [Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)). The page's offsets for the entry size and the allocation table do not add up; check against the code of [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1) before relying on them.

### File types

| ID | Type | Holds | Tag |
|---|---|---|---|
| Y1 | 0 | full dump | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| Y2 | 1 | voice dump | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| Y3 | 2 | bank dump | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| Y4 | 3 | effect dump | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| Y5 | 4 | sequencer data | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)) |
| Y6 | 5 | program (runs at 6000h) | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)); documented (programmer's reference) |

### A file

The first sector of a file is a data information sector: up to 255 pairs of start and end sector numbers for the file's fragments, and at the end the numbers of banks, voices and wave blocks (reported: [Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html)). The data blocks are 1,024 bytes of the program's own structures, packed as in Casio's programmer's reference, which gives voice parameters in 256-byte groups and banks in 656-byte groups (documented).

### Dump files on a PC

Dumps captured over MIDI or the port are kept as `.fzf` (full), `.fzb` (bank), `.fzv` (voice) and `.fze` (effect) files; [stdjon/fzutility](https://github.com/stdjon/fzutility) converts them to an XML form and WAV, and [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1) builds them from WAV and writes disk images (reported).
