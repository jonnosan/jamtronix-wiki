# Roland JV-880 and JV-1080: sources

## Documents

| ID | Title | Version, date | Where from | Used for |
|---|---|---|---|---|
| D1 | Roland JV-880 owner's manual | 1992; MIDI implementation 1.00 | [Roland](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf) | panel, modes, Utility, SysEx and address map |
| D2 | Roland JV-1080 owner's manual | MIDI implementation 1.00 | [Roland](https://static.roland.com/assets/media/pdf/JV-1080_OM.pdf) | panel, modes, Utility, SysEx and address map, bank select |
| D3 | Roland JV-880 service notes | September 1992 | [Internet Archive](https://archive.org/details/Roland_JV-880_Service_Notes_1992) | configuration, parts list, the test mode and version display |
| D4 | Roland JV-1080 service notes | October 1994 | [Internet Archive](https://archive.org/details/Roland_JV-1080_Service_Notes_1994) | parts list (CPU, program ROM fittings), block diagram, the test mode |

Facts are paraphrased from these documents, not quoted.

## Firmware builds read

| ID | Build | Part | Size | SHA-256 | Origin |
|---|---|---|---|---|---|
| W1 | JV-1080 1.02 (NU-10B, 1994/09/12) | program ROM | 1,048,576 bytes | `6101e1fd4c662419d0ee06dc160f72e60ced84d7294481a104be64c993254f56` | a dump shared by an owner |

The CPU's internal ROM and the wave ROMs were not read. The JV-880's 1.01 builds are listed in
[its own folder](https://wiki.jamtronix.com/jv-880/sources/index.md). [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)
lists the JV-880's internal ROM, program ROMs 1.00 and 1.01 and its wave ROMs with CRC and SHA-1;
[88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md) lists the JV-1080's by size and
MD5 in its device selector. Roland never published an image of either.

## Tools

Text extraction and OCR of the scanned documents; Ghidra with its built-in SuperH (`SuperH:BE:32:SH-1`) for the JV-1080's
program ROM ([J1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J1)–[J6](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J6)).

## Prior art

| ID | Project | What it covers |
|---|---|---|
| A1 | [MAME's roland_jv80 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) | by AJR: a skeleton JV-880 (and RD-500) driver, not working, no sound: memory map, gate array, ROM sets |
| A2 | [MAME's Roland XP device](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_xp.cpp) and [GP device](https://github.com/mamedev/mame/blob/master/src/devices/sound/roland_gp.cpp) | the JV-1080's and JV-880's sound chips, by superctr and giulioz (XP) |
| A3 | [nukeykt/Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) | a low-level emulator of Roland's H8/532 sound modules from datasheets and a decapped PCM chip; runs the JV-880's firmware (support by giulioz) |
| A4 | [giulioz/jv880_juce](https://github.com/giulioz/jv880_juce) | VirtualJV, a JV-880 plug-in on Nuked-SC55 with the original ROMs; notes the wave ROMs' descrambling |
| A5 | [giulioz/mini-jv880](https://github.com/giulioz/mini-jv880) | a bare-metal Raspberry Pi JV-880, on Nuked-SC55, MiniDexed and Circle; continued in [Sterr1/Mini-JV880pi](https://github.com/Sterr1/Mini-JV880pi) |
| A6 | [charlesvestal/schwung-jv880](https://github.com/charlesvestal/schwung-jv880), [sd88me/mpc-vst-jv880](https://github.com/sd88me/mpc-vst-jv880) and [photogeen/maschine-vst-mini-jv](https://github.com/photogeen/maschine-vst-mini-jv) ([altstrument](https://altstrument.org/devices/native-instruments-maschine-plus/)) | JV-880 emulation modules for other hosts, listed in the awesome firmware list under their hosts' makers, [Ableton](https://github.com/Lapin/awesome-music-gear-firmware#ableton) and [Akai](https://github.com/Lapin/awesome-music-gear-firmware#akai); also [sd88me/force-jv880](https://github.com/sd88me/force-jv880) |
| A7 | [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md) ([download page](https://theusualsuspects.io/downloads/88emuplayer)) | The Usual Suspects' emulator of Roland's PCM modules, in [dsp56300/gearmulator](https://github.com/dsp56300/gearmulator): runs the JV-1080's, JV-2080's and XV-3080's firmware (GM mode only, no panel) on its own SH-1 core and XP chip model |
| A8 | [Jade](https://theusualsuspects.io/downloads/jade) | The Usual Suspects' JD-990 emulator, which loads SR-JV80 board images |
| A9 | [PythonBlue/SRJV](https://github.com/PythonBlue/SRJV) | scripts that build custom SR-JV80 board images and extract their waves; the board's layout and limits |
| A10 | [tadas-s/roland-expansion-clone](https://github.com/tadas-s/roland-expansion-clone) | a DIY SR-JV80 board in flash, with its schematic and the bus it uses |
| A11 | [eclab/edisyn](https://github.com/eclab/edisyn) | Sean Luke's editor: JV-880 patch, multi and drum editors |
| A12 | [KnobKraft Orm: Roland_JV1080](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Roland_JV1080.py) and [Roland_JV80](https://github.com/christofmuc/KnobKraft-orm/blob/master/adaptations/Roland_JV80.py) | librarian adaptations for the JV-1080 and the JV-80 family |
| A13 | [RoberNoTson/JV1080lib](https://github.com/RoberNoTson/JV1080lib) | a JV-1080 librarian |
| A14 | [tgoelles/jv2080-max-for-live](https://github.com/tgoelles/jv2080-max-for-live) | a Max for Live SysEx editor for the JV-2080 and JV-1080 |
| A15 | [emm-ess/jv1080](https://github.com/emm-ess/jv1080) | a web page that configures a JV-1080 |
| A16 | [glitch191/JV1080-SysEx-to-BIN](https://github.com/glitch191/JV1080-SysEx-to-BIN) | converts JV-1080 patch dumps into banks for Roland Cloud's JV-1080 plug-in |
| A17 | [charlesvestal/jv880-multisample](https://github.com/charlesvestal/jv880-multisample) | builds DecentSampler instruments from JV-880 ROMs |
| A18 | [mitxela/jv1080-encoder](https://github.com/mitxela/jv1080-encoder) | an ATtiny13A replacement for the JV-1080's worn rotary encoder ([write-up](https://mitxela.com/projects/jv1080_encoder_repair)) |
| A19 | [yonie/jv-1010-mods](https://github.com/yonie/jv-1010-mods) | firmware mods for the later JV-1010 that patch Roland's 1.02 MIDI-file update ([patcher](https://yonie.github.io/jv-1010-mods/)); not for the JV-880 or JV-1080 |
| A20 | [altstrument: JV-1010](https://altstrument.org/devices/roland-jv-1010/) | the directory's JV-1010 page, with the mods above and [Ahlzen/jv1010tool](https://github.com/Ahlzen/jv1010tool); it has no page for the JV-880 or JV-1080, as of 28 Dec 2026 |
| A21 | [Roland Cloud JV-1080](https://www.roland.com/global/products/rc_jv-1080/) | Roland's own software JV-1080 |
| A22 | [polynominal.com: Roland JV-1080](https://www.polynominal.com/roland-jv1080/) | an owner's page: specifications, the reset and test entry |
| A23 | [Wikipedia: Roland JV-1080](https://en.wikipedia.org/wiki/Roland_JV-1080) | history, expansion boards, the XP-50 and JV-2080 |
| A24 | [gmcnaught/JV-880-MiSTer](https://github.com/gmcnaught/JV-880-MiSTer) | JV-880 FPGA core running the original firmware on an H8/532 with the PCM chip and LCD, lock-step checked against Nuked-SC55 (jv880-v1.0.0 and v1.0.1 romsets); HDL source is in gmcnaught/synthcores (cores/jv880) |
| A25 | [Internet Archive: 88emu-roms](https://archive.org/details/88emu-roms) | a third-party set described as complete JV-1080 ROMs, internal ROM included; not read here |
| A26 | [dtech.lv, Roland wave cards](https://www.dtech.lv/techarticles_roland_exp.html) | every SR-JV80, SO-PCM1 and SRX board: internal name, date, waves and patches; Roland's DPCM compression |
