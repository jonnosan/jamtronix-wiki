# Roland S-770, S-750 and S-760: file and filesystem formats

What user data the device stores and how. The filesystem below is the one
[bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md) decoded and checked on
nine CD-ROMs; it is restated here in summary, and nothing was checked on a disk by us.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Wave and parameter RAM | one volume in use; lost at power-off | — | documented |
| M2 | 3.5" floppy, 2HD or 2DD | the system; sounds | Disk Tools | documented |
| M3 | SCSI hard disk, internal (S-770) or external | up to 128 volumes, 8,192 samples; the system | Disk Tools, SCSI | documented |
| M4 | CD-ROM, MO, removable cartridges | sound libraries; Roland's CD-ROMs carry a system too | SCSI | documented; reported ([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)) |
| M5 | EEPROM | system parameters | — | documented (S-770 service notes) |

## Formats

### The `S770 MR25A` filesystem

One layout for hard disks and CD-ROMs on all three models, in 512-byte blocks (reported: [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)).

| ID | Block | Contents | Tag |
|---|---|---|---|
| L1 | 0 | header: `S770 MR25A` at byte 4; free text at `0x20` naming the system and version (not to be relied on); the volume label at `0x100`; the filesystem size and the five object counts at `0x110`–`0x11D` | reported |
| L2 | 1028 | allocation table: one 16-bit entry per cluster, DOS-FAT style, data clusters from 2 | reported |
| L3 | 1284–1643 | directories of 32-byte records: volumes (128), performances (512), patches (1,024), partials (4,096) | reported |
| L4 | 1644 | sample directory, 8,192 records: name, class tag, links, first cluster, cluster count | reported |
| L5 | 2156 | volume, performance and patch parameters | reported |
| L6 | 3756 | partial parameters, 128 bytes each, four sample slots | reported |
| L7 | 4780 | sample parameters, 48 bytes each: start, sustain loop and release loop points in 24.8 fixed point, loop mode, original key | reported |
| L8 | 5548 on | sample data in clusters of 9,216 bytes (18 blocks) | reported |

No sample-rate field has been found in the sample record; [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/adr/0018-the-s7xx-sample-rate-is-measured.md) writes
44.1 kHz after measuring pitch, while [NutsoSix/sector9](https://github.com/NutsoSix/sector9) reads a rate code and treats one
value as 48 kHz (reported). The parameter blocks follow the SysEx address map's objects ([midi-documented.md](https://wiki.jamtronix.com/s-700/midi-documented/index.md)) (inferred).

### Floppies

The S-770 and S-760 use 1.44 MB and 720 KB disks (documented). Roland's S-770 floppy libraries hold the same objects;
[NutsoSix/sector9](https://github.com/NutsoSix/sector9) reads 54 of them (reported). The layout of sound floppies
is not written up publicly.

The S-760 System 2.24 floppy, from its image and the code that reads it (code):

| ID | Offset | Contents | Tag |
|---|---|---|---|
| Y1 | `0x0`–`0x1FF` | volume header: the filesystem's magic and the text `S-760 System Disk Ver. 2.24` with Roland's copyright | code |
| Y2 | `0x200`–`0x47FF` | allocation table; free entries hold `0x0F` | code |
| Y3 | from `0x4800` | the OS: 526,336 bytes of MCS-96 code in 37 modules ([boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#V9)) | code |
| Y4 | from about `0x87000` | resource strings: page names, messages | code |
| Y5 | near `0xF0000` | 1-bit font bitmaps | code |

The S-760's boot monitor accepts a disk only if the sector it reads holds `00 00 00 00`, then `S770 MR25A`, `00`
and a type byte, `0x40` or `0x50`, which selects one of two kinds of disk; after three failed tries it shows
`Not S-760 System Disk !` ([B12](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#B12)) (code).

### Other makers' and older formats

| ID | Format | Read by | Tag |
|---|---|---|---|
| X1 | S-550/S-330 libraries (floppy, CD-ROM) | S-770, S-750, S-760 (Convert Load) | documented |
| X2 | Akai S1000/S1100 on SCSI media | S-760 (not from floppy; not S3000 sounds) | reported ([Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)); documented ([Roland](https://www.roland.com/us/products/s-760/)) |
| X3 | SP-700 and S-770/750 sound data | S-760 | documented (S-760 manual) |

### Tools

| ID | Tool | Reads | Writes | Tag |
|---|---|---|---|---|
| W1 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) | S-7xx CD and disk images: every sample to WAV with loops and root key | — | reported |
| W2 | [NutsoSix/sector9](https://github.com/NutsoSix/sector9) | S-750, S-760, S-770 and DJ-70 images and floppies, played as a plugin | — | reported |
| W3 | [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) | its SDK has a Roland S-760/S-770 filesystem driver (read, write, delete, format) and an Akai one | yes | reported |
| W4 | [llamamusic.com's S-750/S-760/S-770/DJ-70 reader](https://llamamusic.com/s50s550/s50s550_updates_archive.html) | volume, performance, patch, partial and sample names | — | reported |
| W5 | [Chicken Systems Translator](https://www.chickensys.com/products2/translator/index.html) | Roland S-7xx among many formats; converts | yes | reported |
