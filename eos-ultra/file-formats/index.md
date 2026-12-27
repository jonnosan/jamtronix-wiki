# E-mu EOS Ultra series: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/eos-ultra/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | Sample RAM | the bank's samples; lost at power-off | documented |
| M2 | CPU RAM (8 MB) | presets, sequences, the bank's structure; lost at power-off | documented |
| M3 | CPU flash above EOS | Resident Flash presets and sequences; RFX plug-ins | documented (EOS 4.0 addendum, 4.7 addendum) |
| M4 | Sound flash and ROM SIMMs | sounds kept at power-off; Write SIMM (4.10) authors a sound SIMM | documented |
| M5 | Hard disks, removable disks, CD-ROM, DVD | banks in E-mu's disk filesystem, or from 4.7 in EOS FAT | documented |
| M6 | 3.5-inch HD floppy | banks; DOS floppies with MIDI, WAVE and AIFF files and the OS files | documented |

## Formats

**The bank (`.E4B`) and the E-mu disk filesystem** are the ones described, from EOS 4.62 on a Classic, in
[e6400/file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md) [documented; inferred for the Ultra]. Ultras save chunks the Classic skips: the
RFX-32 setup, effect presets and programs (`RFs0`, `RFp0`, `RPIW`), and Multisetups from 4.6 (code, in
[e6400](https://wiki.jamtronix.com/e6400/file-formats/index.md#formats), from banks saved by Ultras).

**EOS FAT** (4.7, Ultras only) [documented: EOS 4.7 addendum]:

| ID | Item | Value | Tag |
|---|---|---|---|
| T1 | Volume | FAT12 on floppies, FAT16 near or below 1 GB, FAT32 above; chosen when formatting. EOS doesn't low-level format IDE disks | documented |
| T2 | Folders | up to 1,000, F000–F999; F999 is the root, fixed. About 170 on FAT16 and 74 on a floppy | documented |
| T3 | Files | up to 1,000 banks a folder, B000–B999 | documented |
| T4 | Names | `T.BBB-NAME.EXT`: type letter, number, name, extension; a file without the number gets one when listed | documented |
| T5 | Types | `E3B` (EIII bank), `E3X` (EIIIx), `ESI`, `E4B` (EIV bank), `E4R` (EIV ROM bank), `MID`, `WAV`, `AIF` | documented |
| T6 | E-mu disks | 100 banks a folder, 100 folders: Backup or Restore from a fuller FAT disk stops at 100 with an error | documented |
| T7 | Sharing | don't put a FAT disk on a SCSI bus shared with a PC: the PC may overwrite it | documented |
