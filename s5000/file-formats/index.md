# Akai S5000 and S6000: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | sample RAM, 8–256 MB | samples, programs, multis; lost at power-off | the panel, SysEx, USB | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| M2 | flash | the OS and saved settings | power-on update; Utilities save settings | reported ([Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition/blob/main/docs/INSTALLATION.md)) |
| M3 | floppy, SCSI hard disks, removable drives, CD-ROM | files | Load and Save modes; disk SysEx | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| M4 | disk formats it writes | PC FAT (FAT32 on hard disks) | — | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| M5 | disk formats it reads | MS-DOS, FAT32, ISO 9660, S1000, S3000, E-mu, Roland (the codes of the disk-format query) | — | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| M6 | DOS disk handling in the OS | its own FAT code (`c\dosdisk.c`, `c\dos_boot.c`), with `FAT12`, `FAT16` and `FAT32` constants; it writes the volume label `S5000DISK-A` to DOS media | — | code |
| M7 | SCSI | `SCSI COPY`, `SCSI Disk Copy` and `SCSI ID#` pages, and a `TCB_SCSI_BACKUP` task | — | code |

S1000 and S3000 samples are turned into WAV as they load (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)). E-mu and
Roland disk support was not in OS 1.00 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)); later OS versions list both as disk formats (reported:
[tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)).

## Formats

The FAT filesystem is the standard one. The three file types below are summarised from
[tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md), whose page has every field; the [Z4 and Z8](https://wiki.jamtronix.com/z4/file-formats/index.md) use
the same file types.

### Common layout

| ID | Item | Value | Tag |
|---|---|---|---|
| L1 | Container | RIFF-style: a 12-byte header, then chunks of 4-character ID, 32-bit little-endian length, data | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| L2 | Padding | the sampler leaves stale memory in unused bytes when it saves; names are to be read by their length byte | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |

### Program (`.akp`)

| ID | Field | Meaning | Tag |
|---|---|---|---|
| A1 | header | `RIFF`, a length that is always 0, `APRG` | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| A2 | chunks | `prg `, `out `, `tune`, two `lfo `, `mods`, then one `kgrp` per keygroup | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| A3 | `prg ` +2 | number of keygroups; only this many `kgrp` chunks are read | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| A4 | `kgrp` | holds `kloc`, three `env ` (amp, filter, aux), `filt` and four `zone` chunks | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |

A program with a keygroup count of 0 crashed stock OS 2.14 when loaded from another machine's files; MADLABZ OS 2.15 fixes it
(reported: [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)).

### Multi (`.akm`) and sample (`.wav`)

| ID | Item | Meaning | Tag |
|---|---|---|---|
| W1 | `.akm` | header `RIFF`, length 0, `AMUL`; chunks `fx  ` (530 bytes of effects settings), `mver`, then one 48-byte `part` chunk per part | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |
| W2 | `.wav` | standard 16-bit PCM WAV with `fmt `, `fact`, `smpl` and `data` chunks; the `smpl` chunk carries Akai's own data (product `5E`, root note, tuning, loop, play start and end) and declares no standard loop, so other software sees none | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |

### Files moved over USB

The OS v2.14 image names the file types its ak.Sys transfers move ([K3](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md#K3)). Their layouts were
not read in the code.

| ID | Type | What it is | Tag |
|---|---|---|---|
| T1 | `.AKP` | program ([A1 to A4](#A1)) | code; reported (the layout) |
| T2 | `.AKM` | multi ([W1](#W1)) | code; reported (the layout) |
| T3 | `.WAV` | sample ([W2](#W2)) | code; reported (the layout) |
| T4 | `.MID` | standard MIDI file; the OS has a song file player ([Y2](https://wiki.jamtronix.com/s5000/midi-documented/index.md#Y2)) | code |
| T5 | `.ASC`, `.CFG`, `.SET` | named in the transfer code; what they hold was not read | code |
| T6 | `S56k Settings` | named beside the file types; its content was not read | code |

[git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes `.akp` and `.akm` files; its [AKP notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/AKAI_AKP_FORMAT.md) describe the program chunks of the S5000/S6000 and Z4/Z8 generations (reported).
