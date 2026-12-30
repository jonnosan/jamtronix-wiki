# Korg M1R and M1R EX

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | the M1R (1988) and M1R EX, the two-unit rack versions of the M1 workstation; the EX adds multisounds and programs (inferred from its name; not detailed in the sources used). The M1 and M1 EX keyboards are the family: the same CPU, sound chips, SysEx ID and cards ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| I3 | Firmware studied | M1R 1.06 read here: the two EPROMs (identical to MAME's `korgm1r` set) interleaved to 128 KB ([R1](https://wiki.jamtronix.com/m1r/sources/index.md#R1)); addresses in this folder are for that image at `E0000`. The M1R EX 1.12 pair is held but only compared byte for byte, not read |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1988 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp) dates the M1 family 1988) |
| I8 | Latest official firmware | M1R 1.06 and M1R EX 1.12 are the builds reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)); whether later ones exist was not found; Korg published no version list |
| I9 | Program storage | Two 27C512 EPROMs, high and low bytes, 128 KB in all (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)); whether socketed is not stated |
| I10 | Update path | An EPROM pair swap (inferred); no loader or update file from Korg is documented ([U1](https://wiki.jamtronix.com/m1r/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `x86:LE:16:Real Mode` for the NEC V50 (code: the 1.06 read, [Ghidra quick start](https://wiki.jamtronix.com/m1r/boot-and-firmware/index.md#ghidra-quick-start)), and the M1 emulators [tfraudet/za0](https://github.com/tfraudet/za0) and [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1) (reported); both run the keyboard's Rev 19 program, not the M1R's |
| I12 | Hazards | INT + COMBI + PROG held at power-on erases memory (reported); a received dump replaces memory when protect is off; change the PCM card only with the power off ([K2](https://wiki.jamtronix.com/m1r/boot-and-firmware/index.md#K2)) |
| I13 | How a custom build gets in | A new EPROM pair in place of IC23 and IC32 (inferred); undone by refitting the originals; none has been made |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Korg documents: the M1/M1R SysEx function list, the Universal identity reply, channel messages | [midi-documented.md](https://wiki.jamtronix.com/m1r/midi-documented/index.md) |
| S2 | Undocumented MIDI | nothing beyond Korg's documented set found in the 1.06 code | [midi-undocumented.md](https://wiki.jamtronix.com/m1r/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the CPU and custom chips from MAME and the M1 emulators; a partial I/O map | [hardware.md](https://wiki.jamtronix.com/m1r/hardware/index.md) |
| S4 | Boot and firmware update | the power-on ROM check and initialise keys; the 1.06 start-up path from the code; builds by name; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/m1r/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the three card kinds and what the internal memory holds; layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/m1r/file-formats/index.md) |
| S6 | Menu map | the six modes and the Global functions from the owner's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/m1r/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The M1 family's own program runs in emulation**: [tfraudet/za0](https://github.com/tfraudet/za0) (a plug-in) and [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1) run the keyboard's OS Rev 19 on an emulated V50 and model the tone generator, filter and effects chips from the writes it makes. Neither runs the M1R's build yet; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp) lists the M1R and M1R EX builds but is not working | reported |
| F2 | The CPU is a NEC V50 at 16 MHz; the program is two 64 KB EPROMs read as one 16-bit word at `E0000`–`FFFFF`; 64 KB of battery RAM sits at `00000` | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp)) |
| F3 | Sound comes from Korg's custom chips: two tone generators (MB87402), two filter chips (MB87404) and an effects chip (MB87405) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgm1.cpp), [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/korgm1)) |
| F4 | SysEx is `F0 42 3n 19 …`, the M1's own ID, with dumps of programs, combinations, sequences and global data; the M1R answers a Universal identity request with family `19` and its ROM and software numbers | documented ([M1R owner's manual](https://soundprogramming.net/synthesizers/korg/korg-m1r/)) |
| F5 | Hold **INT** at power-on for a ROM check; INT, COMBI and PROG together initialise memory | reported ([Sweetwater](https://www.sweetwater.com/sweetcare/articles/initialize-reset-preload-korg-m1r-m1rex/)) |
| F7 | **Nothing beyond Korg's documented exclusive was found in the 1.06 code**: the receive side handles the documented function codes only, and no screen read or key press over MIDI exists; PARAMETER CHANGE (`41`) with the dump requests already gives a host full read and write of programs, combinations, global data and sequences | code; documented |
| F8 | At start-up the 1.06 code writes and reads back three bytes of RAM, checks a 16-byte signature in RAM against a copy in the ROM, then reads PIO port C (`0A02`): the keys held at power-on decide whether memory is re-initialised (K1, K2). No separate service-test routine or text was found | code; which keys give which bits inferred |
| F6 | No custom firmware is known. [altstrument: M1](https://altstrument.org/devices/korg-m1/) lists the za0 emulator and [hsiboy/Korg-Librarian](https://github.com/hsiboy/Korg-Librarian); [awesome-music-gear-firmware: Korg](https://github.com/Lapin/awesome-music-gear-firmware#korg) has no M1 entry | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/m1r/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
