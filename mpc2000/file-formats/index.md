# Akai MPC2000 and MPC2000XL: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | sample SIMMs, 2–32 MB | sounds; lost at power-off | the panel | documented |
| M2 | FMX008M flash board, 8 MB (option) | sounds kept over power-off | the XL manual's Flash ROM chapter: format, save, delete, edit | documented |
| M3 | floppy, 2HD or 2DD | files; also the Classic's OS | LOAD and SAVE | documented |
| M4 | SCSI disks; the XL's ATA (Zip) drive | files in partitions | LOAD and SAVE | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), ATA) |

## Formats

### Filesystem

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Layout | FAT12 or FAT16, with Akai's 16.3 file names: eight more name characters kept in bytes 12–19 of the directory entry | reported ([izzyreal/akaifat](https://github.com/izzyreal/akaifat)) |
| L2 | Folders | the XL has folders; the Classic has none | reported ([dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack), a folders mod for the Classic only) |

### File types

| ID | Extension | Holds | Tag |
|---|---|---|---|
| T1 | `.SND` | one sound | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| T2 | `.PGM` | one program | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| T3 | `.APS` | all programs and sounds | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| T4 | `.SEQ`, `.ALL` | a sequence; all sequences and songs | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| T5 | `.MID` | Standard MIDI Files | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| T6 | other machines | MPC60 and MPC3000 sounds and sequences (sequences in the XL), S1000 and S3000 sounds | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000), [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)); documented (XL manual, MPC60 files) |

### Sound (`.SND`, MPC2000XL)

From [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) (`mpc2000xl.snd.ksy`, files of OS 1.20), little-endian:

| ID | Offset | Field | Tag |
|---|---|---|---|
| S1 | `0x00` | `01 04` | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S2 | `0x02` | name, 17 bytes | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S3 | `0x13`, `0x14`, `0x15` | level; tune, signed; stereo flag | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S4 | `0x16`, `0x1A` | start, end | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S5 | `0x1E` | number of frames | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S6 | `0x22`, `0x26` | loop length in frames; loop on | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S7 | `0x27` | number of beats | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S8 | `0x28` | sample rate, 16 bits | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| S9 | `0x2A` | 16-bit samples; twice the frame count for stereo | reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |

[obi199/MPC2000-File-Converter](https://github.com/obi199/MPC2000-File-Converter) converts between `.SND` and WAV. [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads MPC2000 and MPC2000XL `.PGM` programs with their sounds, and CD-ROM and hard-disk images (reported: [ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-mpc2000mpc2000xlmpc3000)).
