# Roland D-110

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the D-110 multitimbral LA sound module (1988, one rack unit). Its family: the D-10 and D-20 keyboards, which share its board design and preset ROM ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)); the D-5; the MT-32, CM-32L and LAPC-I, which use the same LA32 chip and SysEx model ID; and the larger D-50 and D-550 |
| I3 | Firmware studied | 1.06 (5 Apr 1988) read here, the same image as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp)'s (size and SHA-256 in [sources.md](https://wiki.jamtronix.com/d-110/sources/index.md#R1)); the Ghidra quick start, the labels file and rows tagged code are for 1.06. Rows that cite [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md) give 1.10's addresses. MAME also names 1.01 (22 Mar 1988) and 1.10 (30 Aug 1988) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1988 (documented: Roland's service notes are dated June 1988, [soundprogramming.net](https://soundprogramming.net/synthesizers/roland/roland-d-110/)) |
| I8 | Latest official firmware | 1.10, 30 Aug 1988 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp), [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11)); no later build found |
| I9 | Program storage | A 32 KB EPROM, IC19, socketed (documented: service notes; socket reported by [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/how-to-reverse-engineer/HARDWARE.md)); a 128 KB mask ROM, IC15, holds the preset and wave tables and is read as data ([V1](https://wiki.jamtronix.com/d-110/boot-and-firmware/index.md#V1)) |
| I10 | Update path | An EPROM swap by a service centre (documented: service notes); no loader for owners is documented ([U1](https://wiki.jamtronix.com/d-110/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `MCS96:LE:16` language, with the [Ghidra quick start](https://wiki.jamtronix.com/d-110/boot-and-firmware/index.md#ghidra-quick-start) (code), and [MAME's d110 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp) (reported); the driver runs the program without sound, Ghidra has an MCS96 language, and [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11) has its own MCS-96 assembler, disassembler and simulator |
| I12 | Hazards | The power-on test mode's RAM tests clear internal memory and a RAM card (documented); a received SysEx bulk load overwrites memory unless Memory Protect is on; the factory initialise erases every user patch ([K3](https://wiki.jamtronix.com/d-110/boot-and-firmware/index.md#K3)) |
| I13 | How a custom build gets in | A new 27C256 in the IC19 socket, undone by refitting the original (reported: [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11), tried on a unit by its author); a full build also replaces IC15 with flash on an adapter |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the Roland SysEx frame and handshake, the transfer functions and channel messages from the owner's manual; the full address map not restated | [midi-documented.md](https://wiki.jamtronix.com/d-110/midi-documented/index.md) |
| S2 | Undocumented MIDI | the `F0 00` path read in 1.06 here; from others' reading of 1.10: a SysEx display area, the serial debug monitor that path feeds (unconfirmed), the full address-map table | [midi-undocumented.md](https://wiki.jamtronix.com/d-110/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chip list from Roland's service notes; memory map from MAME and the Rosetta project | [hardware.md](https://wiki.jamtronix.com/d-110/hardware/index.md) |
| S4 | Boot and firmware update | test mode, version display and initialise keys; the version history to 1.07 from the service notes | [boot-and-firmware.md](https://wiki.jamtronix.com/d-110/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the memory card and what each transfer moves; the wave ROM format as decoded by others | [file-formats.md](https://wiki.jamtronix.com/d-110/file-formats/index.md) |
| S6 | Menu map | modes and their pages from the owner's manual, the test mode from the service notes; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/d-110/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Custom firmware exists**: [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11) patches the owner's own 1.10 dump of IC19 (and IC15) to add an arpeggiator, step sequencer, chords, unison, a mod matrix and wave sequencing, and [yuyoi/Rompler-RosettaRom](https://github.com/yuyoi/Rompler-RosettaRom) swaps the wave mask ROMs for flash to play the owner's own samples. Both report working on a real D-110 and keep the stock chips | reported |
| F2 | The program is one socketed 32 KB EPROM (IC19) for an Intel 8097BH at 12 MHz; the OS does not checksum it, so a patched EPROM needs no fix-up | documented (chips); reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md), no checksum) |
| F3 | **Service test mode**: hold the two lowest right-hand keys at power-on (Enter and Number −). It checks the keys, the outputs, the reverb, MIDI by loop-back, a RAM card and the internal RAM, and the RAM tests erase what they test | documented (service notes); keys reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| F4 | The program also holds a serial debug monitor (load, checksum and break messages) entered from a TRAP; SysEx beginning `F0 00` is routed to a separate buffer that monitor reads. Whether the monitor really talks over MIDI is unconfirmed | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
| F5 | SysEx uses Roland's model ID `16`, the LA family's (MT-32, CM-32L), with the full handshake (WSD, RQD, DAT, ACK, EOD, ERR, RJC) besides one-way RQ1 and DT1. Address `20 00 00` maps to a 129-byte LCD text area, as on the MT-32 | documented (frame); reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md), the map) |
| F6 | [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_d10.cpp) emulates the CPU, panel, LCD and memory card but not the LA32 or the reverb, so it is useful for UI and SysEx work only; the MT-32 sibling's LA32 is emulated by [munt/munt](https://github.com/munt/munt) and, at gate level, by [nukeykt/Nuked-MT32](https://github.com/nukeykt/Nuked-MT32), in FPGA by [gmcnaught/synthcores' MT-32 core](https://github.com/gmcnaught/synthcores/tree/main/cores/mt32) (checked against Nuked-MT32 sample for sample) and in a plug-in by [Ostrich 32](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-32) (MT-32, CM-32L, CM-32LN) | reported |
| F8 | **1.06 read**: its MIDI receive interrupt keeps SysEx with Roland's ID `41` for the documented parser (DT1, RQ1 and the handshake, model `16`) and sends SysEx that starts `F0 00` to a ring of its own, as reported for 1.10 (F4); any other ID is dropped. Nothing else beyond Roland's documented set was found in the receive code | code |
| F9 | The test mode's screens ("D-110 TEST MODE analog out test", "all switch ok", the RAM and card tests) sit at `0x0A0A` onwards in IC19, in the part of the chip reached through the bank window ([M3](https://wiki.jamtronix.com/d-110/boot-and-firmware/index.md#M3)) | code |
| F7 | The custom-firmware directories: [altstrument: D-110](https://altstrument.org/devices/roland-d-110/) lists both Rosetta projects; [awesome-music-gear-firmware: Roland](https://github.com/Lapin/awesome-music-gear-firmware#roland) has no D-110 entry | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/d-110/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
