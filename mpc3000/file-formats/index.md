# Akai MPC3000: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | sample DRAM, 2–16 MB | sounds; lost at power-off | the panel | documented |
| M2 | RAM and 4 KB battery-backed RAM | sequences and settings, as far as kept | the panel | documented (sequences); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), battery RAM) |
| M3 | 3.5-inch floppy | files; HD 1.44 MB or 2DD 793 KB for the MPC60 | DISK key | documented |
| M4 | SCSI hard disk | files in partitions | DISK key | documented |

The sampler formats its own floppies; floppies formatted for MS-DOS also work (documented). A hard disk image made by the sampler has a
partition table, boot sectors and FATs, with up to 23 partitions named A to W (reported:
[christian-frei/mpc3000-extractor](https://github.com/christian-frei/mpc3000-extractor)), so the filesystem is FAT-based (inferred).

## Formats

### File types

| ID | Extension | Holds | Tag |
|---|---|---|---|
| F1 | `.SEQ` | one sequence | documented |
| F2 | `.ALL` | all 99 sequences and 20 songs | documented |
| F3 | `.SND` | one sound | documented |
| F4 | `.PGM` | one program's assignments, without the sounds, which are saved as `.SND` files beside it | documented |
| F5 | `.APS` | all 24 programs, mixer and assignments, with their sounds as separate files | documented |
| F6 | `.PAR` | system settings | documented |
| F7 | `.SET`, `.ST1` | MPC60 sound sets, which it loads | documented |
| F8 | MIDI files | from 3.1, saved to and loaded from floppy | documented |

### Sound (`.SND`, version 2)

From [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) (`mpc3000.snd.v2.ksy`, from files of OS 3.10 and 3.11), little-endian:

| ID | Offset | Field | Tag |
|---|---|---|---|
| S1 | `0x00` | `01 02`: file and version | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S2 | `0x02` | name, 17 bytes | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S3 | `0x13` | level | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S4 | `0x14` | tune, signed, in 10-cent steps | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S5 | `0x15` | stereo flag | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S6 | `0x16`, `0x1A` | soft start and soft end, as positions in the sample | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S7 | `0x1E` | number of samples | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S8 | `0x22` | the sound's address in sound memory when saved; no use in the file | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S9 | `0x26` | 16-bit samples; the rate is 44.1 kHz | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |

The same project describes the MPC3000 `.PGM` and `.APS` (version 3) and sequence files, and
[christian-frei/mpc3000-extractor](https://github.com/christian-frei/mpc3000-extractor) converts `.SND` files to WAV, with the start and loop as markers. [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads MPC3000 `.PGM` programs with their `.SND` files (reported: [ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-mpc2000mpc2000xlmpc3000)).
