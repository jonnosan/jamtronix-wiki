# E-mu Emulator IV and e64: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | E-mu, *Emulator IV Operation Manual* | FI460 Rev. D, 1994 | [audiofanzine](https://medias.audiofanzine.com/files/eiv-operation-manual-480432.pdf) | MIDI functions, specifications, menu maps, OS update and CopySys, diagnostics access |
| D2 | E-mu, *EOS Technical Documents* | FI11039 Rev. A, 1999 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_technical_documents.pdf) | parts lists, schematics (SK500 and others), memory charts, boot diagnostics, the diagnostics and their password, the EOS software history 1.4–4.10, the update checklist |
| D3 | E-mu, *Remote Preset Editing via MIDI SysEx* | Draft #30, EOS 4.00, 17 Feb 1999 | [deepsonic.ch](https://www.deepsonic.ch/deep/docs_manuals/e-mu_eos_remote_sysex.pdf) | Identity Reply member codes |
| D4 | E-mu, *EOS 4.0 operation manual* | 422 pp. | [audiofanzine](https://medias.audiofanzine.com/files/e-mu-eos-4-manual-476441.pdf) | that EOS 4 runs on the EIV and e64; CPU RAM sizes |
| D5 | E-mu's download server, file `EOS28CL.EXE` | captured 29 Aug 2000 | [Wayback Machine](http://web.archive.org/web/20000829141745/http://www.emu.com:80/download/EOS28CL.EXE) | the name of a 2.8 Classic release; the file was not downloaded |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | What | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| R1 | EOS 3.00b (© 1997) | the OS payload: the first (N + 2) × 512 bytes of the 1.44 MB update floppy, N = 1912 | 979,968 bytes | `7516429c7918d8bf1abdce2ce33cbf3fc32cf5fd7e236a0874498592744a4bca` | cut from the floppy image in [R3](#R3) |
| R2 | EOS 4.62 (Classic) | the baseline for the comparison: its OS payload, cut from the floppy in [e6400 R2](https://wiki.jamtronix.com/e6400/sources/index.md#R2) | 1,245,184 bytes (payload) | the floppy's, in [e6400 R2](https://wiki.jamtronix.com/e6400/sources/index.md#R2) (that row's size and hash are of the whole 1,474,560-byte floppy) | the OS floppy of E-mu's 4.62 release ([e6400](https://wiki.jamtronix.com/e6400/sources/index.md#R2)) |
| R3 | EOS 3.00b (© 1997), the whole update floppy | the 1.44 MB OS-update floppy image, read with OmniFlop, from which R1 is cut | 1,474,560 bytes | `19f50584a434d7a643cdf9a5cf69c44907571e68775f471b6669eace69c08eef` | a preservation image of the OS-update floppy, shared in a synth-preservation community; its fill bytes suggest a disk written by an EOS unit ([M7](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md#M7)) |

The images are not published or linked here. Addresses in this folder are CPU addresses (3.00b floppy offset + 0x10000).

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | Ghidra 12.2, its built-in `68000:BE:32:MC68020` language (no extension) | disassembly and decompiling of the 3.00b OS: auto-analysis found 7,495 functions |
| T2 | a short script of our own | cutting the payload from the floppy image and checking its 32-bit sum |

## Prior art

EOS 4.62, read and tried on a unit, is in this repo's [E6400 folder](https://wiki.jamtronix.com/e6400/index.md).

| ID | Project | What it covers |
|---|---|---|
| A1 | [Sound On Sound, April 1995: Emu Systems Emulator IV](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html) | review: the flash OS, ASCII keyboard, SCSI, price |
| A2 | [Sound On Sound, July 1995: Emu Systems E64](https://www.soundonsound.com/reviews/emu-systems-e64) | review: what the e64 lacks against the EIV; version 1.10f |
| A3 | [Sound On Sound, April 1996: Emu E4K](https://www.soundonsound.com/reviews/emu-e4k) | the keyboard model derived from the EIV |
| A4 | [Sound On Sound, May 1997: Emu E4X](https://www.soundonsound.com/reviews/emu-e4x) | EOS 2.50F and the EOS 3.0 upgrade for EIV and e64 owners |
| A5 | [Wikipedia: E-mu Emulator](https://en.wikipedia.org/wiki/E-mu_Emulator) | model years |
| A6 | [Vintage Synth Explorer: E-mu Emulator IV](https://www.vintagesynth.com/emu/emulator4) | the model series and years |
| A7 | [lentferj/eosed](https://github.com/lentferj/eosed) | a terminal editor for EOS samplers; reports E-mu's 1996 remote-panel document |
| A8 | [midimachines, "Talking SysEx with E-MU Ultra" (2016)](https://midimachines.wordpress.com/2016/04/30/arduino-midi-and-sampler-ultra-series/) | the first public capture of the remote panel's messages |
| A9 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | a Linux module that mounts EIII and EIV disks |
| A10 | [lentferj/mpc2emu](https://github.com/lentferj/mpc2emu) | `.E4B` banks and EMU3 disk images |
| A11 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | `.E4B` read and write |
| A12 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc) | `.E4B` and EMU3 field notes |
| A13 | [emu.tools](https://www.emu.tools/) (Ray Bellis) | web tools for EOS samplers: a bank viewer and a remote front panel |
| A14 | [HxC floppy emulator](https://hxc2001.com/) | a Gotek interface mode for E-mu ESI/EOS floppies |
| A15 | [R-Massive: E-mu Emulator IV EOS CD-ROM Creation](https://zine.r-massive.com/e-mu-emulator-iv-eos-cd-rom-creation/) | making EOS CD-ROM images on a computer from `.E4B` banks; the classic (non-FAT) EOS disk format that computers cannot read |
| A16 | [MAME's Emulator Three driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) | a skeleton of the EIII, the EIV's predecessor, by AJR; no EIV or e64 driver exists as of 28 Dec 2026 |
| A17 | [awesome-music-gear-firmware: E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) | the custom-firmware list's E-mu heading: our [EOS 4.63](https://wiki.jamtronix.com/e6400/eos-4.63/index.md) patch for classic EOS samplers, tried on the E6400 only |
