# Behringer FCB1010: boot and firmware

## Firmware images

| ID | Point | Tag |
|---|---|---|
| B1 | The firmware is in a one-time-programmable PROM in a socket, outside the MCU; an update means fitting a new chip | reported ([fcb1010.eu FAQ](https://www.fcb1010.eu/)); documented (Behringer's chip-upgrade instructions for UnO) |
| B2 | Behringer's own versions: the manual says versions **1.4 and later** calibrate the pedals directly by 1+5 at power-on, so older versions exist. No list of versions was found | documented |
| B3 | Behringer's **2.4.1B** is in a public firmware collection: a 27C256 image and a 27C512 image holding it twice, with a note that it supersedes 2.3 ([sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md#firmware-builds-read)); it is read here | reported; code |
| B4 | **Replacement firmwares**, each sold as a programmed PROM: [UnO, UnO2, UnO4Kemper and FCB-505](https://www.fcb1010.eu/uno.html) (UnO since 2006; UnO2 is registered online to one unit and shows `-lic` until then) and [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom) (revisions 1.1–3.2, 2011–2016) | reported; documented (UnO2 manual) |
| B5 | A from-scratch firmware project, [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) (2019, public domain, unfinished), builds with SDCC. For development its author replaced the MCU with an AT89C51RD2 programmed over its serial bootloader, after an EPROM emulator proved less reliable | reported |

## Boot sequence

Power-on key combinations, stock firmware (all documented in Behringer's manual unless tagged otherwise). The
switches are held while switching on, for about 2.5 s where stated.

| ID | Held at power-on | What happens | Tag |
|---|---|---|---|
| K1 | none | normal start: the last bank and preset | documented |
| K2 | DOWN (about 2.5 s) | global configuration (DIRECT SELECT, MIDI FUNCTION and CONFIG pages) | documented |
| K3 | 1+3 | **self-test**: all LEDs light; each switch, UP and DOWN included, is pressed to turn its LED off; the relays click four times; the display shows `A1` if MIDI OUT is looped to MIDI IN, `F1` if not; DOWN then leads into pedal calibration | documented; code (2.4.1B: `0x2200`) |
| K4 | 1+5 | pedal calibration directly (versions 1.4 and later): pedal A up, down, then pedal B up, down, each confirmed with UP. It is reported to clear the global settings too (below) | documented; reported (the cleared settings); code (2.4.1B: `0x2470`) |
| K5 | 1+6, 1+7 or 1+8 (about 2.5 s) | **factory reset**: all presets overwritten with one of three default sets (1+6 for V-AMP products, 1+7 for Behringer guitar amps, 1+8 for BASS V-AMP); the display counts down `09` to `00` with flashing points | documented; code (2.4.1B: 1+6 at `0x2B07`, 1+7 at `0x2BC3`) |
| K6 | 1+9 (UnO only) | initialises UnO's extended memory, needed once after fitting the UnO chip; countdown 9 to 0 | documented (UnO 1.0.4 guide) |

Pedal calibration by 1+5 also cleared the global settings on every Behringer firmware and on UnO up to 1.0.2.f;
UnO 1.0.3 stopped that (reported, [UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt)). A forum
post mentions a "factory mode" entered by held switches without naming them
([Cantabile forum](https://community.cantabilesoftware.com/t/behringer-fcb1010-improved-rom/4185)); it is probably
one of K3–K5 (inferred).

## Firmware update

| ID | Point | Tag |
|---|---|---|
| U1 | No update over MIDI: the program is in a one-time PROM; an update is a chip swap with the unit open (note the chip's orientation) | reported ([fcb1010.eu](https://www.fcb1010.eu/); [el34world](https://el34world.com/Misc/Music/FCB_1.htm)) |
| U2 | Recovery from a bad chip is fitting another chip; there is nothing to brick in the MCU (its program is external) | inferred |
| U3 | Presets are kept across a chip swap (they are in the EEPROM), but UnO asks for a dump first and then needs K6 | documented (UnO 1.0.4 guide) |
| U4 | A custom firmware is plainly possible: replacements from two makers and one from-scratch project exist (B4, B5). Each build costs a PROM, unless the MCU is swapped for a flash-based 8051 as [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) did | reported; inferred (the cost) |

## Ghidra quick start

For your own session on your own copy of the image; we publish no image. The labels file is
[ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/fcb1010/ghidra-labels.csv) (24 addresses), loaded by
[import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | stock 2.4.1B, 32,768 bytes ([R1](https://wiki.jamtronix.com/fcb1010/sources/index.md#R1)), plain | code |
| J2 | Language | Ghidra's built-in `8051:BE:16:default`, raw binary | code |
| J3 | Memory blocks | the image at CODE `0x0000`; EXTMEM `0x0000`–`0x0001` (panel latches) and `0x8000`–`0x87FF` (the memory image), uninitialised ([memory map](https://wiki.jamtronix.com/fcb1010/hardware/index.md#memory-map)) | code |
| J4 | Entry points | reset `0x0000`, on to `0x0040`; serial interrupt `0x0CD2`, timer 0 `0x03A1`, timer 2 `0x0649` | code |
| J5 | Where to start | the SysEx parser `0x0680` and its command branches `0x06E1` and `0x06FC`; byte in `0x0E0E`, byte out `0x0E50`; the power-on key check `0x0115` | code |
| J6 | Traps | the program ends at `0x313E`, the rest is empty; the panel latches are not at the addresses FCB1010-lib gives ([memory map](https://wiki.jamtronix.com/fcb1010/hardware/index.md#memory-map)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The stock PROM's part number on a unit; 2.4.1B was issued for a 27C256 or 27C512 (reported), and an online listing names a "2.50.1E" chip, unchecked |
| Q2 | Behringer's version history: which versions exist, and what 1.4 changed besides direct calibration |
| Q3 | Where the version is shown, if anywhere (the manual describes no version display) |
