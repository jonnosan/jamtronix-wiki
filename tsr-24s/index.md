# DigiTech TSR-24 and TSR-24S

| ID | Item | Value |
|---|---|---|
| I1 | Maker | DigiTech (DOD Electronics Corporation, Sandy, Utah) |
| I2 | Model(s) covered | the **TSR-24** "True Stereo Reverb" (1993) and the **TSR-24S** (1994–95), a 1U multi-effects processor built around DigiTech's S-DISC processor, where the user builds algorithms from effect and mixer modules. The TSR-24S is reported to be a TSR-24 running firmware 2.00 with its host processor clocked at 20 MHz instead of 10 MHz ([tube-tester.com's TSR-24 page](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm), the FAQ pages of a repairer who also sells parts and upgrades for these units). The optional **PPC-200** card (later sold as the PPC-210) adds a second processor. The [GSP 2101](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm) guitar preamp is reported to share the engine |
| I3 | Firmware studied | none read. The TSR-24S owner's manual is for OS V2.00 (its last page); no build was disassembled, and no address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | TSR-24: reviewed December 1993 (reported: [Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/digitech-tsr24/10823)); TSR-24S: manual printed November 1994, reviewed October 1995 (documented; reported: [Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s)) |
| I8 | Latest official firmware | 2.00 for the TSR-24 and TSR-24S (documented: the TSR-24S manual is for OS V2.00); that no later build exists is not confirmed. The PPC-210 card shipped with GSP 2101 builds 2.01.01 and 3.00.00, which are not TSR builds (reported: [tube-tester.com](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm)) |
| I9 | Program storage | EPROMs on the main board, by a repairer's account (reported, [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)); part numbers, sizes and sockets not found ([V1](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#V1)) |
| I10 | Update path | An EPROM swap (reported); 2.00 came on EPROMs with the PPC-200 card for TSR-24 owners, then a hard reset ([U1](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | DigiTech's documented SysEx RAM read (documented, untried); the host CPU is not named and no emulator of the S-DISC exists, so start with the configuration block over `06`, board photos and a dump of your own EPROMs ([P5](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#P5), [Q1](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#Q1)) |
| I12 | Hazards | A hard reset erases every user program and algorithm (reported); Access 1 held at power-on, then Program + ([K1](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#K1)); the battery-backed RAM loses everything when its cell runs down ([B3](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#B3)); the documented SysEx `22` reloads the factory programs, and `47` and `48` write RAM directly ([P7](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#P7), [P11](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#P11)) |
| I13 | How a custom build gets in | New EPROMs in place of the old ones (inferred); keep the originals to undo it; nothing documents a loader over MIDI ([U3](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#U3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | yes: the TSR-24S manual's MIDI menu and chart, and DigiTech's [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) (header `F0 00 00 10 0n 40`): dumps and requests, **RAM read and write**, **key presses**, the current parameter's name and value, resets, the module and algorithm tables | [midi-documented.md](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read; the S-DISC document leaves the RAM contents and its unlisted procedure numbers open | [midi-undocumented.md](https://wiki.jamtronix.com/tsr-24s/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the S-DISC's published figures, the converters, I/O and the battery RAM's position from [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm); the RAM's SysEx address space from the [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf); no CPU part, no memory map | [hardware.md](https://wiki.jamtronix.com/tsr-24s/hardware/index.md) |
| S4 | Boot and firmware update | version on the power-on screen, a hard-reset key, the 2.00 and 20 MHz upgrades as owners report them | [boot-and-firmware.md](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery RAM and SysEx dumps; a program dump's field order from DigiTech's S-DISC document; the bulk dump not decoded | [file-formats.md](https://wiki.jamtronix.com/tsr-24s/file-formats/index.md) |
| S6 | Menu map | pages only, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tsr-24s/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The TSR-24S is a TSR-24 with firmware 2.00 and its host processor at 20 MHz; a TSR-24 given both upgrades shows the same software and can use the PPC-200 card | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| F2 | The DSP is DigiTech's S-DISC: 24-bit samples, a 48-bit accumulator, a 24 × 24 multiplier, 12.3 MIPS of data ALU and 18.4 MIPS of address ALU, 256 K × 24-bit delay memory (5.46 s at 48 kHz) and 256 static 24-bit registers | documented (TSR-24S manual, specifications) |
| F3 | Effects are built by the user from 78 effect modules and 25 mixer modules within a budget of 228 CPU blocks and 256 RAM blocks; the PPC-200 raises the CPU budget and doubles delay and sample time | reported ([Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s); [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| F4 | A whole-memory bulk dump is 25,856 bytes; one program can be sent under another program number | documented (TSR-24S manual, MIDI menu) |
| F5 | Holding Access 1 at power-on and then pressing Program + clears the unit: the owners' cure after a firmware change or a weak battery | reported ([tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm)) |
| F6 | DigiTech's [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) gives the TSR-24 from software 2.0 a remote panel of sorts: `54` and `55` press and hold any front-panel key, `58` returns the parameter on screen with its name and value, and `06`, `47` and `48` read and write the host's RAM | documented; untried |
| F7 | No custom firmware, emulator or disassembly is known; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/tsr-24s/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
