# Akai Z4 and Z8: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/z4/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | memory, 16–512 MB | samples, programs, multis, songs; lost at power-off | the panel, SysEx, USB | documented |
| M2 | battery-backed settings | the Utilities settings | the panel; SysEx `06`/`07` | documented; reported ([watzo/aksy](https://github.com/watzo/aksy)) |
| M3 | SCSI, USB and internal IDE disks, CD-ROM | files in folders | Load and Save modes; disk SysEx | documented |
| M4 | disk formats | DOS FAT16 and FAT32, formatted by the sampler | Save or Load, UTILITY, DISK FORMAT | documented |

## Formats

The filesystem is standard FAT. Files are saved and loaded by type: samples, programs, multis, songs (Standard MIDI Files), and projects
(documented). The sampler also loads WAV files and the files of these other samplers (documented):

| ID | Maker, model | Files | Tag |
|---|---|---|---|
| L1 | Akai S1000, S3000 | samples, programs | documented |
| L2 | Akai S5000, S6000 | samples, programs, multis | documented |
| L3 | E-mu EIII | samples, programs | documented |
| L4 | Roland, E-mu EIV CD-ROMs | from OS 1.45 | documented (V1.45 notes, excerpt) |

### Program (`.akp`), multi (`.akm`), sample (`.wav`)

The Z4 and Z8 use the S5000/S6000's file types: RIFF-style `.akp` programs and `.akm` multis, and WAV samples (reported:
[connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000](https://github.com/connectivezone/Aksys-Win11-Shim-S56-Z48-MPC4000), [marcel-lev/mpc4000-tools](https://github.com/marcel-lev/mpc4000-tools)).
The S5000/S6000 layout is on the [S5000 page](https://wiki.jamtronix.com/s5000/file-formats/index.md#formats). Whether the Z series adds chunks or fields for its extra
features (Drum programs, 24-bit and 96 kHz samples, a third filter stage) is not known; the WAV files may be 24-bit (inferred from the
24-bit sampling).

[git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes `.akp` and `.akm` files; its [AKP notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_AKP_FORMAT.md) describe the program chunks of the S5000/S6000 and Z4/Z8 generations (reported).

### Type tags in the OS image

Read in the OS 1.45 image off line; the layouts behind them were not decoded.

| ID | Text in the image | What it marks | Tag |
|---|---|---|---|
| G1 | `Z4_BACKUP`, `Z8_BACKUP` | the whole-unit backup file, one tag for each model; the OS's backup writers put it in | code |
| G2 | `APRG`, `AMUL` | program and multi data | code |
| G3 | `WAVEfmt`, `factdata` | WAV file chunk names | code |
