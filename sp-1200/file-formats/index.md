# SP-1200: file and filesystem formats

What user data the SP-1200 stores and how. The OS's place on the disk is in [boot-and-firmware.md](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md);
the sample dump is in [midi-documented.md](https://wiki.jamtronix.com/sp-1200/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sound RAM (dynamic) | the 32 sounds; lost at power-off | the panel | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| M2 | Program RAM (dynamic) | the OS, songs, segments, mixes, channel assignments; lost at power-off | the panel | documented ([service manual](https://archive.org/details/emu-sp-1200-service-manual-1987_202010)) |
| M3 | 3.5" floppy, double sided, double density | the OS, sequences, sounds | DISK 0–9 | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| M4 | SP-12 cassettes, JL Cooper MidiDisk | SP-12 sequences and sounds, read only | the power-on importer ([boot-and-firmware.md](https://wiki.jamtronix.com/sp-1200/boot-and-firmware/index.md#power-on-keys)) | documented ([owner's manual](https://archive.org/details/synthmanual-emu-sp-1200-owners-manual)) |
| R1 | Reissue: SD memory card | files and folders: save, rename, delete; imports classic disk images in `.HFE` form | the panel | documented ([Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/)) |

## Formats

### Disk operations

What each operation moves, from the owner's manual (documented):

All rows: documented (owner's manual), unless a row says otherwise.

| ID | Key | Operation | Moves |
|---|---|---|---|
| D0 | DISK 0 | Load sequences and sounds | everything |
| D1 | DISK 1 | Save sequences | all songs, segments, mixes and channel assignments |
| D2 | DISK 2 | Save sounds | all sampled sounds |
| D3 | DISK 3 | Load sequences | as D1 |
| D4 | DISK 4 | Load segment | one segment |
| D5 | DISK 5 | Load sounds | all sounds |
| D6 | DISK 6 | Load sound | one sound |
| D7 | DISK 7 | Catalog sequences | lists segments on the disk |
| D8 | DISK 8 | Catalog sounds | lists sounds by their three-letter names |
| D9 | DISK 9 | Format, or copy software | the OS with the sounds and sequences in memory, or the OS alone |

The operations D0 and D6 and the catalog keys are inferred from the manual's order; the manual names them without numbers.

### Disk layout

Not decoded. The floppy holds the OS as well as the data (documented). Classic disks are read by floppy emulators fitted
to the unit, and HFE images of them load on the reissue (documented: [Rossum, SP-1200 product page](https://www.rossum-electro.com/products/sp-1200/);
an HxC emulator fitted to a classic unit is reported in the [HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?f=14&t=714)).

### Sound

A sound is 12-bit linear at 26.04 kHz, at most 2.5 s, with a forward loop and a six-letter name with a three-letter
abbreviation (documented). Its byte layout on disk is not decoded.
