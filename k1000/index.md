# Kurzweil 1000 series (1000 PX, SX, HX, GX, AX)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Kurzweil Music Systems (Young Chang from 1990) |
| I2 | Model(s) covered | the 2U rack expanders 1000 PX (Professional), PX Plus, SX (strings), HX (horns), GX (guitar) and AX (Acoustic, later AX Plus), and the K1200 Pro I, Pro II and Pro III they upgrade to. The K1000 and K1200 keyboards share the design and are noted where the sources compare them; the [K2000](https://wiki.jamtronix.com/k2000/index.md) is the next generation |
| I3 | Firmware studied | none read here. The GX's program "PRO PGM" V2.2 and SETUP V2.5 are read by others ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)); addresses in this folder are theirs, for that pair |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | production began in autumn 1987; the 1200 series ended in April 1992 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)); the GX 1988 (reported: [altstrument](https://altstrument.org/devices/kurzweil-1000-gx)) |
| I8 | Latest official firmware | the "version 5" OS, which every module can take, the original K1000 keyboard only with its daughterboard (reported: [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)); its sub-versions and date not found |
| I9 | Program storage | Two 27C512 program EPROMs and two SETUP EPROMs, socketed (reported: [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)); the SETUP holds the sound definitions |
| I10 | Update path | EPROM swap: new program and SETUP pairs, with sound ROMs to match (reported: [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)); no loader known |
| I11 | Tools to start with | 68000 disassembly (reported: [yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)); no emulator; [K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta) decodes the wave and SETUP formats |
| I12 | Hazards | VALUE YES + NO at power-on clears user memory (reported, from the code: [B3](https://wiki.jamtronix.com/k1000/boot-and-firmware/index.md#B3)); a program and SETUP that don't match stop the boot with SVMM (reported) |
| I13 | How a custom build gets in | New program or SETUP EPROMs (reported: [K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta) builds SETUP pairs); undone by refitting the old chips; not yet tried on a unit |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none found: no MIDI implementation or SysEx document was found; what reviews say is restated | [midi-documented.md](https://wiki.jamtronix.com/k1000/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; Kurzweil's ObjectMover is reported to show a module's front panel on a computer, a lead to a remote panel | [midi-undocumented.md](https://wiki.jamtronix.com/k1000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and a memory map from others' reading of the GX's chips and firmware | [hardware.md](https://wiki.jamtronix.com/k1000/hardware/index.md) |
| S4 | Boot and firmware update | two power-on key combinations from the code (a Test Supervisor and a hard reset), the chip upgrades | [boot-and-firmware.md](https://wiki.jamtronix.com/k1000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | wave ROM and SETUP formats decoded by others | [file-formats.md](https://wiki.jamtronix.com/k1000/file-formats/index.md) |
| S6 | Menu map | power-on states, the Test Supervisor's menus and the play state; front-panel pages not mapped | [menu-map.md](https://wiki.jamtronix.com/k1000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Program and sound definitions are separate EPROM pairs**: PRO PGM (the OS) and SETUP (programs, keymaps, soundfiles, which point into the wave ROMs). The OS indexes SETUP objects at boot, so new ones can be appended without moving factory data: the route [K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta) takes to add 33 new patches to a GX | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)) |
| F2 | **A Test Supervisor at power-on**: both PROGRAM buttons held at reset jump to a service menu of LCD, button, ROM, RAM, battery, timer, UART, MIDI loop, sound ROM and sine tests | reported (code, untried: [yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md); the same entry by owners: [K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/)) |
| F3 | **A 68000 at 10 MHz (MC68000P10) with two custom "Arnold" sound chips** and twelve 8-bit wave ROM sockets in four banks of three; each bank holds about a million 12-bit sign-magnitude samples | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)) |
| F4 | **Every module can become a Pro I, II or III** by adding sound ROMs and swapping OS and SETUP chips, unless some sound ROMs are soldered in; the GX had no factory ROM expansion | reported ([K1000.net](https://www.k1000.net/upgrades/upgradeprocess1/), [Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| F5 | Program changes 0–99 select programs; numbers from 101 select a playlist of 100, giving 1,000 patches by two messages | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |
| F6 | The OS checks its version fields against the SETUP's at boot and stops with SVMM if they disagree | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)) |

Custom data: [K1000 Studio](https://github.com/yuyoi/Kurzweil-1000-Rosetta), listed in
[altstrument](https://altstrument.org/devices/kurzweil-1000-gx); not in the
[awesome-music-gear-firmware list](https://github.com/Lapin/awesome-music-gear-firmware). Related: the
[K2000](https://wiki.jamtronix.com/k2000/index.md), Kurzweil's next platform.

## Sources

[sources.md](https://wiki.jamtronix.com/k1000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
