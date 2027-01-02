# DigiTech TSR-24 and TSR-24S

| ID | Item | Value |
|---|---|---|
| I1 | Maker | DigiTech (DOD Electronics Corporation, Sandy, Utah) |
| I2 | Model(s) covered | the **TSR-24** "True Stereo Reverb" (1993) and the **TSR-24S** (1994–95), a 1U multi-effects processor built around DigiTech's S-DISC processor, where the user builds algorithms from effect and mixer modules. The TSR-24S is reported to be a TSR-24 running firmware 2.00 with its host processor clocked at 20 MHz instead of 10 MHz ([tube-tester.com's TSR-24 page](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm), the FAQ pages of a repairer who also sells parts and upgrades for these units). The optional **PPC-200** card (later sold as the PPC-210) adds a second processor. The [GSP 2101](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm) guitar preamp is reported to share the engine |
| I3 | Firmware studied | **2.30** read (one 512 KB image, EPROM labelled V2.30); **2.00** (two 256 KB images, U30 and U33) compared; both shared publicly ([sources.md](https://wiki.jamtronix.com/tsr-24s/sources/index.md#firmware-builds-read)). Addresses here are Z180 logical addresses in 2.30 unless a row says physical |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | TSR-24: reviewed December 1993 (reported: [Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/digitech-tsr24/10823)); TSR-24S: manual printed November 1994, reviewed October 1995 (documented; reported: [Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s)) |
| I8 | Latest official firmware | 2.30 for the TSR-24S, on a single EPROM labelled V2.30 from a board dated September 1996 (reported: the image's notes); it differs from 2.00 in 29% of its bytes (code). The manual is for OS V2.00 (documented). The PPC-210 card shipped with GSP 2101 builds 2.01.01 and 3.00.00, which are not TSR builds (reported: [tube-tester.com](https://www.tube-tester.com/sites/gsp2101/sites/gsp2101upgrade.htm)) |
| I9 | Program storage | 512 KB of EPROM, mapped in by the Z180's MMU (code); two 27C020 (U30 low half, U33 high half) for 2.00, one 27C4001 at U30 on the later board 05-6209 rev B (reported: the images' names and notes); see [M1](https://wiki.jamtronix.com/tsr-24s/hardware/index.md#memory-map) |
| I10 | Update path | An EPROM swap (reported); 2.00 came on EPROMs with the PPC-200 card for TSR-24 owners, then a hard reset ([U1](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `z180:LE:16:default` (code); MAME's Z180 core; only logical 0x0000–0x8FFF is fixed ROM, so load the 8 KB banks separately ([M1](https://wiki.jamtronix.com/tsr-24s/hardware/index.md#memory-map)); DigiTech's documented SysEx RAM read (documented, untried) ([P5](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#P5)); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | A hard reset erases every user program and algorithm (reported); Access 1 held at power-on, then Program + ([K1](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#K1)); the battery-backed RAM loses everything when its cell runs down ([B3](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#B3)); the documented SysEx `22` reloads the factory programs, and `47` and `48` write RAM directly ([P7](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#P7), [P11](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#P11)) |
| I13 | How a custom build gets in | New EPROMs in place of the old ones (inferred); keep the originals to undo it; nothing documents a loader over MIDI ([U3](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md#U3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | yes: the TSR-24S manual's MIDI menu and chart, and DigiTech's [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) (header `F0 00 00 10 0n 40`): dumps and requests, **RAM read and write**, **key presses**, the current parameter's name and value, resets, the module and algorithm tables | [midi-documented.md](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found in the read: the receive routine handles program changes, control changes and SysEx, all documented; the SysEx procedures run in banked code not traced; the S-DISC document's gaps stay open | [midi-undocumented.md](https://wiki.jamtronix.com/tsr-24s/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the S-DISC's published figures, the converters, I/O and the battery RAM's position from [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm); the RAM's SysEx address space from the [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf); the Z180 host and its MMU map from the firmware read; no map | [hardware.md](https://wiki.jamtronix.com/tsr-24s/hardware/index.md) |
| S4 | Boot and firmware update | version on the power-on screen, a **19-item test menu in the firmware** (entry not found), a hard-reset key, the 2.00 and 20 MHz upgrades as owners report them | [boot-and-firmware.md](https://wiki.jamtronix.com/tsr-24s/boot-and-firmware/index.md) |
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
| F7 | No custom firmware or emulator is known, and no other disassembly was found; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |
| F8 | **The host is a Z180 (HD64180 family)**: reset sets the MMU (CBAR B9, CBR 75), so logical 0x0000–0x8FFF is fixed ROM, 0x9000–0xAFFF an 8 KB window on the rest of the 512 KB, and 0xB000–0xFFFF RAM at physical 0x80000; MIDI comes in on the Z180's own serial channel ASCI1 | code |
| F9 | **A 19-item test menu is in the firmware** (2.00 and 2.30): 0 SDISC Test, TBL SET=0xFF, FAST MIDI PRGS, RIGHT DRY LEVL, SEL ANL INPUT, CONTRAST, INP: EXT SW, LED Test, Buttons, SAR CONVERT, INP: SAR/XDNE, LED DIGIT, LED SEGMENTS, SDISC 1 & 2, Xfer F Alg, Re-Init Zregs, NG Value, MC symbols, 18 NEW Program; its code is in banks 0x22 and 0x2A; what opens it (a menu item or keys) was not found | code (names, place); not known (entry) |
| F10 | **2.30 is a later build than the 2.00 the manual covers**: one 512 KB EPROM in place of two, on a 1996 board | reported (label, board); code (the images differ) |
| F11 | A "Sales Banner" setting and a set of scrolling selling lines ("Over 75 effects to choose from", "Tap into the capabilities of parallel processing with the PPC-200 expansion board") sit beside the test menu; what turns the banner on was not traced | code |

## Sources

[sources.md](https://wiki.jamtronix.com/tsr-24s/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
