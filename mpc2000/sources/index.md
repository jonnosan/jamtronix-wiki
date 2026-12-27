# Akai MPC2000 and MPC2000XL: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | MPC2000XL Operator's Manual | MIDI charts dated May 1999, version 1.0 | [Internet Archive](https://archive.org/details/manual_MPC2000XL_OM_AKAI_EN) | MIDI charts, modes, OS update, flash board |
| D2 | MPC2000 Service Manual | undated | [Internet Archive](https://archive.org/details/lost_manuals_Akai--MPC2000--service--ID9621) | specifications, options, parts list, **test mode** |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

None. No image was downloaded or read; versions, sizes and dates on these pages are those [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)
and the emulator projects give, with their hashes.

## Tools

None: no tool was run for this page.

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
