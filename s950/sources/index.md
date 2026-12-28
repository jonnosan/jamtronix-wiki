# Akai S950: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Akai S950 MIDI digital sampler, operator's manual | undated; with addenda for the S950 and for the S900 (last page missing) | [Internet Archive](https://archive.org/details/synthmanual-akai-S950ownersmanual) | functions and pages, options, specifications, MIDI chart, the shared sample dump |
| D2 | Akai, MIDI system exclusive data format for S900 | disk version 2.0, undated | [Internet Archive](https://archive.org/details/Akai_S900_SysEx_format) | the SysEx the S950 is said to share |
| D3 | IB-109 SCSI interface manual | undated | [polynominal.com](https://polynominal.com/akai-s950) | not read for this page |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

Owners' EPROM dumps, from a public archive; each chip's checksum matches [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)'s set. The two chips hold alternate
bytes (low chip even); the SHA-256 is of the joined image the CPU sees.

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | 1.0a, joined | 65,536 bytes | `068205e03a3e2a9919c62c3f61e2ba46ac0e52267a1ff052b3407ad57a51fbe1` | an owner's two chips, from a public archive, interleaved |
| R2 | 1.2a, joined | 65,536 bytes | `d6cf3cf69b4541d564ed12825022f9dfac5931a0354ecb6cf1843aa5c9d4b338` | as R1 |
| R3 | 1.2b, joined | 65,536 bytes | `2eaf5dd347abbbe5ba4d556ebfbf3723983e25a6132ca8f6130db7a2bf690b4e` | as R1 |

## Tools

radare2 (x86 16-bit) for listings; a byte search for each string's address.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's s900 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp) | by Devin Acker: an emulation of the S950, with and without SCSI (not yet working): chips, banked memory, I/O |
| A2 | [MAME's S900 floppy format](https://github.com/mamedev/mame/blob/master/src/lib/formats/s900_dsk.cpp) | DD and HD floppy layouts |
| A3 | [akaiutil](https://sourceforge.net/projects/akaiutil/) | by Klaus Michael Indlekofer: S900 and S950 floppies and hard disks, WAV conversion |
| A4 | [S950FX](https://s950fx.com) | Mike Feedback's free boot-disk OS that turns the unit into a real-time 12-bit processor |
| A5 | [Music Technology, January 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16) | Vic Lennard's review: options, prices, memory, timestretch, disk compatibility |
| A6 | [polynominal.com: Akai S950](https://polynominal.com/akai-s950) | owner's page: ROM versions, IB-109, EXM006, Marion MS9C, specifications |
| A7 | [MusicRadar: Akai S950 review](https://www.musicradar.com/news/akai-s950-review) | a reprinted review; the MU-TEC memory card |
| A8 | [R-Massive: Akai S900 archive](https://zine.r-massive.com/akai-s900-archive/) | S900 and S950 disk tools, the S950 library |
| A9 | [mpc-forums: S900 and S950 sample dump](https://www.mpc-forums.com/viewtopic.php?p=829132) | owners on the pre-standard dump |
| A10 | [matrixsynth: S900FX and S950FX](https://www.matrixsynth.com/2026/09/akai-s900-and-s950-with-custom.html) | announcement of the FX systems |
| A11 | [Awave Studio](https://www.fmjsoft.com/awavestudio.html) | commercial converter: S950 floppy images and CDs |
| A12 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads S900 and S950 disk images (read only) |
| A13 | [SuperOS303: SuperOS-900](https://superos303.com/doc/s900) | a replacement S900 OS whose manual documents the stock peek, poke and call SysEx commands — the same three our read finds in the S950 ROM |
| A14 | [nkrypth/madlabz-os-s900-s950](https://github.com/nkrypth/madlabz-os-s900-s950) | MADLABZ OS 5.0, a new OS for the S900 and S950 that boots from floppy or image, and for the S950 also from ROM and SCSI; its author reports the stock OS was reverse-engineered to make it |
| A15 | [SuperOS-950](https://superos303.com/doc/s950) | a replacement S950 OS and its manual, from the makers of [SuperOS-900](https://superos303.com/doc/s900) |
| A16 | [bjornlustic/s950-web-editor](https://github.com/bjornlustic/s950-web-editor) and [bjornlustic/s950-zuluscsi](https://github.com/bjornlustic/s950-zuluscsi) | loads audio into a running S950 on SuperOS-950 through a ZuluSCSI whose firmware reads and writes the disk image over Wi-Fi |
| A17 | [bjornlustic/s900-midi-api](https://github.com/bjornlustic/s900-midi-api) | the S900 on SuperOS-900 over MIDI: SysEx peek and poke, controllers, key codes, a memory map |
| A18 | [simozzer/Mz950](https://github.com/simozzer/Mz950) | plays S900 and S950 disk images through an emulation of the voice (filter, envelopes, vibrato) with constants measured on an S950, as reported; VST3, standalone and a disk editor |
| A19 | [dxzl/akai-s950](https://github.com/dxzl/akai-s950) | Windows program that sends WAV files to the S900 and S950 over RS-232 and saves samples and programs |
| A20 | [wertstahl/akais9con](https://github.com/wertstahl/akais9con) | a Windows librarian for the S900 and S950 |
| A21 | [chlorid/a_file_explorer](https://github.com/chlorid/a_file_explorer) | a web front end for [akaiutil](https://sourceforge.net/projects/akaiutil/), S900 and S950 images included |
| A22 | [martincurkovic/akaiutil-gui](https://github.com/martincurkovic/akaiutil-gui) | a Qt front end for [akaiutil](https://sourceforge.net/projects/akaiutil/) |
