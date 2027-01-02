# Lexicon LXP-15 and LXP-15 II

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Lexicon Inc., Massachusetts |
| I2 | Model(s) covered | the **LXP-15** (manual 1991) and the **LXP-15 II** (manual 1994), 1U reverb, pitch and delay processors with Lexicon's Dynamic MIDI patching, five foot-controller inputs and a 40-character display. The II has new presets and reverbs, a MIDI program map and an envelope follower; LXP-15 owners could have their units upgraded to it through a dealer (reported: [Sound On Sound, May 1995](https://www.soundonsound.com/reviews/lexicon-lxp15-ii)). Relatives here: the [PCM 80](https://wiki.jamtronix.com/pcm80/index.md) |
| I3 | Firmware studied | **2.00** (screen text "Version 2.00", Copyright 1994) read; **1.31** (Copyright 1991, the version on the LXP-15's MIDI chart) compared. Both are 64 KB images of one EPROM, shared publicly ([sources.md](https://wiki.jamtronix.com/lxp-15/sources/index.md#firmware-builds-read)). Addresses here are CPU addresses in 2.00's first 32 KB bank |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | LXP-15: manual dated 1991 (documented); LXP-15 II: manual dated 1994, reviewed May 1995 (documented; reported: [Sound On Sound](https://www.soundonsound.com/reviews/lexicon-lxp15-ii)) |
| I8 | Latest official firmware | not confirmed; 2.00 (1994) is the newest image found (code); it has the MIDI map that only the LXP-15 II has, and 1.31 has not, so 2.00 is very likely the II's software (inferred) |
| I9 | Program storage | One 64 KB EPROM holding two 32 KB program banks, each run at 0x0000–0x7FFF, with RAM above (code); its board position U45 is from the image's file name (reported); the diagnostics test a base ROM and banks A and B (documented); see [V1](https://wiki.jamtronix.com/lxp-15/boot-and-firmware/index.md#V1) |
| I10 | Update path | A chip change by a dealer (inferred); the LXP-15 to II upgrade went through dealers ([U1](https://wiki.jamtronix.com/lxp-15/boot-and-firmware/index.md#U1), reported) |
| I11 | Tools to start with | Ghidra's built-in `z80:LE:16:default` (code); load each 32 KB half of the image at 0x0000 as its own block ([M1](https://wiki.jamtronix.com/lxp-15/hardware/index.md#memory-map), code); no emulator known; the SysEx is fully documented, a start for an editor ([midi-documented.md](https://wiki.jamtronix.com/lxp-15/midi-documented/index.md)); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/lxp-15/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | Clear All RAM in diagnostics erases the user registers (documented); VIEW held at power-on opens a list where other tests are factory-only ([K1](https://wiki.jamtronix.com/lxp-15/boot-and-firmware/index.md#K1)) |
| I13 | How a custom build gets in | New ROMs in place of the old (inferred); keep the originals; no loader over MIDI is documented ([U2](https://wiki.jamtronix.com/lxp-15/boot-and-firmware/index.md#U2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Lexicon documents every SysEx message, both dump layouts and the parameter numbers | [midi-documented.md](https://wiki.jamtronix.com/lxp-15/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: the 2.00 receive path checks the documented `06 06` header and nothing else was found beside the documented types; command dispatch not fully traced | [midi-undocumented.md](https://wiki.jamtronix.com/lxp-15/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications; a Z80 control CPU, its two-bank ROM, RAM, interrupt and MIDI ports from the firmware read; the audio processors only as the diagnostics name them (a master and a slave, each with RAM and writable control store) | [hardware.md](https://wiki.jamtronix.com/lxp-15/hardware/index.md) |
| S4 | Boot and firmware update | **a 33-item diagnostics menu at power-on (VIEW held)**, documented by Lexicon | [boot-and-firmware.md](https://wiki.jamtronix.com/lxp-15/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the SysEx dump layouts are documented; storage is battery-backed RAM | [file-formats.md](https://wiki.jamtronix.com/lxp-15/file-formats/index.md) |
| S6 | Menu map | pages: the 16 PAGE positions and the diagnostics; a script can set parameters and store, but not turn PAGE or read the display | [menu-map.md](https://wiki.jamtronix.com/lxp-15/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **SysEx is documented in full**: `F0 06 06` (Lexicon, LXP-15), then a status byte whose high nibble is the message type and low nibble the MIDI channel; requests for the active setup, one register, a small or big parameter, all user data, and (II) the MIDI map; store and recall a register by message; parameter changes in and out | documented (both owner's manuals, chapter 7) |
| F2 | Turning ADJUST sends the parameter change for the parameter it is set to, and recalling a program sends the program's parameters, so a computer can follow the panel | documented |
| F3 | **VIEW held at power-on** opens diagnostics: 33 items including ROM tests by bank, master and slave RAM and writable-control-store tests, shared RAM, nonvolatile memory, audio DRAM, MIDI and display tests; Lexicon tells owners to run only Clear All RAM | documented |
| F4 | The diagnostics' names show a banked ROM (base, A, B), a master and a slave processor each with its own RAM and WCS (writable control store, Lexicon's term for DSP microcode memory), RAM shared between them, and separate nonvolatile memory | documented (names); inferred (what they mean) |
| F5 | 16-bit linear PCM at 31.25 kHz, the same rate as the [JamMan](https://wiki.jamtronix.com/jamman/index.md) | documented |
| F6 | No custom firmware or emulator is known, and no other disassembly was found; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |
| F7 | **The control CPU is a Z80** running from one 64 KB EPROM split into two 32 KB banks, both at 0x0000; the first 1 KB (2.00; 4 KB in 1.31) is the same in both, so reset and interrupt code survive a bank switch; RAM at 0x8000–0xFFFF; the interrupt jumps through a RAM vector | code |
| F8 | The MIDI UART is at I/O ports 0x28 (data) and 0x29 (status, bit 1 = byte received); SysEx is accepted after `06` then `06`, the documented header | code |

## Sources

[sources.md](https://wiki.jamtronix.com/lxp-15/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
