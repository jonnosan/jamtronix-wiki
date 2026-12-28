# E-mu Procussion: boot and firmware

## Firmware images

| ID | Version | Where it lives | Tag |
|---|---|---|---|
| V1 | 1.01 | two 64 KB EPROMs (MAME's labels ip516a and ip517a, both carrying 9115, read here as a date code, inferred), even and odd bytes | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); code (read, [R1](https://wiki.jamtronix.com/procussion/sources/index.md#R1)) |

E-mu published no image. As on the [Proteus](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md), the program EPROMs also hold the
instrument data of the sound set, so they must match the sound ROMs (documented: a sound set is samples plus
instrument data in the program ROMs).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | the internal supply comes up on 110 or 220 V by itself; the display lights | documented |
| B2 | the unit starts on the MIDI channel/kit screen | documented |
| B3 | the reset code reads the panel through the I/O chip at `0x900001` and, when the low four bits read `C`, jumps to the diagnostics at `0x02A6` instead of booting, as the Proteus/1 XR is reported to do ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) | code |
| B4 | a checksum block as on the Orbit: a word at `0x140` and the ROM's length at `0x144` (`0x20000`, 128 KB), for the diagnostics' program-ROM test | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | MASTER + EDIT held at power-on, as on the Proteus | the diagnostics menu ([B3](#B3)), with sound ROM tests and Initialize | Initialize would restore the user kits | code (the test and the menu); which keys inferred from the Proteus (reported for the Proteus by [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/) and [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/proteus), which enters the XR 2.30 diagnostics this way); untried |

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | replace both program EPROMs with a new matched pair; nothing is written in the unit; the code has no loader, flash or update message | code |
| U2 | a custom build would go the same way; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) has a procuss set, but it is marked not working (no sound, panel keys not hooked up), so it is no test bed yet | inferred; MAME reported |
| U3 | back up first: Send MIDI Data in the Master menu (master settings, program map, zone maps, user kits) | documented |

## Ghidra quick start

For your own session on your own copy of 1.01 ([R1](https://wiki.jamtronix.com/procussion/sources/index.md#R1)). The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/procussion/ghidra-labels.csv), a first-pass file naming the anchors below, loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the two 64 KB EPROMs interleaved into one 131,072-byte image, the even-byte chip at even addresses; hash in [sources.md](https://wiki.jamtronix.com/procussion/sources/index.md#R1); the chips match MAME's `procuss` set | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader | code |
| J3 | Memory blocks | ROM `0x000000`–`0x01FFFF`, the image; uninitialised blocks for the sound chip at `0x800000`, the I/O chip at `0x900000`–`0x90002F`, and RAM from `0xFF0000` | code |
| J4 | Entry points | the 68000 vector table at 0: stack `0xFFFFFE`, reset `0x3AB0` | code |
| J5 | Where to start | the SysEx gate `0x1238` and its 14-entry command table `0x126C`, the configuration and list requests `0x1670` and `0x16F6`, the diagnostics `0x02A6`; RAM: the device ID `0xFFFFD7D8` | code |
| J6 | Traps | interleave the two chips first; the I/O chip sits at `0x900000` (the Proteus/1 XR's place), not at `0x600100` as on the later modules | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Versions after 1.01, and whether E-mu issued any |
| Q2 | Which buttons give the diagnostics pattern `C` |
| Q3 | Whether the EPROMs are socketed, and their part type |
