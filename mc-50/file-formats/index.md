# Roland MC-50 and MC-50mkII: file and filesystem formats

What user data the MC-50 stores and how. The firmware and system disks are in [boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | DRAM, 256 KB | up to eight songs, the configuration, Super-MRP's sequence data; lost at power-off | the panel | documented ([owner's manual](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf)) |
| M2 | 3.5" 2DD disk in Super-MRC format | up to 108 song files, one configuration file and one sequence file a disk; a disk name | Mode 2 (load, save, delete, rename, verify), Mode 4 (initialise, back up, transfer, convert) | documented |
| M3 | 3.5" 2DD disk in MS-DOS format (mkII) | Standard MIDI Files, loaded and saved as MIDI FILE in Mode 2 | Mode 2 | documented ([mkII addendum](https://static.roland.com/assets/media/pdf/MC-50MKII_AD.pdf), [TurboStart](https://static.roland.com/assets/media/pdf/MC50mkIIts.pdf)) |
| M4 | Song files from MRC-500 and MRC-300 (the older MCs) | converted to Super-MRC by Mode 4's Convert | Mode 4 | documented |
| M5 | System disks | a program run in place of Super-MRC | key 3 at power-on, or Restart | documented; format not known |

A 2DD disk holds about 150,000 notes (reported: [Music Technology, Jan 1991](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761)).
On the MC-50, Standard MIDI Files need Roland's MRM-500 system disk, which converts between Super-MRC song files and
format 0 or 1 MIDI files and initialises PC-format disks (reported: [Music Technology, Mar 1991](https://www.muzines.co.uk/articles/roland-mrm-500/788)); Roland still issues it as an SDISK image (documented: [Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/)).

## Formats

### Disk

[roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/format-specification.md) reads song files
from disk images by name, with a catalogue file `MC500DIR.TNB` and songs named like `TNB00000.SNG`. Two projects read
the disk layout differently. [roland-super-mrc-tools' internals notes](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/internals.md) calls it a Roland catalogue in place of a PC-compatible FAT12 filesystem.
[ksmith211/Roland-MC500-AKAIXR10](https://github.com/ksmith211/Roland-MC500-AKAIXR10), which extracts files from 720 KB MC-50 disk images and converts SNG files to and from MIDI files,
reports a FAT12 BIOS parameter block on them (512-byte sectors, two sectors a cluster, 1,440 sectors). Which is right,
or whether both hold (a FAT12 volume holding Roland's catalogue file), is unresolved here; the sectors were not decoded
(reported).

| ID | Item | Value | Tag |
|---|---|---|---|
| G1 | Catalogue `MC500DIR.TNB` | 32-byte entries from offset `0100`: song title (16 ASCII bytes), file name stem (8), extension (3), 5 more bytes; an entry starting with `00` ends the list | reported ([roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/format-specification.md)) |

### Song file

All from [roland-super-mrc-tools' format notes](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/format-specification.md)
(reported); its author worked from MC-50 disks and checked the output against the unit's own MIDI file exports. Offsets
and lengths are 24-bit little-endian.

| ID | Offset | Contents | Tag |
|---|---|---|---|
| G2 | `0000`–`000F` | song title, ASCII | reported |
| G3 | `0010` | end of the song data | reported |
| G4 | `0020` | the rhythm track (bar by bar pattern list) | reported |
| G5 | `0030`, `0033` | the tempo track's start and length | reported |
| G6 | `0040`–`00BF` | eight 16-byte track entries, start and length of phrase tracks 1–8 | reported |
| G7 | `00C0` | the rhythm notes | reported |
| G8 | `00F1` | starting tempo | reported |
| G9 | `02A0` | rhythm pattern table, 22 bytes a pattern, with a 16-character name and the bar length | reported |
| G10 | track events | 6 bytes each: status, delta time (one byte, 96 clocks a beat), two data bytes, gate time (two bytes, low first); `FE` with a count skips 256 clocks a step; `FF` ends the track | reported |

The configuration file, the sequence file and Super-MRP's data are not decoded.
