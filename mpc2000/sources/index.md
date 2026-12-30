# Akai MPC2000 and MPC2000XL: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MPC2000XL Operator's Manual | MIDI charts dated May 1999, version 1.0 | [Internet Archive](https://archive.org/details/manual_MPC2000XL_OM_AKAI_EN) | MIDI charts, modes, OS update, flash board |
| D2 | MPC2000 Service Manual | undated | [Internet Archive](https://archive.org/details/lost_manuals_Akai--MPC2000--service--ID9621) | specifications, options, parts list, **test mode** |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Size | SHA-256 | Where from |
|---|---|---|---|---|
| R1 | MPC2000XL OS 1.20, the flash image, one flat file | 524,288 | `100e3375b45072c209ffa2b1dbaecbf740c8c4ea29162827ac11cc6bf9cc7bab` (identical to MAME's `mpc2000xl_120.bin`, CRC32 `c082f188`, SHA-1 `382be688972fe3d85caeca99abff4b6c391347fb`) | the MAME `mpc2000xl` set |

The set's other XL builds (1.07 to 1.14) and its panel ROM matched MAME's hashes and were not read. The Classic's boot ROM (MAME set
`mpc2000`) was not obtained. Other versions, sizes and dates on these pages are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) and the emulator projects give.

## Tools

| ID | Tool | Used for |
|---|---|---|
| T1 | [Ghidra](https://github.com/NationalSecurityAgency/ghidra), built-in `x86:LE:16:Real Mode` | the 1.20 read: functions, strings, the reset path and the MIDI routines |

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's mpc2000 driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) | by R. Belmont: both models' chips, memory and I/O maps, the XL's OS versions with dates; marked not working |
| A2 | [dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator) | a MAME-based MPC2000 emulator that runs OS 1.72 from its EXE and boot disk; its firmware notes describe the OS files |
| A3 | [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator) | a MAME-based XL emulator that boots stock OS 1.20 to the main screen; its notes give the flash image's checksum, boot area and reset vector |
| A4 | [dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack) | assembly source of third-party firmware modifications for both models; no images |
| A5 | [izzyreal/vmpc-juce](https://github.com/izzyreal/vmpc-juce) | VMPC2000XL, a reimplementation of the XL as a standalone app and plugin, with [izzyreal/mpc](https://github.com/izzyreal/mpc) as its core |
| A6 | [izzyreal/akaifat](https://github.com/izzyreal/akaifat) | reads and writes Akai's FAT12/FAT16 volumes with 16.3 names (MPC60, MPC2000, MPC2000XL) |
| A7 | [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) | Kaitai Struct descriptions of the XL's `.SND`, `.PGM`, `.APS`, `.ALL` and `.MID` files |
| A8 | [obi199/MPC2000-File-Converter](https://github.com/obi199/MPC2000-File-Converter) | converts between WAV and `.SND` |
| A9 | [Alesclandre/mpc2000xlapp](https://github.com/Alesclandre/mpc2000xlapp) | a tool for loading sounds into the XL |
| A10 | [Sound On Sound: Akai MPC2000](https://www.soundonsound.com/reviews/akai-mpc2000) | by Paul Wiffen, April 1997: price, options, file loading, differences from the MPC3000 |
| A11 | [Sound On Sound: Akai MPC2000XL](https://www.soundonsound.com/reviews/akai-mpc2000xl) | by Paul Wiffen, December 1999: memory, OS in flash, new features |
| A12 | [Vintage Synth Explorer: Akai MPC2000](https://www.vintagesynth.com/akai/mpc2000) | years and options for both models |
| A13 | [MAME's L7A1045 emulation](https://github.com/mamedev/mame/blob/master/src/devices/sound/l7a1045_l6028_dsp_a.cpp) | the sound DSP shared with the MPC3000 and the S2000 and S3000 family |
| A14 | [mpc-forums.com: MPC2000XL test mode](https://www.mpc-forums.com/viewtopic.php?p=1023040) | owners reaching the test mode on the XL |
| A15 | [git-moss/ConvertWithMoss](https://github.com/git-moss/ConvertWithMoss) | reads `.PGM` programs and disk images (read only) |
| A16 | [MAME's V53 core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/nec/v5x.cpp) | the main CPU (V53A in the mpc2000 driver) |
| A17 | [MAME's µPD7810 family core](https://github.com/mamedev/mame/blob/master/src/devices/cpu/upd7810/upd7810.cpp) | the µPD78C10 panel CPU |
| A18 | [vubeatz, MPC2000 MODS](https://vubeatz.com/mpc-mods.html) | an installer that builds a modified OS from the owner's own Classic or XL OS file; the source of its first eight mods is [dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack) |
| A19 | [2KXL PLUS (altstrument.org)](https://altstrument.org/firmware/akai-mpc2000/2kxl-plus/) | a paid third-party OS for the XL, built on OS 1.20: lazy chop, mute groups, re-sampling modes; no source |
| A20 | [maseology/pyMPC2000xl](https://github.com/maseology/pyMPC2000xl) | Python reader and writer for `.PGM` and `.SND` files |
| A21 | [p3r7/mpc-2000-floppy-extractor](https://github.com/p3r7/mpc-2000-floppy-extractor) | extracts files with their long names from floppies, images and Gotek drives |
| A22 | [Killavic, MPC Extractor Classic](https://killaviccheatcodes.app/classic) | a closed-source app that opens and plays MPC2000 and XL beats from disks and images, and converts newer MPC projects back |
| A23 | [altstrument: MPC2000 / 2000XL](https://altstrument.org/devices/akai-mpc2000/) | the custom-firmware directory's page: the mods, 2KXL PLUS, emulators and disk tools |
| A24 | [awesome-music-gear-firmware: MPC2000 and MPC2000XL](https://github.com/Lapin/awesome-music-gear-firmware#mpc2000-and-mpc2000xl) | the list's heading for both models: the mod pack, emulators and disk tools |
| A25 | [egasimus/mpcemu](https://github.com/egasimus/mpcemu) | Same repo as P1: its repo description names the MPC2000XL; V53 emulator/disassembler with an `mpc2kxl` run target (user-supplied `mpc2000xl.bin`). Half of the V53/V53A instruction set implemented (per README) |
