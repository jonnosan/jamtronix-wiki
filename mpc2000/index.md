# Akai MPC2000 and MPC2000XL

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai Professional |
| I2 | Model(s) covered | MPC2000 (often called the "Classic") and MPC2000XL, a cost-reduced MPC3000 with the same sound chip (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)). The XL has four times the program RAM, an ATA interface, its OS in flash and new sample tools; a version with a Zip drive was sold (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)). Roger Linn did not design these, unlike the MPC60 and MPC3000 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000)) |
| I3 | Firmware studied | none read. Written from Akai's manuals and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | MPC2000 1997, reviewed April 1997; MPC2000XL 1999, reviewed December 1999 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000), [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000xl)) |
| I8 | Latest official firmware | MPC2000XL: 1.20 of 7 Feb 2005 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)). MPC2000: 1.72 is the version emulated by [dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator); whether it is the last was not found |
| I9 | Program storage | Classic: OS from disk at each boot, 32 KB boot ROM; XL: 512 KB boot-block flash (reported); the µPD78C10 panel processor has its own 32 KB ROM ([V1 to V8](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#firmware-images), [P2](https://wiki.jamtronix.com/mpc2000/hardware/index.md#P2)) |
| I10 | Update path | New OS files on the Classic's boot disk, an OS file written to flash on the XL (reported, documented); on the XL: SHIFT + LOAD, choose the file, DO IT twice ([U1, U2](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Two MAME-based emulators run Akai's own OS (reported); they are [dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator) and [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)'s driver is not working; [izzyreal/vmpc-juce](https://github.com/izzyreal/vmpc-juce) is a reimplementation; files: [izzyreal/akaifat](https://github.com/izzyreal/akaifat), [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) (reported) |
| I12 | Hazards | The test mode's wave memory and flash tests erase what they test (documented); what the XL does when its flash OS fails the checksum is not known, though the boot area probably survives a failed write (inferred, [B3](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#B3), [U3](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#U3)) |
| I13 | How a custom build gets in | A patched OS on the Classic's boot disk, a patched flash image on the XL (inferred); untried here; the XL image needs its 16-bit word checksum put right ([X2](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#X2)); [dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack) publishes modification source for both (reported, [V9](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#V9)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the XL manual's two implementation charts and its sync options | [midi-documented.md](https://wiki.jamtronix.com/mpc2000/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found | [midi-undocumented.md](https://wiki.jamtronix.com/mpc2000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp) and the MPC2000 service manual; memory and I/O map from MAME | [hardware.md](https://wiki.jamtronix.com/mpc2000/hardware/index.md) |
| S4 | Boot and firmware update | the **service manual's test mode**; the Classic's OS loaded from disk at every start; the XL's flash image and update | [boot-and-firmware.md](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | Akai's FAT with 16.3 names; `.SND` and the other files from [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai) | [file-formats.md](https://wiki.jamtronix.com/mpc2000/file-formats/index.md) |
| S6 | Menu map | the SHIFT + number modes and the test mode, from the XL manual and the service manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/mpc2000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A test mode in the service manual**, entered after start-up with SHIFT + MIXER, OPEN WINDOW, SHIFT + 0: wave memory, pad, flash memory, individual-output and SMPTE tests. The two memory tests erase what they test | documented (MPC2000 service manual); reported for the XL ([mpc-forums.com](https://www.mpc-forums.com/viewtopic.php?p=1023040)) |
| F2 | **The MPC2000 loads its OS from disk at every power-on** (`MPC2000.EXE` and `MPC2000.SYS`); its ROM holds only a 32 KB boot program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [dariuszchynek/mpc2000-emulator](https://github.com/dariuszchynek/mpc2000-emulator)) |
| F3 | **The XL keeps its OS in a 512 KB flash image** with a 16-bit word checksum and a boot area at the top that the update leaves alone | reported ([dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)); inferred (the boot area is kept) |
| F4 | **Third-party firmware modifications** exist for both models, published as assembly source: tuning, filters, mute groups, folders, regions, sampling modes and more | reported ([dariuszchynek/mpc2000_2000xl_mod_pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack)) |
| F5 | Same CPU, panel processor and sound DSP as the [MPC3000](https://wiki.jamtronix.com/mpc3000/index.md): NEC V53, µPD78C10, L7A1045 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| F6 | The sound generator's only SysEx is MIDI Sample Dump; the sequencer records SysEx | documented |
| F7 | Emulations: VMPC2000XL (a reimplementation), MAME and two MAME-based emulators that run Akai's own OS | reported ([izzyreal/vmpc-juce](https://github.com/izzyreal/vmpc-juce), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)) |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/mpc2000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
