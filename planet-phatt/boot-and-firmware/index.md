# E-mu Planet Phatt and Carnaval: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Planet Phatt OS | two 27C2001 EPROMs, high and low bytes | 1.01 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); code (read, [R1](https://wiki.jamtronix.com/planet-phatt/sources/index.md#R1)) |
| V2 | Carnaval OS | two ST M27C2001 EPROMs | 1.00 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); code (read, [R2](https://wiki.jamtronix.com/planet-phatt/sources/index.md#R2)) |
| V3 | Sounds | an 8 MB sample ROM card | Planet Phatt sets `0D` and `0E`; Carnaval's not known | documented (Planet Phatt IDs); reported (size) |

E-mu published no images. No other versions were found. The version shows in the reply to `F0 18 0A dd 0A F7`
(documented).

## Boot sequence

Read only as far as the diagnostics test. On the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md), the boot probes RAM, checks
the settings' checksum (a mismatch resets settings and Songs), and loads the LCD's characters; the same is likely here
(inferred).

| ID | Step | Tag |
|---|---|---|
| B1 | The reset code reads a row of the panel's buttons through the I/O chip (`0x600112`) and, when its low four bits read `C`, jumps to the diagnostics instead of booting: `0x5E70` on the Planet Phatt, `0x5EE0` on the Carnaval. The [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#B2) does the same, from the same address as the Planet Phatt | code |
| B2 | The diagnostics menu: auto cycle, auto test, panel, LCD, NV RAM, program ROM, the G-chip and H-chip tests, NV glitch, MIDI, frequency response, channel, audio return, Initialize | code (strings) |
| B3 | A checksum block as on the Orbit: a word at `0x140` and the ROM's length at `0x144` (`0x80000`, 512 KB), for the diagnostics' program-ROM test | code |
| B4 | At start-up a probe of the sound hardware sets the module type the version reply carries: `03` Planet Phatt, `04` Carnaval, `00` if the probe fails | code |

### Power-on keys

| ID | Keys | What happens | Erases | Tag |
|---|---|---|---|---|
| K1 | very probably both cursor buttons, held at power-on | the hidden diagnostics menu ([B1](#B1), [B2](#B2)); some of its tests replace all user presets | some tests | code (the test and the menu); inferred (which buttons, from the [Orbit](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md#B2)); not documented |

The Planet Phatt manual documents no power-on keys.

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | An update is an EPROM swap: neither build has a loader, flash or update message | code |
| U2 | Back up first with Send MIDI Data (user presets, beats, master settings) | documented |

## Ghidra quick start

For your own session on your own copy of either build ([R1, R2](https://wiki.jamtronix.com/planet-phatt/sources/index.md#firmware-builds-read)). The labels files
are [ghidra-labels-phatt.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/planet-phatt/ghidra-labels-phatt.csv) and [ghidra-labels-carnaval.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/planet-phatt/ghidra-labels-carnaval.csv),
first-pass files that name the anchors below, loaded by [import_labels.py](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/import_labels.py) ([how](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/ghidra/README.md)).

| ID | Step | Detail | Tag |
|---|---|---|---|
| J1 | Image | the two 256 KB EPROMs of one build, interleaved into one 524,288-byte image: the high-byte chip's bytes at even addresses, the low-byte chip's at odd. Hashes in [sources.md](https://wiki.jamtronix.com/planet-phatt/sources/index.md#firmware-builds-read); the chips match MAME's `phatt` and `carnaval` sets | code |
| J2 | Language | Ghidra's built-in `68000:BE:32:default`, raw binary loader | code |
| J3 | Memory blocks | ROM `0x000000`–`0x07FFFF`, the image; uninitialised blocks for the LCD at `0x600080`, the I/O chip at `0x600100`–`0x60012F`, the sound chips from `0x800000`, and RAM to `0xFFFFFF` | code |
| J4 | Entry points | the 68000 vector table at 0: stack `0xFFFFFE`; reset `0x2980` (Planet Phatt), `0x29F0` (Carnaval) | code |
| J5 | Where to start | the SysEx gate and its 52-entry command table (`0x7A20` and `0x7A42` on the Planet Phatt), the panel handlers for `17` and `19`, the beat and Song handlers for `30`–`33`, the version reply at `0x7F8E`, the diagnostics at `0x5E70` / `0x5EE0`; RAM: the device ID `0xFFFFC84B`, the module type `0xFFFFD0FC`, the current beat `0xFFFFC9EE` | code |
| J6 | Traps | interleave the two chips first; the I/O chip is E-mu's own, not a stock 68901, so a 68901 register map misleads; a second, near-identical copy of the SysEx dispatch sits near `0x8000` | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any Planet Phatt or Carnaval versions besides 1.01 and 1.00 exist |
| Q2 | Which buttons give the diagnostics pattern `C` |
| Q3 | How far the Planet Phatt and Carnaval code differs from the Orbit's V2.00 |
