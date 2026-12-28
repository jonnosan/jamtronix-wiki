# Akai MPC60 and MPC60-II

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai Electric (Akai Professional); designed by Roger Linn and his team, the circuit by a team led by David Cockerell (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_MPC)). Operating system 3.x by [Roger Linn Design](https://www.rogerlinndesign.com/support/support-mpc60-version-3-10) |
| I2 | Model(s) covered | MPC60 (1988) and MPC60-II (1991). The Akai ASQ10 sequencer, which runs the same 3.1 software, and the MPC3000 are mentioned only |
| I3 | Firmware studied | none read. Versions named in the sources: 1.0, 1.12, 2.12, 2.14 (Akai); 3.00, 3.1/3.10 and 3.10e (Roger Linn Design); 3.15 (third party). No addresses of our own: the few in this folder are reported, from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) and [gzproduction95-a11y/mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1988 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_MPC) gives 8 Dec 1988; reviewed with version 1.0 in [Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079)); MPC60-II 1991 (reported: [Vintage Synth Explorer](https://vintagesynth.com/akai/mpc60); [Sound On Sound, Nov 1991](https://www.muzines.co.uk/articles/akai-linn-mpc60-ii/7524)) |
| I8 | Latest official firmware | Akai: 2.14, the only Akai version that shipped with SCSI; version 2 was Akai's last (documented: [Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)). Roger Linn Design: 3.10, still sold as a set of four chips (documented: [3.10 overview](https://www.rogerlinndesign.com/support/support-3-10-overview)); 3.10e is the last 3.10 build named in owners' reports (reported: [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| I9 | Program storage | Four socketed 64 KB EPROMs for the 80186 (reported); the panel CPU has a mask ROM and an 8 KB 2764 EPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#firmware-images)) (reported) |
| I10 | Update path | New program EPROMs; there is no loader for the resident program ([boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#U1)) (documented); Roger Linn Design still sells 3.10 as a set of four chips (documented) |
| I11 | Tools to start with | [gzproduction95-a11y/mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools) builds floppy-loaded `.SYS` programs (reported); [MAME's mpc60](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) driver, not working (reported); a disassembler for the 80186, 16-bit x86 ([hardware.md](https://wiki.jamtronix.com/mpc60/hardware/index.md)) (reported) |
| I12 | Hazards | A `.SYS` program on a floppy in the drive at start-up is run (reported: [B3](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#B3)); Init PAR puts the battery-backed system parameters back to factory values (documented: [U3](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#U3)); no other hazard is known |
| I13 | How a custom build gets in | A `.SYS` program on floppy, run at start-up (reported); as [MPC60XL](https://mfbeatz.github.io/mpc60xl/) is; it changes nothing permanent, so starting without the disk undoes it ([boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#U4)) (documented; reported); or new EPROMs ([V8](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#V8)) (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the two 3.1 implementation charts and the MIDI functions, restated; version 1 and 2 differences from reviews | [midi-documented.md](https://wiki.jamtronix.com/mpc60/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: no SysEx command set of the unit's own is documented or reported; SysEx is only recorded and played | [midi-undocumented.md](https://wiki.jamtronix.com/mpc60/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, I/O and memory map at block level, from the maker's specifications and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) | [hardware.md](https://wiki.jamtronix.com/mpc60/hardware/index.md) |
| S4 | Boot and firmware update | version list, EPROM swap, and the boot-time program loader from floppy | [boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | file types and what each holds (documented); a few layouts reported; the disk filesystem not decoded | [file-formats.md](https://wiki.jamtronix.com/mpc60/file-formats/index.md) |
| S6 | Menu map | the key-level menus of 3.1, from Roger Linn's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/mpc60/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The stock OS runs a program from floppy at power-on.** 2.14 looks for `SYSTEM.SYS`, an MS-DOS-style MZ executable, before its own start-up; 3.10e loads a `*.SYS` file during start-up. Roger Linn Design ships its MIDI File Convert and directory-repair utilities this way, and the third-party [MPC60XL](https://mfbeatz.github.io/mpc60xl/) mod loads the same way without changing chips | documented ([Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs), 3.1 manual); reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools/blob/main/docs/research/systems.md)) |
| F2 | SysEx is recorded into tracks and played back as events (under 1,000 bytes a message in 3.1, 512 in 1.0); no SysEx of the unit's own (dump, remote panel, identity) is documented or reported | documented; reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079)) |
| F3 | 3.1 dropped MIDI Sample Dump, Pulse 96 sync, the help screens and the data-changed light to fit the new features into the program EPROMs | documented |
| F4 | Two MIDI inputs (mergeable) and four independent outputs, 64 output channels; the sequencer sends and follows clock with Song Position, reads MTC and reads and writes SMPTE | documented |
| F5 | The rear RS-232C port of the original MPC60 was never given a function; the Marion Systems SCSI option took its place | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)); documented (Roger Linn Design FAQ) |
| F6 | An 80186 main processor, a separate µPD78C11 panel processor and Roger Linn's L4003 sound chip (16 voices, 12-bit samples, 10 outputs); MAME has a driver, marked not working | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/l4003.cpp)) |
| F7 | Third-party operating systems: 3.15 ("Vimana"), said to be built on 3.10, sold on EPROMs; and [MPC60XL](https://mfbeatz.github.io/mpc60xl/), a floppy-loaded mod for 3.15 | reported ([polynominal.com](https://www.polynominal.com/akai-mpc60/), [mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools)) |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/mpc60/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
