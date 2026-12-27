# ESI: file and filesystem formats

What user data the ESI samplers store and how. The OS is in [boot-and-firmware.md](https://wiki.jamtronix.com/esi/boot-and-firmware/index.md); sample
dumps are in [midi-documented.md](https://wiki.jamtronix.com/esi/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Sample RAM (SIMMs) | the current bank; lost at power-off | the panel | documented |
| M2 | SCSI hard disks, removable disks, CD-ROMs; SD cards in a SCSI2SD | banks, in the EMU3 filesystem; up to 14 GB with OS 3.02 | Load Bank, Save Bank; Master/Global 7 | documented; reported ([emu3fs](https://github.com/dagargo/emu3fs)) |
| M3 | 3.5" floppy, 1.44 MB (high density recommended) | banks saved to floppy (from 1.04); on early software, presets and samples could not load from floppy | Save Bank; Disk Utilities | documented; reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |
| M4 | Zip disk (Turbo Zip, or fitted) | as M2 | as M2 | documented (brochure) |
| M5 | Imports | Emax II and Akai S1000/S1100 data over SCSI, and EIII/EIIIX banks; Master/Global 5 saves a bank in EIII form | Master/Global 0 and 5 | documented; reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |

Floppy emulators have an "E-mu ESI/EOS" interface mode for these drives (reported: [HxC](https://hxc2001.com/), as on the [E6400](https://wiki.jamtronix.com/e6400/file-formats/index.md)).

## Formats

### EMU3 filesystem

The filesystem of the Emulator III, ESI and Emulator IV families, documented by others
([emu3fs](https://github.com/dagargo/emu3fs), [sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU));
the [E6400](https://wiki.jamtronix.com/e6400/file-formats/index.md#emu3-disk-filesystem-scsi-disks-cd-roms) page has the superblock in detail.

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Blocks | 512 bytes, little-endian fields | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| F2 | Superblock | starts `EMU3`; block count; directory list, file list and cluster table, each a start and a length; data start; cluster count and size | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| F3 | Folders | on EIII-family disks, including the ESI's, only one directory is used; the Emulator IV adds folders at the root | reported ([emu3fs](https://github.com/dagargo/emu3fs)) |
| F4 | CDs | 512-byte blocks, so a non-SCSI reader needs a loop device on Linux | reported ([emu3fs](https://github.com/dagargo/emu3fs)) |

### ESI bank

| ID | Field | Value | Tag |
|---|---|---|---|
| B1 | Magic | the 16 bytes "EMU SI-32 v3" padded with spaces and a zero; Emulator IIIX banks have "EMULATOR 3X" instead, and are nearly identical | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| B2 | Bank name | 16 bytes after the magic | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| B3 | Presets | up to 256; their offsets from `0x17CA`, their data from `0x2B72` | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| B4 | Samples | up to 999; their offsets from `0x1BD2` | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| B5 | Audio | uncompressed 16-bit little-endian PCM, each sample right after the last | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |
| B6 | Filter Q | 0x80–0xFF in ESI presets (0 by default in EIII banks) | reported ([sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)) |

Tools that read or write these banks: [emu3bm](https://github.com/dagargo/emu3bm) (EIII-family bank manager),
[mpc2emu](https://github.com/lentferj/mpc2emu) (reads and writes EIIIX/ESI banks), [EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor)
(macOS, ESI-32 banks), [samplerdisc](https://github.com/bmxcode/samplerdisc) (EMU3 CD images to WAV) and
[EMXP](https://www.emxp.net/), and [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) (reads and writes ESI and EIIIX banks and EMU3 CD images; [its EIII bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EIII_FORMAT.md)) (reported). EOS samplers load ESI-32 banks and can back up to an ESI-32 drive
(documented: [E-mu, EOS 4.0 manual](https://medias.audiofanzine.com/files/e-mu-eos-4-manual-476441.pdf); see [E6400](https://wiki.jamtronix.com/e6400/file-formats/index.md)).
