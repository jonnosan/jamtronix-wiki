# Emulator III: sources

## Documents

| ID | Title | Version and date | Where from | Used for |
|---|---|---|---|---|
| D1 | Emulator Three Reference Manual: Diagnostics and Trims | E-mu, 1988 | [Internet Archive](https://archive.org/details/e-mu_Emulator_III_Diagnostics); also [synthmania.com](https://synthmania.com/wp-content/uploads/2020/06/EmulatorIII_Diagnostics.pdf) | the hidden diagnostics, trims, serial ports, floppy geometry, analogue parts |
| D2 | Emulator Three Technical Manual (the service manual), by Riley B. Smith; with the 1.13 and 1.21 software notes and the 8 MB upgrade | E-mu, 1988, MAG 200 rev A; a 2003 distributor's scan with no text layer, OCR'd locally to read it | [Internet Archive](https://archive.org/details/e-mu_Emulator_III_Service_Manual) | MIDI chart, Supermode, theory of operation, memory locations, debug board and dbmon, troubleshooting, change orders, software versions and upgrade steps, Master module numbers |
| D3 | Emulator IIIX Reference Manual (E3XP/S operation manual) | E-mu, 1992, MFI401 rev D | [Internet Archive](https://archive.org/details/eiiix-operations-manual) | EIIIX MIDI chart, specifications, Master/Globals menus, MIDI functions, Sample Dump, imports, error codes, troubleshooting, the 2.4 note |
| D4 | Emulator III 8 megabyte memory upgrade (service centre procedure) | E-mu, BS631 rev B | [Internet Archive](https://archive.org/details/eiii-memory-upgrade) | upgrade kits, SIMMs, PALs and their sockets, the diagnostics entry rule |
| D5 | "E-mu Systems Emulator III Version 1.21", review by Chris Meyer | Music Technology, August 1988 | [muzines.co.uk](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | specifications, I/O, voices, sequencer, prices |
| D6 | "Emu EIIIX Roundup", by Mike Barnes | Sound On Sound, October 1994 | [soundonsound.com](https://www.soundonsound.com/node/4926530) | EIIIX 2.03 and 2.1, remote librarian, memory |
| D7 | "30 Years Of Emu", by Rob Keeble | Sound On Sound, September 2002 | [soundonsound.com](https://www.soundonsound.com/music-business/30-years-emu) | dates, sales, recall, EIIIX |

Facts are paraphrased, not quoted.

## Firmware builds read

Owners' EPROM dumps of boot v2.0, from a public archive; both match the SHA-1 in [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp).

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | boot 2.0, low chip (IP381A) | 16,384 bytes | `48136b4bfa9b5f270a8ba3e774e1d9d09755b5a9ec3ad59340af1e5dc5f4d810` | an owner's dump, from a public archive |
| R2 | boot 2.0, high chip (IP380A) | 16,384 bytes | `c17765bc643269b0607c2f1b855852795f1b6e18785de489ad284c1d027aecd1` | as R1 |
| R3 | boot 2.0, joined | 32,768 bytes | `84e6c9be1126db311986eb93d01df2dfcf1767bd651848ca6d9ea0761b616696` | R1 even bytes, R2 odd |

## Tools

[MAME's NS32000 disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/ns32000/ns32000d.cpp), built on its own, for the reset path; `strings` with offsets.

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME emu3 driver](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu3.cpp) | skeleton driver by AJR: CPU, peripherals, memory map, interrupts, a debug board; SCSI not yet working, no sound |
| A2 | [dagargo/emu3fs](https://github.com/dagargo/emu3fs) | Linux kernel module that mounts EIII, ESi and EIV disks |
| A3 | [dagargo/emu3bm](https://github.com/dagargo/emu3bm) | command-line EIII bank manager: create banks, add and extract samples, edit presets, import SFZ |
| A4 | [FireNX70/sampler_doc](https://github.com/FireNX70/sampler_doc/tree/master/E-MU) | written notes on the E-mu filesystem and the EIII, EIIIX and ESi bank formats |
| A5 | [Phil Tipping: decode-emu](http://www.philizound.co.uk/freebies/software/decode-emu/decode-emu.html) | earlier annotations of E-mu bank data |
| A6 | [Awave Studio 12.9 (KVR news)](https://www.kvraudio.com/news/fmj-software-updates-awave-studio-to-v12-9-63471) | reads `.EB3`, `.E3B` and `.E3X` banks |
| A7 | [polynominal.com: Emulator III](https://www.polynominal.com/emu-emulator-iii/) | CPU, converters, filters, memory, panel |
| A8 | [soundprogramming.net: Emulator IIIX](https://soundprogramming.net/samplers/e-mu/e-mu-emulator-iiix) | EIIIX voices and date |
| A9 | [synth-diy.org: Emax list, EIIIX thread](https://synth-diy.org/yg-archives2/group/emax/thread/4749/) | owners on how the EIIIX relates to the Emax II |
| A10 | [Wikipedia: E-mu Emulator](https://en.wikipedia.org/wiki/E-mu_Emulator) | dates and prices |
| A11 | [Vintage Synth Explorer: Emulator III](https://www.vintagesynth.com/e-mu/emulator-iii) | specifications |
| A12 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads and writes EIII-family banks and EMU3 images; [EIII bank notes](https://github.com/git-moss/ConvertWithMoss/blob/main/documentation/design/EIII_FORMAT.md) |
| A13 | [parguinsys/Emulated-3](https://github.com/parguinsys/Emulated-3) | an emulator (CLAP plugin, Linux standalone) that runs the boot ROM and OS 2.42 unmodified from the owner's disk images, with the rack panel, SCSI drives and CD-ROMs, sampling, and a model of the F-chips and CEM3387s; CPU, SCSI, MIDI and panel checked against MAME's behaviour (reported) |
| A14 | [challanger2000/125A-Emulator-III-Windows-VST3](https://github.com/challanger2000/125A-Emulator-III-Windows-VST3) | a Windows VST3 port of [Emulated-3](https://github.com/parguinsys/Emulated-3); names the boot ROMs IC3 and IC4 and an OS 2.42 hard-disk image as the files it needs |
