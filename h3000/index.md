# Eventide H3000 family

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Eventide |
| I2 | Model(s) covered | the H3000 Ultra-Harmonizer and its family, which share one board design: H3000, H3000-S, H3000-SE, H3000-B (with B+ and B/LT), H3000-D/SX, H3000-D/SE, and the later H3500-dfx and dfx/e (documented: [Eventide's H3000 manual](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Manual.pdf)). The models differ in their EPROMs (algorithms and presets) |
| I3 | Firmware studied | the H3000-SE OS 2.16 EPROM (SEROM1, 64 KB) read; its fixed half placed at `0x8400` from the vectors, its paged half not placed ([J3](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#J3)). Code addresses here are 2.16's at run time, or file offsets where marked. Operating systems 1.53, 2.11, 2.13 and 2.16 named in Eventide's service manual; 2.17 named by [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin) and [true-hybrid-systems/hxxx-project](https://github.com/true-hybrid-systems/hxxx-project). Memory-map addresses are [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)'s, for OS 2.17 |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1987; H3000-S 1988, H3000-B 1990, B+, B/LT, D/SX and D/SE 1994 (documented: [Eventide timeline](https://www.eventideaudio.com/timeline/)) |
| I8 | Latest official firmware | not found in Eventide's documents; 2.16 is the newest the service manual lists; 2.17 is reported (reported: [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)) |
| I9 | Program storage | EPROMs in sockets: a 64 KB OS EPROM (U53) and up to four effect EPROMs (documented); the three DSPs run from RAM that the 6809 fills from the effect EPROMs at each program load ([V1](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#V1)–[V3](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#V3)) |
| I10 | Update path | EPROM swap (documented); Eventide shipped each model and upgrade as a set of EPROMs, with jumpers set by EPROM size, and no loader ([U1](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `6809:BE:16` for the OS (code); the fixed half loaded at `0x8400` ([J3](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#J3)), TMS32010 for the DSP code (documented: the parts); [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin) emulates the whole unit on the original EPROMs (reported); Eventide's SELFTEST EPROM tests a unit |
| I12 | Hazards | The NVRAM's built-in battery dies after about ten years, taking the presets (documented); FUNCTION at power-on offers to clear all presets ([K1](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#K1)); a received preset dump replaces every user program (documented); 256 K and 512 K EPROMs can't be mixed |
| I13 | How a custom build gets in | New EPROMs: an OS in U53, effect code in the four effect sockets (inferred); undone by refitting the old chips; the effect sockets also take Eventide's SELFTEST EPROM ([U3](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#U3)); untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Eventide documents: program change, the patch map, bank select (universal SysEx or NRPN), parameter NRPNs, the three dump requests, device number and SysEx enable, the MIDI monitor | [midi-documented.md](https://wiki.jamtronix.com/h3000/midi-documented/index.md) |
| S2 | Undocumented MIDI | the 2.16 code checks `F0`, Eventide's `1C` and the H3000's model byte `60`, and holds the `F0 1C` header it sends; **the documented dump requests look like an ASCII-hex call of an OS address with a checksum** (inferred, untried); dump layouts reported per algorithm | [midi-undocumented.md](https://wiki.jamtronix.com/h3000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the architecture in full from Eventide's service manual (6809 host, three TMS32010s, the global bus, delay memory); the 6809's memory map from [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin) | [hardware.md](https://wiki.jamtronix.com/h3000/hardware/index.md) |
| S4 | Boot and firmware update | every OS version and EPROM set by model, jumpers, the SELFTEST EPROM, clearing memory at power-on | [boot-and-firmware.md](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | what the NVRAM holds and how dumps carry it; layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/h3000/file-formats/index.md) |
| S6 | Menu map | the four mode keys, the FUNCTION menus in order, MIDI expert pages, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/h3000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A 6809 runs the unit; three TMS32010 DSPs ("PELs") make the sound** from 2 K words of program RAM each, which the 6809 loads through a host port after resetting them; each PEL boots from its own pair of tiny PROMs. They share one global bus with the converters and 64 K words of delay memory, 104 instructions per sample at 44.1 kHz | documented ([service manual](https://cdn.eventideaudio.com/uploads/2021/09/H3000-Service.pdf)) |
| F2 | **Everything is in socketed EPROMs**: the OS (U53, 64 KB) and up to four effect EPROMs of 256 K, 512 K or 1 Mbit, set by jumpers; the models and upgrades are EPROM sets | documented |
| F3 | **The whole unit runs in emulation**: [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin) emulates the 6809 board and the three TMS32010s on the original OS 2.17, effect EPROMs and boot PROMs, as an AU/VST3 plug-in (GPL-3.0) | reported |
| F4 | **The dump requests are ASCII-hex**: Eventide's three requests carry `FE46`, `FE42` or `FE44` followed by a byte that makes the sum `00`, all as ASCII digits; FE42 to FE46 lie in the OS EPROM's window, so code `7C` looks like a call to an address in the OS, and other addresses may run other routines | inferred; untried |
| F5 | **A MIDI monitor is built in**: Expert MIDI shows the last 13 bytes received in hex and a clock counter | documented |
| F6 | **FUNCTION held at power-on** asks whether to remove all presets, then whether to reset the operating system's settings | documented |
| F8 | **The 2.16 OS checks Eventide's SysEx in code**: a receive test compares bytes with `F0` (`0x8634`), `1C` (`0x865E`) and the model byte `60` (`0x8669`), the documented leader `F0 1C 60` ([V2](https://wiki.jamtronix.com/h3000/midi-documented/index.md#V2)), with `7F` (`0x8658`) leading to a universal-SysEx path (`0x871C`); the image holds an `F0 1C` header for what it sends (file `0x907D`, paged); the [Eclipse](https://wiki.jamtronix.com/eclipse/index.md) uses the same Eventide ID | code |
| F9 | **The OS has a factory menu**: its screen text includes "Factory Functions; Service People only !" (`0xC80B`), a self-test list ("(Selftest)" at `0xC93E`, "(Test all)") and "(MIDI-Mon)" (`0xEB87`), the documented MIDI monitor ([F5](#F5)); the menu is entered through a RAM vector, so how it is reached is not traced | code (screen text only) |
| F7 | No custom firmware for the H3000 is known; neither [altstrument](https://altstrument.org/) nor the [awesome firmware list](https://github.com/Lapin/awesome-music-gear-firmware) lists one | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/h3000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
