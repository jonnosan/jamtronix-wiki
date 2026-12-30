# Roland MC-50 and MC-50mkII: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland, MC-50 owner's manual II (Reference), Super-MRC and Super-MRP | MIDI implementation version 1.00; 208 pages | [Roland](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_OM.pdf) ([support page](https://www.roland.com/global/support/by_product/mc-50mkii/owners_manuals/91dd85e6-04a0-41d9-afb4-27a704dc2b3b/)); also [ManualsLib](https://www.manualslib.com/manual/695303/Roland-Mc-50.html) | modes and functions, start-up and system disks, error messages, MIDI implementation, charts, specifications |
| D2 | Roland, MC-50mkII addendum | 1992 | [Roland](https://static.roland.com/assets/media/pdf/MC-50MKII_AD.pdf) | REMOTE sync, Standard MIDI Files |
| D3 | Roland, MC-50mkII TurboStart | 1999 | [Roland](https://static.roland.com/assets/media/pdf/MC50mkIIts.pdf) | key sequences for format, load and save |
| D4 | Roland, MC-50 owner's manual I (User's Guide) and Quick Start | undated | [Roland, User's Guide](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_UG.pdf); [Roland, Quick Start](https://static.roland.com/assets/media/pdf/MC-50_MC-50MKII_QS.pdf) | not read for this page |
| D5 | Roland, MC-50 service notes | June 1990; 11 pages | [ManualsLib](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html) | parts list, IC data, test program, ROM change, version keys |
| D6 | Roland, MC-50mkII service notes | November 1992; 9 pages | [ManualsLib](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html) | built-in test program, HD63266 floppy controller |
| D7 | Roland, general apps and tools downloads | current page | [Roland's support downloads](https://www.roland.com/us/support/general_apps_tools/) | MRM-500 and MRC-300/500 system disks issued as SDISK images, and the SDISK program; not downloaded or read |

Facts are paraphrased from these documents, not quoted. The ManualsLib pages were read as their OCR text; where a key
name or IC number was garbled the row says so. ManualsLib refuses scripted downloads; the pages open in a browser.

## Firmware builds read

Both are third-party dumps of the system ROM, shared publicly by owners; not linked here. Their CRC-32 and SHA-1 match
the ROM set in the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) (`mc50_mk1.ic9` and
`mc50_mkii-firmware-v.0060.ic7`).

| ID | Build | Size | SHA-256 |
|---|---|---|---|
| R1 | MC-50, ROM version 0017 (27 May 1990), BIOS TYPE-C | 524,288 bytes | `dfa17db713a90188170d0cc84c1522980f244d70d2bfe992a32f5f8e33ba9498` |
| R2 | MC-50mkII, ROM version 0060 (10 Jun 1993), BIOS TYPE-C and TYPE-D | 524,288 bytes | `ac2561080009b00737ce1d2e778f558fc32142066cfc41cf573df040d7d701f5` |

An owner's write-up on the MC-50 and mkII (2020, shared with the mkII dump) reports the standard MC-50's version as
0016 (dated 19 Mar 1990), the mkII's and the service-upgraded MC-50's as 0060, and the ROM as soldered; it is cited as
reported.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), `z180:LE:16:default` | disassembly of the start-up, BIOS and test code |
| T2 | [radare2](https://github.com/radareorg/radare2) and short byte-search scripts | port and opcode census, string and SysEx-header searches; the HD64180-only opcodes decoded by hand |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME roland_mc50.cpp](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp) | skeleton driver for the MC-300, MC-50 and MC-50mkII (not working, no sound): CPU, ROM and RAM map, floppy controller, ROM labels and hashes, which match the two images read here |
| A2 | [MaximilianWenzel/roland-super-mrc-tools](https://github.com/MaximilianWenzel/roland-super-mrc-tools) | converts Super-MRC song files (MC-50, MC-50mkII, MC-500) to Standard MIDI Files; [format notes](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/format-specification.md) on the catalogue and song file and [internals notes](https://github.com/MaximilianWenzel/roland-super-mrc-tools/blob/main/docs/internals.md) on the disk (MIT; written with an AI coding tool, its README says) |
| A3 | [Music Technology, Jan 1991: Roland MC50 Micro Composer](https://www.muzines.co.uk/articles/roland-mc50-micro-composer/761) | review: system in ROM, compatibility with the older MCs, SysEx recording limits |
| A4 | [Music Technology, Mar 1991: Roland MRM500](https://www.muzines.co.uk/articles/roland-mrm-500/788) | the MIDI file converter system disk for the MC-300, MC-500 and MC-50 |
| A5 | [Music Technology, Feb 1987: Roland MC500 Microcomposer](https://www.muzines.co.uk/articles/roland-mc500-microcomposer/246) | the MC-500, which boots its system from disk |
| A6 | [altstrument](https://altstrument.org) and [Lapin/awesome-music-gear-firmware, Roland](https://github.com/Lapin/awesome-music-gear-firmware#roland) | neither lists the MC-50 or any custom firmware for it (checked 28 Dec 2026) |
| A7 | [ksmith211/Roland-MC500-AKAIXR10](https://github.com/ksmith211/Roland-MC500-AKAIXR10) | Python tools for MC-50 and MC-500 disk images and song files: extracts files from 720 KB images (reporting a FAT12 BIOS parameter block), converts SNG to and from MIDI files |
| A8 | [bretikov/QUALEA-500](https://github.com/bretikov/QUALEA-500) ([manual](https://bretikov.github.io/QUALEA-500/)) | a third-party system disk that turns the MC-500 and MC-50 into a four-track generative loop sequencer (Euclidean, Turing-machine, chord and infinity-series tracks, a drum generator), on one 720 KB disk; tested by its author on the MC-500 mkI and mkII, the MC-500B and the MC-50 mkI and mkII; download announced, not yet published (29 Dec 2026) |
| A9 | [markldn/mc500-emulator](https://github.com/markldn/mc500-emulator) (MIT) | a web emulator of the MC-500 and MC-500mkII: an emulated HD64180 boots the original boot ROM and the MRC-500 system disk unpatched, with the panel's key matrix checked against the firmware, Web MIDI and disk save; the MC-50's nearest working emulation |
