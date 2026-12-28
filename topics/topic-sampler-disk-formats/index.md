# Sampler disk formats

How the samplers in this repo store sounds on disk, and the public tools that read, write or convert each format:
Akai and E-mu, then Roland, Yamaha, Ensoniq, Kurzweil, Casio, Korg, Sequential and Oberheim. The formats run from Quick
Disks holding one sample a side and floppy track formats that no PC can read, through fixed memory images (Roland's
S-550, Sequential's Prophet 2000) and each maker's own block filesystems (Akai's S900 and S1000 layouts, E-mu's EMU3,
Roland's S-7xx, Ensoniq's, Yamaha's SFS), to the PC FAT disks and memory cards of later models.

Each row comes from a device folder; follow its link for the layout and the evidence. **No disk or image was read for
this page.** Most of what is known comes from other people's tools, and a tool's claim about its own coverage is tagged
reported: none of them was run here. Tags: **documented** (the maker's documents), **reported** (a tool, MAME, a review),
**code** (from the [E6400](https://wiki.jamtronix.com/e6400/index.md) firmware read), **inferred**. See the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
Libraries on these disks are usually the makers' or third parties' copyrighted sounds; this page is about formats only.

## The formats

### Akai

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F1 | [S612 Quick Disk](https://wiki.jamtronix.com/s612/file-formats/index.md) | S612 (MD280 drive) | 2.8" Quick Disk | one sample a side, with its loop, edit settings and tuning; differs from the S700's | documented; reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=21288)) |
| F2 | [S700 Quick Disk](https://wiki.jamtronix.com/x7000/file-formats/index.md) | S700, X7000 | 2.8" Quick Disk, 128 KB over two sides | one spiral track a side; a sample with the programs that use it on each side | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/x7000.cpp)) |
| F3 | [S900 floppy](https://wiki.jamtronix.com/s900/file-formats/index.md#floppy) | S900, S950 | 3.5" DD, 800 KB; HD 1.6 MB on the S950 | MFM, 80 tracks, 2 sides, 5 (HD: 10) sectors of 1,024 bytes; 1 KB blocks; 64 directory entries of 24 bytes, then a 2-byte map entry a block; sample, program, drum and overall-settings files | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/), [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp)) |
| F4 | [S900 hard disk](https://wiki.jamtronix.com/s900/file-formats/index.md#hard-disk) | S900, S950 | hard disk through an interface option, about 64 MB at most | volumes of S900 files | reported ([akaiutil](https://sourceforge.net/projects/akaiutil/)) |
| F5 | [S1000 floppy](https://wiki.jamtronix.com/s1000/file-formats/index.md#floppy) | S1000, S1100; read by later models | 3.5" DD or HD | 80 cylinders, 2 sides, 1,024-byte sectors (5 or 10 a track); 64 entries in block 0; a 16-bit little-endian allocation word a block at `0x600` | reported ([lakai](https://lakai.sourceforge.net/docs/readfloppy.html), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| F6 | [S1000 hard disk](https://wiki.jamtronix.com/s1000/file-formats/index.md#hard-disk) | S1000, S1100 | SCSI disk, magneto-optical, CD-ROM | partitions and volumes, 128 entries a volume; the OS on the first volume | documented (Akai's 2.0 notes); reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html)) |
| F7 | [S3000 floppy and volumes](https://wiki.jamtronix.com/s3000/file-formats/index.md#directory) | S2800, S3000, S3200, CD3000; the XL models and S2000 | floppy; SCSI disk, magneto-optical, CD-ROM | the S1000 layout with a 512-entry directory (from `0x1400` on a floppy) and S3000 file types (`0xF0` program, `0xF3` sample) | reported ([akaitools](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html), [yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS/blob/main/docs/FINDINGS.md)) |
| F8 | [S3000XL OS file](https://wiki.jamtronix.com/s3000xl/file-formats/index.md#operating-system-file) | S2000 (and the XL's disk OS) | floppy or hard disk | the OS saved as a file the boot ROM loads | reported ([yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS), [LA-2500/LA-S3000XL](https://github.com/LA-2500/LA-S3000XL)) |
| F9 | [DAT backup](https://wiki.jamtronix.com/s1000/file-formats/index.md#dat-backup) | S1000 (IB104), S3000 (IB-302D) | DAT, as a digital audio stream | a backup of memory or a disk, recoverable bit-exact from a WAV recording | documented (Akai's 2.0 notes); reported ([kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode)) |
| F10 | [S01 floppy](https://wiki.jamtronix.com/s01/file-formats/index.md) | S01 | 3.5" DD or HD | numbered files that can't be named: single samples or an "All" file; layout not published | documented |
| F11 | [S5000 files](https://wiki.jamtronix.com/s5000/file-formats/index.md) | S5000, S6000; Z4, Z8 | floppy, SCSI and (Z) IDE and USB disks, CD-ROM | PC FAT (FAT32 on hard disks; FAT16 or FAT32 on the Z4); `.akp` programs, `.akm` multis and `.wav` samples in a RIFF-style chunk container | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)); documented (Z4/Z8 user guide) |
| F12 | [MPC60 floppy](https://wiki.jamtronix.com/mpc60/file-formats/index.md) | MPC60, MPC60-II | 3.5" DD, the unit's own 793 KB format (or 720 KB from a PC) | `SEQ`, `ALL`, `SND`, `PGM` files; two 12-bit samples in three bytes | documented (manual); reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/stock-214.md)) |
| F13 | [MPC3000 files](https://wiki.jamtronix.com/mpc3000/file-formats/index.md) | MPC3000 | floppy (HD, or the MPC60's DD format), SCSI disk | `.SEQ`, `.ALL`, `.SND` (version 2), `.PGM` | documented (manual); reported ([izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai)) |
| F14 | [MPC2000 filesystem](https://wiki.jamtronix.com/mpc2000/file-formats/index.md#filesystem) | MPC2000, MPC2000XL | floppy, SCSI, the XL's ATA (Zip) | FAT12 or FAT16 with Akai's 16.3 names: eight more name characters in bytes 12–19 of the directory entry; folders on the XL only | reported ([izzyreal/akaifat](https://github.com/izzyreal/akaifat)) |

### E-mu

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F15 | [Emulator floppy](https://wiki.jamtronix.com/emulator/file-formats/index.md) | Emulator | 5.25" floppy | two sounds, upper and lower; the track format was decoded by the Software Preservation Society; `.emufd` images; `.E1B`, `.E1H` banks | reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/)) |
| F16 | [Emulator II floppy](https://wiki.jamtronix.com/emulator-ii/file-formats/index.md) | Emulator II, II+ | 5.25" DS/DD | library disks (samples and the OS) and performance disks (banks); 160 tracks of `0xE00` bytes by E-mu's debug ROM notes; `.emuiifd` and `.eii` images | documented (owner's manual, EII service manual); reported ([HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/)) |
| F17 | [Emax floppy](https://wiki.jamtronix.com/emax-ii/file-formats/index.md) | Emax, Emax II | 3.5" DD, 800 KB | 80 tracks, 2 sides, 10 sectors of 512 bytes, numbered from 1; the OS first, then bank and sample data; an Emax II bank saved compressed loads on an Emax; `.em1`, `.em2` and the OS as `.emx` on PCs | reported ([emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt), [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/)); documented (sharing) |
| F18 | [Emulator III floppy](https://wiki.jamtronix.com/emulator-iii/file-formats/index.md) | Emulator III | 3.5", 800 KB | 80 tracks × 2 sides × 10 sectors of 512 bytes; a large bank spans many disks | documented (EIII diagnostics manual) |
| F19 | [EMU3 filesystem](https://wiki.jamtronix.com/esi/file-formats/index.md) | Emulator III, ESI, Emulator IV, E6400 family, Ultras | SCSI disks, removable disks, CD-ROM | 512-byte blocks, little-endian; block 0 starts `EMU3` with the block count and where the directory list, file list, cluster table and data start; 16-character names, the bank number kept apart; one folder of 100 banks on the EIII and ESI, folders at the root from the EIV | reported ([dagargo/emu3fs](https://github.com/dagargo/emu3fs), [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU)); code (the [E6400's reading](https://wiki.jamtronix.com/e6400/file-formats/index.md)) |
| F20 | [EIII and ESI banks](https://wiki.jamtronix.com/emulator-iii/file-formats/index.md) | Emulator III, EIIIX, ESI | files on EMU3 disks | headers `EMULATOR THREE `, `EMULATOR 3X` and `EMU SI-32 v3`; up to 100 presets through a table of offsets (256 presets and 999 samples on the ESI) | reported ([FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU), [dagargo/emu3bm](https://github.com/dagargo/emu3bm)) |
| F21 | [EOS banks (`.E4B`)](https://wiki.jamtronix.com/e6400/file-formats/index.md) | Emulator IV, E6400 family, Ultras | files on EMU3 disks or DOS floppies | a `FORM` file of chunks: `TOC1`, `E4Ma` (multimap), `E4P1` presets, `E3S1` samples, `E4s1` sequences; EOS reads EIII, ESi and EII banks and writes EIIIX ones | code ([E6400](https://wiki.jamtronix.com/e6400/file-formats/index.md)) |
| F22 | [EOS floppy](https://wiki.jamtronix.com/e6400/file-formats/index.md) | Emulator IV, E6400 family, Ultras | 1.44 MB floppy | no filesystem: a 76-byte header on block 0, then one bank as a raw stream, over as many disks as it needs, with the bytes of each word swapped | code ([E6400](https://wiki.jamtronix.com/e6400/file-formats/index.md)) |
| F23 | [EOS DOS floppy](https://wiki.jamtronix.com/e6400/file-formats/index.md) | the same | 1.44 MB floppy | FAT12 with 8.3 names: banks, EIIIX exports, MIDI files, WAV and AIFF | code ([E6400](https://wiki.jamtronix.com/e6400/file-formats/index.md)) |
| F24 | [EOS FAT](https://wiki.jamtronix.com/eos-ultra/file-formats/index.md) | Ultras, from EOS 4.7 | hard disks, removable disks | a FAT filesystem for banks, besides EMU3 | documented (EOS 4.7 addendum) |
| F25 | [SP-12 files](https://wiki.jamtronix.com/sp-12/file-formats/index.md) | SP-12, SP-12 Turbo | Commodore 1541 floppy; cassette; JL Cooper MIDIdisk | stored as a Commodore 64 stores files; a full Turbo's sounds may need two disks | documented (owner's manual); reported ([Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684)) |
| F26 | [SP-1200 floppy](https://wiki.jamtronix.com/sp-1200/file-formats/index.md) | SP-1200 (E-mu); Rossum's reissue | 3.5" DS/DD; the reissue's SD card | the OS, sequences and sounds on each disk; the reissue imports classic disk images as `.HFE` | documented (owner's manual; [Rossum](https://www.rossum-electro.com/products/sp-1200/)) |

### Roland

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F27 | [S-550 floppy](https://wiki.jamtronix.com/s-550/file-formats/index.md) | S-50, S-550, S-330 (and W-30, by its tools) | 3.5" DD, 720 KB | MFM, 80 tracks, 2 sides, 9 sectors of 512 bytes; no directory: the system program, then patch, function, MIDI and tone parameters, the tone list and wave banks A and B at fixed offsets; bytes 4–7 name the model; 12-bit samples, two in three bytes | reported ([s550util](https://github.com/giulioz/s550util), [MAME](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp)) |
| F28 | [S-550 CD-ROM](https://wiki.jamtronix.com/s-550/file-formats/index.md#cd-rom) | S-550 with the CD-5 | CD-ROM | Roland's own layout, opening with `* ROLAND S-550 *`; 16-bit samples by one tool's notes | reported ([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc), [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md)) |
| F29 | [S-7xx filesystem (`S770 MR25A`)](https://wiki.jamtronix.com/s-700/file-formats/index.md) | S-770, S-750, S-760 (and DJ-70, SP-700, by their tools) | SCSI disks, CD-ROM, MO | 512-byte blocks; `S770 MR25A` at byte 4 of block 0; a DOS-FAT-style table of 16-bit cluster entries; directories of 128 volumes, 512 performances, 1,024 patches, 4,096 partials and 8,192 samples; data in clusters of 9,216 bytes; no sample-rate field found | reported ([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)) |
| F30 | [S-7xx floppy](https://wiki.jamtronix.com/s-700/file-formats/index.md#floppies) | S-770, S-750, S-760 | 3.5" HD 1.44 MB or DD 720 KB | the same objects as F29; the S-760 system floppy's outline (header, allocation table, OS from `0x4800`) read from code, sound floppies not written up publicly | documented; reported ([NutsoSix/sector9](https://github.com/NutsoSix/sector9)); code (the S-760 system floppy) |
| F31 | [SP-404 card](https://wiki.jamtronix.com/sp-404/file-formats/index.md#sp-404) | SP-404 | internal flash, CompactFlash 32 MB–1 GB | Roland's own 44.1 kHz sample format; not decoded publicly | documented |
| F32 | [SP-404SX card](https://wiki.jamtronix.com/sp-404/file-formats/index.md#sx-and-a-folders) | SP-404SX, SP-404A | SD or SDHC, formatted by the unit | `ROLAND/SP-404SX/SMPL/` holds 120 WAV or AIFF files named by bank and pad, and `PAD_INFO.BIN`, 120 records of 32 bytes; `PTN/` holds patterns of 8-byte events at 96 ticks a quarter note; the unit marks the card's MBR | documented; reported ([uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools), [MatthewCallis/super-pads](https://github.com/MatthewCallis/super-pads), [jeromeboivin/404next](https://github.com/jeromeboivin/404next)) |
| F33 | [SP-404MKII project](https://wiki.jamtronix.com/sp-404/file-formats/index.md#mkii-folders) | SP-404MKII | internal eMMC; SD (FAT32, exFAT from 5.50) | `PROJECT_nn` folders: `PADCONF.BIN` (`RFPD`, 160 pad records), `RFWV` samples (a 512-byte header, then 48 kHz 16-bit big-endian PCM), patterns at 480 ticks a quarter note | reported ([TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2/blob/main/docs/re/02-files.md), [iare-digital/open404](https://github.com/iare-digital/open404/blob/main/docs/PROTOCOL.md)) |

### Yamaha

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F34 | [TX16W floppy](https://wiki.jamtronix.com/tx16w/file-formats/index.md) | TX16W | 3.5" DD, 720 KB | MSX-DOS FAT12, 80 tracks, 2 sides, 9 sectors of 512 bytes; two sectors numbered 0 on track 0, side 1, that a PC can't write, which Yamaha's OS demands; only the first FAT is kept up to date; `.Wxx` waves (`LM8953` header, 12-bit samples two in three bytes), `.Vxx` voices, `.Uxx` performances, the OS as `T8WSYS.SYS`. Typhoon reads plain DOS disks | reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [SoX](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c), [yu2924/TXWConvert](https://github.com/yu2924/TXWConvert)) |
| F35 | [A-series floppy](https://wiki.jamtronix.com/a5000/file-formats/index.md#floppy) | A3000, A4000, A5000 | 3.5" HD or DD | FAT12 with numbered 8.3 names; the real names and paths in a `YAMAHA.SYM` catalogue; every object a file starting `FSFSDEV3SPLX` and its type (`SMPL`, `SBNK`, `PROG`, `SEQU`) | reported ([tphzz/axklib](https://tphzz.github.io/axklib/axklib/floppy.html)) |
| F36 | [Yamaha SFS](https://wiki.jamtronix.com/a5000/file-formats/index.md#hard-disk-sfs) | A3000, A4000, A5000 | SCSI disks, ZIP, MO | big-endian; `YAMAHA_dev3` disk header with up to 8 partitions; a cluster bitmap kept twice; 72-byte index records; 32-byte directory entries. The only kind of disk the A4000 saves to | reported ([tphzz/axklib](https://tphzz.github.io/axklib/axklib/sfs-filesystem.html), [A-Series emulator findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md)) |
| F37 | [A-series CD-ROM](https://wiki.jamtronix.com/a5000/file-formats/index.md#cd-rom) | A3000, A4000, A5000 | CD-ROM | ISO 9660, volumes as folders | reported ([tphzz/axklib](https://tphzz.github.io/axklib/axklib/cdrom.html)) |

### Ensoniq

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F38 | [Ensoniq disk](https://wiki.jamtronix.com/asr-10/file-formats/index.md) | EPS, EPS-16 Plus, ASR-10 | 3.5" DD 800 KB (EPS), HD 1.6 MB (ASR); SCSI disks, CD-ROM | 512-byte blocks; device ID block 1, OS block 2, root directory in blocks 3–4 of 26-byte entries, then a FAT of 3-byte entries; file types by model (instruments `03` on all three) | reported ([Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html), [jforsten/epslin](https://github.com/jforsten/epslin)) |
| F39 | [Giebler images](https://wiki.jamtronix.com/asr-10/file-formats/index.md#pc-image-and-file-formats) | PC files of F38 | files | `.EDE`/`.EDA`: a 512-byte header with a table of skipped blocks, then the disk; `.EFE`/`.EFA` (and `.INS`): a 512-byte header, then one file; `.GKH`, an older image | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/012.html)) |

### Kurzweil

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F40 | [K2 object file (`.KRZ`, `.K25`, `.K26`)](https://wiki.jamtronix.com/k2000/file-formats/index.md) | K2000, K2500, K2600 | DOS floppies and SCSI disks (FAT); ISO 9660 CD-ROMs from K2000 3.87 | a 32-byte header (`PRAM` and the offset of the sample data), then objects, each with its size as a negative number, a hash of type and ID, a name and its data; then 16-bit big-endian PCM | documented (media: [Kurzweil](https://kurzweil.com/k2500r/)); reported ([xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz)) |

### Casio

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F41 | [FZ floppy](https://wiki.jamtronix.com/fz-10m/file-formats/index.md#disk) | FZ-1, FZ-10M, FZ-20M | 3.5" HD, 1.28 MB, at 360 rpm | 80 tracks, 2 sides, 8 sectors of 1,024 bytes, 3:1 interleave; three management sectors (name and allocation table, two directory sectors of 32 files each); files of full, voice, bank, effect, sequencer or program data, each opening with a list of its fragments | reported ([Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); documented (programmer's reference) |
| F42 | [FZ dump files](https://wiki.jamtronix.com/fz-10m/file-formats/index.md#dump-files-on-a-pc) | the same | PC files | `.fzf` full, `.fzb` bank, `.fzv` voice and `.fze` effect dumps, captured over MIDI or the 25-pin port | reported ([stdjon/fzutility](https://github.com/stdjon/fzutility), [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1)) |

### Korg

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F43 | [DSM-1 floppy](https://wiki.jamtronix.com/dsm-1/file-formats/index.md) | DSM-1 | 3.5" HD, 1.6 MB | 80 cylinders, 2 sides, 10 sectors of 1,024 bytes; Performance disks hold one system, Work disks single multisounds; the directory is not decoded publicly | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)); documented (disk kinds) |
| F44 | [DSS-1 floppy](https://wiki.jamtronix.com/dsm-1/file-formats/index.md) | DSS-1; read by the DSM-1 | 3.5" DD, 800 KB | 80 cylinders, 2 sides, 5 sectors of 1,024 bytes; up to four systems a disk | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)); documented |

### Sequential

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F45 | [Prophet 2000 floppy](https://wiki.jamtronix.com/prophet-2002/file-formats/index.md) | Prophet 2000, 2002, 2002+; the Studio 440 uses the same physical layout | 3.5", one side (420 KB) or two (840 KB) | no filesystem: an image of memory; a track is five 1,024-byte sectors and one of 256 bytes; sounds, presets and maps on track 0, a disk ID `(C)SEQUENTIAL1985` in its short sector; 12-bit samples, two in three bytes; extra program code on each disk | reported ([p2000floppy](https://sourceforge.net/projects/p2000floppy/), [DOSputin's notes](https://gist.github.com/DOSputin/63a071205b2a0cc253a6c19b3329094f), [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus)) |

### Oberheim

| ID | Format | Models | Medium | Layout in brief | Tag |
|---|---|---|---|---|---|
| F46 | [DPX backup disk](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#the-dpx-backup-disk) | DPX-1, from 2.2 | 3.5" DS/DD, formatted in the unit | the samples and playback settings in Oberheim's own layout, with the panel settings if asked; read only by a DPX-1; not published. The first sector carries the text `(c)1987 Oberheim/ECC DPX-1` and, at `+0x1c`, the code of the format the sounds came from | documented ([DPX-1 2.1 and 2.2 addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)); code (the [signature and header bytes](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#oberheim-dpx-1-backup)) |

## The tools

What each tool does with each format, as its own pages say (reported). Links go to the project.

### For Akai formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T1 | [akaiutil](https://sourceforge.net/projects/akaiutil/) | command line, GPL | F3, F4, F5, F6, F7 | reads, writes and formats S900, S950, S1000 and S3000 floppies, hard disks and images (it lists the S2000 and XL models); WAV conversion |
| T2 | [akaifs](https://aeb.win.tue.nl/linux/fs/akaifs/akaifs.html) | Linux kernel module | F5, F6, F7 | mounts S1000, S2000 and S3000 media |
| T3 | [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/) | disk tools and a [format summary](https://lsnl.jp/~ohsaki/software/akaitools/S3000-format.html) | F6, F7 | works on S1000 and S3000 disks over SCSI |
| T4 | [lakai](https://lakai.sourceforge.net/docs/readfloppy.html) | library and notes | F5 | SysEx over SCSI to S1000-family samplers; notes on reading their floppies |
| T5 | [pageorge/Akai-S3000-Floppy-Disk-Editor](https://github.com/pageorge/Akai-S3000-Floppy-Disk-Editor) | editor | F7 | reads and writes S3000-format floppy images |
| T6 | [kmi9000/akaidatdecode](https://github.com/kmi9000/akaidatdecode) | converter | F9 | turns S1000 and S3000 DAT backups, recorded as WAV, into disk images |
| T7 | [MAME's S900 floppy format](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp) | emulator code | F3 | reads S900 and S950 floppy images, DD and HD |
| T8 | [HxC Quick Disk firmware](https://hxc2001.com/docs/gotek-floppy-emulator-hxc-firmware/pages/quickdisk.html) | drive emulator | F1, F2 | Gotek firmware serving `.QD` images to the MD280, S700 and X7000 |
| T9 | [FlashFloppy Quick Disk](https://github.com/keirf/FlashFloppy/wiki/Quick-Disk) | drive emulator | F2 | Gotek firmware with Quick Disk emulation; the X7000 tested |
| T10 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | commercial converter | F3 | reads S900 and S950 floppy images (and CDs, for the S950) |
| T11 | [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools) | library and apps | F11 | documents `.akp`, `.akm` and the chunk container; transfers files over USB |
| T12 | [cornelius-k/akp-maker](https://github.com/cornelius-k/akp-maker) | generator | F11 | creates `.akp` program files |
| T13 | [watzo/aksy](https://github.com/watzo/aksy) | Python library | F11 | disk functions and file transfers over USB on the S5000, S6000, Z4 and Z8 |
| T14 | [pishsmiley/Z4xfer](https://github.com/pishsmiley/Z4xfer) | Windows app | F11 | browses a Z4's disks and copies files over USB |
| T15 | [Tubbritt/S56K-Editor](https://github.com/Tubbritt/S56K-Editor) | closed-source editor | F11, F5, F7 | S5000/S6000 transfers; reads S1000 and S3000 images |
| T16 | [christian-frei/mpc3000-extractor](https://github.com/christian-frei/mpc3000-extractor) | converter | F13 | reads and writes MPC3000 floppy and hard-disk images; sounds to WAV |
| T17 | [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) | format descriptions | F13, F14 | Kaitai descriptions of `.SND`, `.PGM`, `.APS`, `.ALL` and `.MID` (MPC3000 and MPC2000XL) |
| T18 | [izzyreal/akaifat](https://github.com/izzyreal/akaifat) | library | F14 | reads and writes Akai FAT12 and FAT16 volumes with 16.3 names |
| T19 | [obi199/MPC2000-File-Converter](https://github.com/obi199/MPC2000-File-Converter) | converter | F14 | converts between WAV and `.SND` |
| T20 | [gzproduction95-a11y/mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools) | research notes and tools | F12 | MPC60 file layouts for 2.14 and 3.10e, worked out in MAME |
| T37 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | converter, with [format notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/) | F1, F2, F3, F5, F6, F7, F11, F12, F13, F14 | reads S612, S700 and X7000 Quick Disk images, S900 and S950 images, MPC60 `.SET`, MPC2000/3000 `.PGM`; reads and writes S1000 and S3000 images and `.akp`; byte-level notes for the Quick Disk and `.akp` formats |

### For E-mu formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T21 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | drive emulator and software | F15, F16, F17 | reads and writes Emulator I (`.emufd`), Emulator II (`.emuiifd`, `.eii`) and Emax (`.em1`, with `emaxos.emx`) images; its Gotek firmware serves them |
| T22 | [EMXP](https://www.emxp.net/) | disk and file utility | F17, F20 | Emax and Emax II files on floppy, Zip and CD; ESI-32, 2000 and 4000 files; partly Emulator II and III; WAV import |
| T23 | [emx](https://synth-diy.org/yg-archives2/raw/emax/files/3_EmaxUtil/2_emx.txt) | DOS program | F17 | reads, writes and formats Emax and Emax II floppies; saves a floppy as a `.em2` file and the OS as `.emx` |
| T24 | [Awave Studio](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) | commercial converter | F15, F16, F17, F20 | from version 12.9 reads `.E1B`, `.E1H`, `.EII`, `.EB1`, `.EM1`, `.EB3`, `.E3B` and `.E3X` banks |
| T25 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | Linux kernel module | F19 | mounts EIII, ESI and EIV disks and CDs |
| T26 | [dagargo/emu3bm](https://github.com/dagargo/emu3bm) | bank manager | F20 | creates EIII, EIIIX and ESi-2000 banks; adds and extracts samples; imports SFZ |
| T27 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | converter | F19, F20, F21 | reads and writes EIIIX and ESI banks, `.E4B` banks and EMU3 disk and CD images |
| T28 | [Mistahbrock/EMU3-Editor](https://github.com/Mistahbrock/EMU3-Editor) and [EMU3-Disk-Manager](https://github.com/Mistahbrock/EMU3-Disk-Manager) | macOS editor | F19, F20, F21 | `.E4B` read and write, EIII and ESi banks, EMU3 disk images |
| T29 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | converter, with [format notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/) | F15, F16, F17, F19, F20, F21 | reads and writes Emulator and Emulator II disk images, Emax and Emax II banks, EIII, EIIIX and ESI banks, `.E4B`, and EMU3 CD and disk images; byte-level notes for each |
| T30 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc) | format notes | F19, F20, F21 | field-by-field notes on EMU3, `.E4B` and the EIII and ESI banks, with an ImHex pattern |
| T31 | [covert-skunkworks/E-mu-systems-Floppy-Image-Tool](https://github.com/covert-skunkworks/E-mu-systems-Floppy-Image-Tool) | image tool | F22, F23 | reads and writes EOS bank floppies and DOS floppies, with the byte swap |
| T32 | [Strikelesss/OpenSoundbankConverter](https://github.com/Strikelesss/OpenSoundbankConverter) | converter | F21 | `.E4B`, sequences included |
| T33 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) | converter | F19 | EMU3 CD-ROM images to WAV |
| T34 | [emu.tools](https://www.emu.tools/) | web app | F19, F21 | a viewer for EMU3 images and `.E4B` banks |
| T35 | [SP12 Sound ROM Creator Tools](https://zine.r-massive.com/?p=5771) | ROM tools | the SP-12's sound ROMs | encodes WAV files into replacement sound ROMs and decodes the factory ones |
| T36 | [Rossum SP-1200](https://www.rossum-electro.com/products/sp-1200/) | the reissue itself | F26 | imports classic SP-1200 floppy images as `.HFE` from its SD card |

### For Roland formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T38 | [giulioz/s550util](https://github.com/giulioz/s550util) | command line | F27 | Peter Heitzer's s550util: lists S-50, S-550 and S-330 images and extracts tones to WAV; carries the 1992 `rs12.h` layout |
| T39 | [dobbymoodge/roland-sampler-tools](https://github.com/dobbymoodge/roland-sampler-tools) | command line | F27 | Gary Murakami's 1992 rs12 package: disk label, contents and a full dump as text; samples to 8-bit raw |
| T40 | [gordonjcp/s50tools](https://github.com/gordonjcp/s50tools) | command line | F27 | writes a mono sample into a tone and bank of an S-series disk or image |
| T41 | [laurenrad/RLook](https://github.com/laurenrad/RLook) | RISC OS app | F27 | explores 12-bit Roland disk images |
| T42 | [Chentempe/S-330-Archiver](https://github.com/Chentempe/S-330-Archiver) | macOS app | F27 | images S-330 floppies and converts the tones to WAV, with a recovery mode |
| T43 | [MAME's Roland floppy format](https://github.com/mamedev/mame/blob/master/src/lib/formats/roland_dsk.cpp) | emulator code | F27 | reads and writes `.out` and `.w30` images |
| T44 | Roland's [SDISK](https://www.roland.com/us/support/by_product/all/general_apps_tools/49358457-b7ba-46b3-b6ac-6f7bba9e2bf8/) and [OmniFlop](http://www.shlock.co.uk/Utils/OmniFlop/OmniFlop.htm) | Windows floppy tools | F27 | copy Roland 720 KB floppies to `.out` images and back |
| T45 | [llamamusic.com's disk image readers](https://llamamusic.com/s50s550/s50s550_updates_archive.html) | web page | F27, F28, F29 | list names and system versions from S-50/S-550 floppy, hard-disk and CD images, and the names in S-7xx images |
| T46 | [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc) | converter, with [format notes](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md) | F29 | S-7xx CD and disk images to WAV, with loops and root keys; checked on nine CD-ROMs |
| T47 | [NutsoSix/sector9](https://github.com/NutsoSix/sector9) | sampler plug-in | F27, F29, F30 | plays 12-bit Roland disks and S-750, S-760, S-770 and DJ-70 images and floppies |
| T48 | [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) | emulator and SDK | F29 | its SDK has an S-760/S-770 filesystem driver: read, write, delete, format |
| T49 | [Chicken Systems Translator](https://www.chickensys.com/products2/translator/index.html) | commercial converter | F29, F38, F40 | reads and writes Roland S-7xx, Ensoniq and Kurzweil formats among many |
| T50 | [TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2) | editor and librarian | F33 | documents `RFWV` and `PADCONF.BIN`; moves files over the MKII's USB serial link |
| T51 | [iare-digital/open404](https://github.com/iare-digital/open404) | Go library | F33 | the MKII's USB protocol, with notes on its sample and pattern files |
| T52 | [gsterlin/sp404mk2-tools](https://github.com/gsterlin/sp404mk2-tools) | notes and scripts | F33 | `PADCONF.BIN` and pattern files |
| T53 | [oblivia-simplex/404-stems](https://github.com/oblivia-simplex/404-stems) | command line | F33 | arranges MKII project files as stems |
| T54 | [uttori/uttori-data-tools](https://github.com/uttori/uttori-data-tools) | library | F32, F33 | parses the SX's `PAD_INFO.BIN` and SX and MKII patterns |
| T55 | [MatthewCallis/super-pads](https://github.com/MatthewCallis/super-pads) | app | F32 | manages SX card samples, pad settings and patterns |
| T56 | [bobgonzalez/spEdit404](https://github.com/bobgonzalez/spEdit404) | editor | F32 | reads, edits and writes SX pattern files |
| T57 | [TylerOderkirk/ptn2midi](https://github.com/TylerOderkirk/ptn2midi) | converter | F32 | SX patterns and samples to MIDI and SoundFont |
| T58 | [alei1180/sp-404-audio-converter](https://github.com/alei1180/sp-404-audio-converter) | web app | F32, F33 | converts audio to the WAV forms the SX, A and MKII take |

### For Yamaha formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T59 | [SoX](https://sourceforge.net/p/sox/code/ci/master/tree/src/tx16w.c) | audio converter | F34 | reads and writes TX16W wave files (format `txw`) |
| T60 | [yu2924/TXWConvert](https://github.com/yu2924/TXWConvert) | converter | F34 | waves to WAV; whole disks (performances, voices, waves) to SFZ |
| T61 | [TX16W to WAV Converter](https://zine.r-massive.com/yamaha-tx16w-archive/) | converter | F34 | HFE and IMG images, and Yamaha or Typhoon files, to WAV, as that archive page lists it |
| T62 | Sonic Charge Cyclone ([download page](https://soniccharge.com/download)) | emulator plug-in | F34 | emulates the whole TX16W running Typhoon 2000; its Floppy Baker makes disk images |
| T63 | [tphzz/axklib](https://github.com/tphzz/axklib) | library, command line and app | F35, F36, F37 | browses, imports, exports and authors A-series floppies, SFS hard disks and CD-ROMs; tested on an A4000 and an A5000 |
| T64 | [finny76/A5005-FB](https://github.com/finny76/A5005-FB) | emulator | F36 | the A-Series emulator of the A4000 and A5000; its [findings](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) describe SFS disks |

### For Ensoniq formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T65 | [jforsten/epslin](https://github.com/jforsten/epslin) and its fork [handsthatstrike/EpsLinNeo](https://github.com/handsthatstrike/EpsLinNeo) | command line | F38, F39 | floppies, SCSI and CD media, IMG, EDE and EDA images, EFE files; formats disks |
| T66 | [thoralt/ensoniqfs](https://github.com/thoralt/ensoniqfs) | Total Commander plug-in | F38, F39 | mounts disks and ISO, IMG, BIN, GKH, EDE, EDA, EDT and EDV images |
| T67 | [mikewolak/epstool](https://github.com/mikewolak/epstool) | image tool | F38, F39 | images, HFE, EFE import and export |
| T68 | [kmi9000/asr10utils](https://github.com/kmi9000/asr10utils) | utilities | F38 | disks and files of the EPS, EPS-16 Plus and ASR |
| T69 | [alfnot/asrepstool](https://github.com/alfnot/asrepstool) | converter | F38, F39 | WAV to EFE files and HFE floppy images |
| T70 | [EnDiskEx](https://sourceforge.net/projects/endiskex/) | extractor | F38, F39 | bulk extraction from raw, GKH, EDE and EDA images |
| T71 | [Giebler Enterprises](https://www.giebler.com/) | DOS programs | F38, F39 | EDE, the disk extractor, and EDM, the disk manager |
| T72 | [R-Massive Ensoniq archive tools](https://zine.r-massive.com/ensoniq-asr-eps-archive/) | converters | F39 | WAV2EFE, EFE2WAV and image converters |
| T73 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | commercial converter | F38, F40 | reads EPS-16 Plus and ASR-10 CDs and floppy images, and K2000, K2500 and K2600 CDs |

### For Kurzweil formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T74 | [KurzFiler](https://sourceforge.net/projects/kurzfiler/) | Java editor | F40 | lists, edits, extracts and builds KRZ, K25 and K26 files |
| T75 | [xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz) | converter | F40 | WAV to KRZ, K25, K26 and Forte files |
| T76 | [c-g-dev/krz2wav](https://github.com/c-g-dev/krz2wav) | converter | F40 | KRZ to WAV; extracts KRZ files from Kurzweil CD images |
| T77 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | converter | F40 | converts libraries to the K2000 and builds disk and CD images |

### For Casio, Korg and Sequential formats

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T78 | [jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1) | command line | F41, F42 | formats, lists and adds files to FZ disk images; WAV to voice; builds full dumps |
| T79 | [stdjon/fzutility](https://github.com/stdjon/fzutility) | converter | F42 | FZ dump files to XML and WAV |
| T80 | [Rainer Buchty's Casiorama toolkit](http://www.buchty.net/casio/) | Linux tools and notes | F41 | FZ-1 disk toolkit, with the disk format |
| T81 | [MAME's FZ-1 driver](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp) | emulator code | F41 | FZ-1, FZ-10M and FZ-20M driver, not yet working; its floppy set-up gives the geometry and drive speed |
| T82 | [R-Massive DSS-1 and DSM-1 archive](https://zine.r-massive.com/?p=6555) | converters | F43, F44 | CopyQM images to IMG and HFE; a DSS-1 program lister |
| T83 | [p2000floppy](https://sourceforge.net/projects/p2000floppy/) | command line, GPL | F45 | Prophet 2000 images to SysEx, WAV and listings, and SysEx back to images |
| T84 | [computerdisco/prophet-2012-plus](https://github.com/computerdisco/prophet-2012-plus) | editor and librarian | F45 | imports and exports `.hfe` and `.img` images; Studio 440 tools; its format checked on 227 disks |

### For several makers

| ID | Tool | Kind | Formats ([above](#the-formats)) | What it does |
|---|---|---|---|---|
| T85 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | converter, with a [format list](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/README-FORMATS.md) | F27, F28, F29, F30, F33, F36, F38, F39, F40, F41, F42 | reads S-50-series disks and CD-5 CDs, S-7xx disk and CD images, SP-404MKII projects, A4000/A5000 hard-disk images, Ensoniq images and files, KRZ/K25/K26 and FZ images and dumps; writes S-7xx CD images, MKII projects, KRZ files and FZ floppy images |
| T86 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | drive emulator and software | F34, F43, F44, F45 | images TX16W ([forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5938)), DSM-1 and DSS-1 ([forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)) and Prophet 2000 ([forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=5648)) disks, and stands in for their drives |

## Which samplers read other disks

| ID | Sampler | Reads | Tag |
|---|---|---|---|
| X1 | [S700, X7000](https://wiki.jamtronix.com/x7000/file-formats/index.md) | S612 samples | reported ([Sound On Sound, Jan 1987](https://www.muzines.co.uk/articles/akai-x7000-sampling-keyboard/1493)) |
| X2 | [S950](https://wiki.jamtronix.com/s950/file-formats/index.md) | S900 disks fully; S1000 disks with the extra bits dropped | documented |
| X3 | [S1000](https://wiki.jamtronix.com/s1000/file-formats/index.md) | S900 and S950 floppies: samples and, from OS 2.0, programs | documented (Akai's 2.0 notes) |
| X4 | [S01](https://wiki.jamtronix.com/s01/file-formats/index.md) | S1000 and S1100 samples; S900 and S950 floppies by one review and not by another | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362), [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)) |
| X5 | [S3000](https://wiki.jamtronix.com/s3000/file-formats/index.md), [S3000XL](https://wiki.jamtronix.com/s3000xl/file-formats/index.md) | S900, S950, S1000, S1100 (and on the XL, S2000 and S3000) disks, without their effects files | reported ([Sound On Sound](https://www.muzines.co.uk/articles/raising-the-standard/10525), [Sound On Sound](https://www.soundonsound.com/reviews/akai-s3000xl)) |
| X6 | [S5000](https://wiki.jamtronix.com/s5000/file-formats/index.md) | MS-DOS, FAT32, ISO 9660, S1000, S3000, E-mu and Roland disks | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| X7 | [Z4, Z8](https://wiki.jamtronix.com/z4/file-formats/index.md) | S1000, S3000, S5000 and EIII media; Roland and E-mu EIV CD-ROMs from OS 1.45 | documented (user guide, Akai's 1.45 notes) |
| X8 | [EIIIX](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md) | Akai S1000 and S1100 and Emax II files over SCSI, from software 2.03 | reported ([Sound On Sound](https://www.soundonsound.com/node/4926530)) |
| X9 | [ESI](https://wiki.jamtronix.com/esi/file-formats/index.md) | Emax II and Akai S1000/S1100 data over SCSI, EIII and EIIIX banks | documented (ESI-32 manual) |
| X10 | [E6400 family](https://wiki.jamtronix.com/e6400/file-formats/index.md) | EIII, ESi and EII banks, converted on load | code |
| X11 | [S-550](https://wiki.jamtronix.com/s-550/file-formats/index.md#s-50-disks) | S-50 disks, with Convert Load and Convert Disk | documented |
| X12 | [S-770, S-750, S-760](https://wiki.jamtronix.com/s-700/file-formats/index.md#other-makers-and-older-formats) | S-550 and S-330 libraries on floppy and CD-ROM; on the S-760, SP-700 and S-770/750 data and Akai S1000/S1100 SCSI media (not floppies, not S3000 sounds) | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)) |
| X13 | [SP-404MKII](https://wiki.jamtronix.com/sp-404/file-formats/index.md#mkii-folders) | SP-404SX and SP-404A projects, converted on import, from 4.04 | documented |
| X14 | [A3000, A4000, A5000](https://wiki.jamtronix.com/a5000/file-formats/index.md#imports) | Akai S1000/S3000, E-mu EIII and EIIIx, Roland S-700 series (A3000 Version 2 and later), TX16W waves (A3000), WAV and AIFF | reported ([Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a3000), [Sound On Sound](https://www.soundonsound.com/reviews/yamaha-a5000)) |
| X15 | [ASR-10](https://wiki.jamtronix.com/asr-10/file-formats/index.md) | Akai and Roland sample disks, from OS 3.00 | reported ([Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/026.html)) |
| X16 | [K2000, K2500, K2600](https://wiki.jamtronix.com/k2000/file-formats/index.md) | Akai, Roland, Ensoniq and other sampler formats; WAV, AIFF and MIDI files | documented ([Kurzweil](https://kurzweil.com/k2000/)) |
| X17 | [DSM-1](https://wiki.jamtronix.com/dsm-1/file-formats/index.md) | DSS-1 disks, up to four systems each; only oscillator 1's multisounds play | documented; reported ([Music Technology, Jan 1988](https://www.muzines.co.uk/articles/this-years-model/2225)) |
| X18 | [DPX-1](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#how-the-22-code-reads-each-format) | Emulator II performance disks, Prophet 2000-series, Ensoniq Mirage and (from 2.1) Akai S900 disks, converted to 12-bit; Optical Media CD-ROMs. In the 2.2 code, six format objects (those four, the sample dump standard and its own backup) each test the first sector or the SysEx buffer for a signature, the Mirage's being the fallback that always matches; all fill one internal recording form of start, end, two loops and direction | documented; reported ([Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)); code (the detectors); inferred (the S900, Prophet and Mirage labels) |

## Sources

The format rows rest on each folder's file-formats page and its sources. Most of the byte-level knowledge is other
people's: [akaiutil](https://sourceforge.net/projects/akaiutil/), [akaitools](https://lsnl.jp/~ohsaki/software/akaitools/),
[yuyoi/Akai-S2000-Rosetta-OS](https://github.com/yuyoi/Akai-S2000-Rosetta-OS), [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools),
[izzyreal/akaifat](https://github.com/izzyreal/akaifat), [dagargo/emu3fs](https://github.com/dagargo/emu3fs),
[FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc), [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu),
the [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/), and for the other makers
[giulioz/s550util](https://github.com/giulioz/s550util), [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc),
[TuscanPL/SparkyMK2](https://github.com/TuscanPL/SparkyMK2), [Enoksson and Lidström's TX16W notes](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec),
[tphzz/axklib](https://github.com/tphzz/axklib), [Young Monkey](https://www.youngmonkey.ca/nose/audio_tech/synth/Ensoniq-DiskFormats.html),
[jforsten/epslin](https://github.com/jforsten/epslin), [xrisw-aeae/wav2krz](https://github.com/xrisw-aeae/wav2krz),
[Rainer Buchty](http://buchty.net/casio/fz1-diskformat.html) and [p2000floppy](https://sourceforge.net/projects/p2000floppy/). The Akai and E-mu machines themselves are compared on
[Akai samplers side by side](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md) and [E-mu samplers side by side](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md).
