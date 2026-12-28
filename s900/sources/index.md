# Akai S900: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S900 MIDI digital sampler, operator's manual | undated; chart version 1 | [Internet Archive](https://archive.org/details/synthmanual-akai-S900ownersmanual) | functions and pages, sockets, specifications, MIDI chart |
| D2 | Akai, MIDI system exclusive data format for S900 (EX 92001–92011) | disk version 2.0, undated | [Internet Archive](https://archive.org/details/Akai_S900_SysEx_format) | every SysEx and sample-dump table; RS-232 |
| D3 | Akai, addendum to the S900 owner's manual: initiating a sample dump from the front panel | undated; printed at the back of the S950 manual, last page missing there | [Internet Archive](https://archive.org/details/synthmanual-akai-S950ownersmanual) | the panel key chord, compatibility with S700, X7000, S950 |
| D4 | Akai S900 service notes; service manual with CPU addendum | undated | [Internet Archive](https://archive.org/details/Akai_S900_service_notes); [R-Massive](https://zine.r-massive.com/akai-s900-archive/) | not read for this page |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

Owners' EPROM dumps, from a public archive; their checksums match [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)'s set. The two chips hold alternate bytes
(low chip even); the joined image is what the CPU sees.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.2a, low chip (IC12) | 16,384 bytes | `c140cac742c885b4ef3c31536caefa4edfa9127c9319bc4ece16012ebe60c92e` | an owner's dump, from a public archive |
| R2 | 1.2a, high chip (IC11) | 16,384 bytes | `19f15e7a41374167629826bd59f6c6a0a4367f8ee3ff35c4054ed1e03f83f0a0` | as R1 |
| R3 | 1.2a, joined | 32,768 bytes | `78a0619a46a67bef41b49b95de1e52100d67b88554dd24e4b413238a2b09bec2` | R1 and R2 interleaved |

1.2c was not found in a public archive.

## Tools

radare2 (x86 16-bit) for listings; Ghidra 12.2's real-mode x86 for a first pass; a byte search for each string's address.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's s900 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) | by Devin Acker: an emulation of the S900 and S950 (not yet working), with the chips, I/O map, voice DMA and crossfade hardware |
| A2 | [MAME's S900 floppy format](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp) | the low-level floppy layout |
| A3 | [akaiutil](https://sourceforge.net/projects/akaiutil/) (also [kmi9000/akaiutil](https://github.com/kmi9000/akaiutil)) | by Klaus Michael Indlekofer: reads, writes and formats S900 and S950 floppies and hard disks; converts samples, compressed ones too, to and from WAV. The source of our file formats |
| A4 | [SuperOS-900 manual](https://superos303.com/doc/s900) | SuperOS303's replacement OS on a boot disk; reports the stock OS's peek, poke and call messages and its service monitor |
| A5 | [S900FX](https://s900fx.com) | Mike Feedback's free boot-disk OS that turns the unit into a real-time 12-bit processor |
| A6 | [R-Massive: Akai S900 archive](https://zine.r-massive.com/akai-s900-archive/) | ROM and disk OS versions and what each adds, disk tools, manuals |
| A7 | [Wikipedia: Akai S900](https://en.wikipedia.org/wiki/Akai_S900) | history, memory, OS 4.0, users |
| A8 | [Electronics & Music Maker, July 1986](https://www.muzines.co.uk/articles/akai-s900-sampler/1931) | a review when it was new |
| A9 | [mpc-forums: S900 boot disks](https://www.mpc-forums.com/viewtopic.php?p=358772) | owners on ROM 1.2 and booting OS 4.0 |
| A10 | [mpc-forums: S900 sample dump](https://www.mpc-forums.com/viewtopic.php?p=829132) | the addendum quoted, the pre-standard dump |
| A11 | [Espen Kraft: S700 and S900 sample dumps, via matrixsynth](https://www.matrixsynth.com/2022/05/akai-s700-s900-midi-sample-dumps.html) | a video tutorial on dumps between Akai samplers |
| A12 | [matrixsynth: SuperOS v4.0](https://www.matrixsynth.com/2026/08/akai-s900-superos-v40-firmware-update.html) | announcement of SuperOS for the S900 |
| A13 | [matrixsynth: S900FX and S950FX](https://www.matrixsynth.com/2026/09/akai-s900-and-s950-with-custom.html) | announcement of the FX systems |
| A14 | [polynominal.com: Akai S900](https://www.polynominal.com/site/studio/gear/sampler/akai_s900) | owner's page; the 1.0 ROM can't boot newer OS disks |
| A15 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | commercial converter that reads S900 and S950 floppy images |
| A16 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads S900 and S950 disk images (read only) |
| A17 | [nkrypth/madlabz-os-s900-s950](https://github.com/nkrypth/madlabz-os-s900-s950) | MADLABZ OS 5.0, a replacement OS on a boot floppy for the S900 and S950, written by reverse-engineering the stock OS; reports the stock S900's directory limits (66 objects, 32 samples, 65 keygroups a program) |
| A18 | [simozzer/Mz950](https://github.com/simozzer/Mz950) | an independent player for S900 and S950 disk images whose voice (filter, envelopes, vibrato) is modelled from measurements of a real S950; VST3, standalone and a disk editor (AGPL-3.0) |
| A19 | [martincurkovic/akaiutil-gui](https://github.com/martincurkovic/akaiutil-gui) | a cross-platform Qt front end for [akaiutil](https://sourceforge.net/projects/akaiutil/) |
| A20 | [dialtr/akai-fs](https://github.com/dialtr/akai-fs) | access to S900, S1000 and S3000 filesystems (GPL-2.0) |
| A21 | [chlorid/a_file_explorer](https://github.com/chlorid/a_file_explorer) | a web front end for S900, S950, S1000, S1100 and S3000 disk images and hard disks |
| A22 | [benjineering/rakai](https://github.com/benjineering/rakai) | a Ruby gem that reads and writes Akai S900 to S6000 formats |
| A23 | [dxzl/akai-s950](https://github.com/dxzl/akai-s950) | S900rs, a Windows program that sends WAV files to an S900 or S950 over RS-232 and saves samples and programs back |
| A24 | [wertstahl/akais9con](https://github.com/wertstahl/akais9con) | AkaiS9con, a Windows librarian for the S900 and S950 (binary releases only) |
| A25 | [HxC Floppy Emulator](https://hxc2001.com/floppy_drive_emulator/) | S900 and S950 floppies as raw sector images on HxC and Gotek drives |
