# Emulator III: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md); how a dump travels over MIDI or USB is in the midi-* files. This
file is the data once it is off the wire or off the disk.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample and program RAM, not kept at power-off | the bank in use | the panel | inferred |
| M2 | Internal hard disk, 40 MB, and external SCSI disks | banks, the OS, the trims | the disk functions | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)); documented (trims: [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| M3 | 3.5-inch floppy | banks in pieces (a full 8 MB takes many disks), the OS | the disk functions | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)) |
| M4 | CD-ROM over SCSI | libraries | read only | reported ([emu3fs](https://github.com/dagargo/emu3fs), which mounts such CDs) |

## Formats

### Floppy

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Geometry | 80 tracks × 2 sides × 10 sectors of 512 bytes: 1,600 sectors, 800 KB | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |

### EMU3 disk filesystem

Shared with the ESi and EIV families and the E6400; this repo's [E6400 file formats](https://wiki.jamtronix.com/e6400/file-formats/index.md#emu3-disk-filesystem-scsi-disks-cd-roms)
page has the field table from that machine's code. In outline, as [emu3fs](https://github.com/dagargo/emu3fs) and
[sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) describe it:

| ID | Item | Value | Tag |
|---|---|---|---|
| E1 | Blocks | 512 bytes, little-endian fields | reported ([emu3fs](https://github.com/dagargo/emu3fs); [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| E2 | Block 0 | `EMU3`, then the block count and where the directory list, file list, cluster table and data start; a cluster size of 32 KB or a power of two above it; a 16-bit checksum at `0x1FE` | reported ([emu3fs](https://github.com/dagargo/emu3fs); [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| E3 | Cluster table | 16-bit entries: 0 free, `0x7FFF` last cluster of a file, `0x8000` reserved | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| E4 | Files | 16-character names; a bank number kept apart from the name; 100 banks to the one EIII folder | reported ([emu3fs](https://github.com/dagargo/emu3fs)) |
| E5 | System files | the OS is a system-type file numbered above the banks; `E3 Main Code` is number 109 (`0x6D`) | reported ([emu3fs](https://github.com/dagargo/emu3fs)); the E6400's own reading agrees ([E6400 file formats](https://wiki.jamtronix.com/e6400/file-formats/index.md#emu3-disk-filesystem-scsi-disks-cd-roms)) |
| E6 | Folders | the EIII sees only the first folder; the EIV family allows more | reported ([emu3fs](https://github.com/dagargo/emu3fs)) |

### EIII bank

| ID | Item | Value | Tag |
|---|---|---|---|
| K1 | Header | starts with the text `EMULATOR THREE ` and the bank name, 16 bytes each | reported ([sampler_doc, EIII bank formats](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| K2 | Presets | up to 100, through a table of 32-bit offsets; each starts with a 16-character name, then controller routings and more | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU); [emu3bm](https://github.com/dagargo/emu3bm)) |
| K3 | Samples | up to 99, through a second offset table; the offsets imply at most 4 MB of samples in a bank of this layout | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)); the limit inferred there |
| K4 | Variants | EIII (`.e3b`), EIIIX (`.e3x`) and ESi bank layouts differ; [emu3bm](https://github.com/dagargo/emu3bm) makes banks for the EIIIX and ESi-2000 | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU); [emu3bm](https://github.com/dagargo/emu3bm)) |
| K5 | Earlier work | Phil Tipping's annotations, credited by [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) ([decode-emu](http://www.philizound.co.uk/freebies/software/decode-emu/decode-emu.html)) | reported |
| K6 | Other readers | Awave Studio reads `.EB3`, `.E3B`, `.E3X`; EOS on the E6400 converts EIII banks and saves EIIIX ones | reported ([Awave Studio 12.9, KVR](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471); [E6400 file formats](https://wiki.jamtronix.com/e6400/file-formats/index.md#formats)) |
| K7 | Converter | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) reads and writes EIII, EIIIX and ESI banks (`.e3b`, `.e3x`, `.esi`), floppy sets and EMU3 disk and CD images; its [EIII bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EIII_FORMAT.md) give the header, address tables, presets, zones and samples | reported |
