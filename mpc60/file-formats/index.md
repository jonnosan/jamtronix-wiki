# Akai MPC60: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | DRAM | sequences, songs, sounds and programs; all lost at power-off | documented |
| M2 | Battery-backed SRAM (2 KB) | system parameters (the PAR file's contents) | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp): the size) |
| M3 | 3.5-inch DD floppy | files, in the unit's own 793 KB format, or 720 KB as formatted by a PC (lower capacity) | documented |
| M4 | SCSI disk (option) | the same files, in partitions; Zip, Jaz and SyQuest named | documented |

File names are up to 16 characters; the type is a three-letter extension (documented). The disk layout itself is not
described in any source found.

## Formats

### File types (3.1)

| ID | Type | Holds | Tag |
|---|---|---|---|
| Y1 | SEQ | one sequence: tempo and changes, SMPTE offset, loop, per track name, channel and port, type, volume, program; the mixer for notes 35–98; the events | documented |
| Y2 | ALL | all 99 sequences and 20 songs | documented |
| Y3 | SND | one sound: sample data, tuning, volume, soft start and end | documented |
| Y4 | PGM | one program: pad-to-note map for 64 pads; per note the sound's name (no sound data), mode, alternates, switch points, envelope, velocity, tuning, poly mode, cutoffs; Note Variation and mixer data | documented |
| Y5 | APS | all eight programs, the active one, mixer source and master mixer; sounds are saved beside it as SND files | documented |
| Y6 | PAR | system parameters: MIDI channel names, tempo, sync, MIDI routing and filters, metronome, step-edit options and the last cursor positions | documented |
| Y7 | SET, ST1 (version 1 and 2) | sounds and their pad assignments; loaded by 3.1 through a pad-to-note conversion table | documented |
| Y8 | MIDI file (Standard MIDI File) | read and written only by the MIDI File Convert utility, on 720 KB disks | documented |

### Reported layouts

From [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-214.md), worked
out in MAME:

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Sample packing | three bytes hold two 12-bit samples | reported |
| L2 | SET header | 3,072 bytes before the sample data | reported |
| L3 | SND header (2.14) | 31-byte base header with a version field | reported |
| L4 | ALL format identifier | `04 02` in 2.14, `04 03` in 3.x; fixed bytes per sequence `0xCA` and `0x151` | reported |
| L5 | Sound slots in memory | 34 descriptors of 59 bytes in 2.14, 128 of 36 bytes in 3.10e | reported |

Sequence event coding, the SND body beyond its header and the floppy's directory are not decoded in any source found. [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads MPC60 `.SET` files, which hold their samples, and floppy images (`.IMG`, `.HFE`), mainly samples and names; its author lists several parameters as unknown (reported: [ConvertWithMoss formats](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md#akai-mpc60)).
