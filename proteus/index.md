# E-mu Proteus/1, /2, /3 and their XR versions

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the first-generation Proteus 1U sound modules: Proteus/1 (Pop/Rock), Proteus/1 Plus Orchestral, Proteus/2 (Orchestral), Proteus/3 (World), and the XR version of each, which has more user preset memory. The [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md) is a later member of the same family; the Pro/Cussion and Vintage Keys share the board pattern and are noted where the sources compare them |
| I3 | Firmware studied | none read here. Proteus/1 XR 2.00 and 2.30 and Proteus/1 2.05 are read by others ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); addresses in this folder are theirs, for XR 2.00 unless marked |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Proteus/1 March 1989, Proteus/2 January 1990, Proteus/3 1991, each XR the same year (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Proteus)) |
| I8 | Latest official firmware | 2.30 for the Proteus/1 XR (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); 2.05, dated 1992, for the Proteus/1 (reported: [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); Proteus/2 and /3 not found |
| I9 | Program storage | Two 27C512 EPROMs, even and odd bytes, 128 KB (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); socketed is inferred from E-mu's chip-swap updates ([V1](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#V1)) |
| I10 | Update path | EPROM swap only (inferred); no loader is documented or reported, and E-mu's updates were new chip pairs ([U1](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | 68000 disassembly, and three emulators running the XR's own firmware (reported); [MAME's emu68k](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [emu-proteus-xr-MiSTer](https://github.com/gmcnaught/emu-proteus-xr-MiSTer), [Lemus em-digital-p1](https://lemusdev.org/em-digital-p1); [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus) for the SysEx |
| I12 | Hazards | A received preset dump replaces that preset without asking (documented); diagnostics' Initialize rewrites every user preset ([K1](https://wiki.jamtronix.com/proteus/menu-map/index.md#K1), reported); [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emuproteus) overwrites the program map and preset 127 (reported) |
| I13 | How a custom build gets in | A new pair of 27C512 EPROMs (inferred); undone by refitting the old pair; untried; run it in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) first ([U2](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md#U2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the operation manual's channel messages and SysEx commands 00–07 (presets, parameters, tuning, program map), with the rest of the command set from E-mu's SoundEngine document for the same product ID | [midi-documented.md](https://wiki.jamtronix.com/proteus/midi-documented/index.md) |
| S2 | Undocumented MIDI | leads only: the front-panel request and switch press of the SoundEngine document, which the [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md) answers; a factory debug serial port on the XR board | [midi-undocumented.md](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the XR's memory map, sound chip registers and clocks, from others' reading of the firmware and the published schematics | [hardware.md](https://wiki.jamtronix.com/proteus/hardware/index.md) |
| S4 | Boot and firmware update | versions, the diagnostics entry at reset, EPROM updates | [boot-and-firmware.md](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | no removable media; the sound ROM layout from others' work | [file-formats.md](https://wiki.jamtronix.com/proteus/file-formats/index.md) |
| S6 | Menu map | modes, Master and Edit menus at the level of pages, diagnostics; no script can navigate it on the documents' evidence | [menu-map.md](https://wiki.jamtronix.com/proteus/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The XR's firmware runs in three emulators**: [MAME's proteusxr](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) (with sound, not yet "working"), the [MiSTer core](https://github.com/gmcnaught/emu-proteus-xr-MiSTer) and [Lemus em-digital-p1](https://lemusdev.org/em-digital-p1), each with a sound chip rebuilt from the firmware and E-mu's [patent US 5,111,727](https://patents.google.com/patent/US5111727A/en). A custom build can be tried there before any EPROM is burned | reported |
| F2 | **A 68000 at 10 MHz with a 68901 MFP** doing MIDI, buttons, timers and the volume knob; the program is two 64 KB EPROMs; a 32-voice custom sound chip plays 4 MB of 16-bit sample ROM at 39,062.5 Hz | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |
| F3 | **Two front-panel buttons held at reset open a diagnostics menu** (MFP input bits equal to `0x0C`), which holds the sound ROM tests and Initialize | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); which two buttons: Master and Edit by [Sweetwater](https://www.sweetwater.com/sweetcare/articles/reinitialize-old-proteus/) (reported) |
| F4 | **A factory debug serial port**: the XR firmware polls a 6850-style serial device at `0xD00001`/`0xD00003`; no connector for it is documented | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)) |
| F5 | SysEx header `F0 18 04 dd`, 14-bit values as two 7-bit bytes, low first, signed. Product `04` is also what the [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/midi-documented/index.md) and E-mu's SoundEngine answer | documented |
| F6 | Each sound set is 4 MB of samples plus its instrument data in the program EPROMs; sound sets are numbered 0–31 and carried inside instrument numbers, so presets move between models that share a set | documented ([operation manual](https://www.manualslib.com/manual/895817/E-Mu-Proteus.html)) |
| F7 | The XR is told apart in software: the firmware probes for RAM at `0xFF0000` and offers 384 presets if it is there, 192 if not | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |

No custom firmware for these units is known, and none is listed in [altstrument](https://altstrument.org/) or the
[awesome-music-gear-firmware list](https://github.com/Lapin/awesome-music-gear-firmware#e-mu). Related: the
[Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md), the same family's dance module, whose firmware is read in this repo.

## Sources

[sources.md](https://wiki.jamtronix.com/proteus/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
