# E-mu Procussion

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the **Procussion** (Pro/Cussion, "Maximum Percussion Module", 1991), a 1U percussion module with 4 MB of samples from the Emulator III library, 32 voices, 128 kits (64 user) of up to 24 zones each (documented: [operation manual](https://manualshive.com/en/manual/emu/procussion/2405024), p.5). It is taken to share the [Proteus](https://wiki.jamtronix.com/proteus/index.md)'s board pattern (inferred): [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) defines its set on the Proteus/1 XR's machine (not working), and its SysEx is the Proteus's shape with product byte `06` |
| I3 | Firmware studied | none read. 1.01, two 64 KB program EPROMs, named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp); addresses here are MAME's for the Proteus/1 XR machine it shares |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1991 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp); reviewed July 1991 by [Sound On Sound](https://www.muzines.co.uk/articles/emu-procussion/7460)) |
| I8 | Latest official firmware | not found; 1.01 is the only version named ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp), reported) |
| I9 | Program storage | two 64 KB EPROMs, even and odd bytes, 128 KB (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)); socketed is inferred from the [Proteus](https://wiki.jamtronix.com/proteus/boot-and-firmware/index.md) |
| I10 | Update path | EPROM swap only (inferred); no loader or update message is documented ([U1](https://wiki.jamtronix.com/procussion/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's 68000 (reported: MC68000); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) has a procuss set on the XR machine (marked not working, no sound: the sound ROMs are undumped and the front-panel keys are not hooked up); [Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/proteus) runs the Proteus/1 XR's own 2.30 firmware with a working panel (no Procussion machine); [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md) for the family's board; the [Proteus](https://wiki.jamtronix.com/proteus/index.md) folder for the family's chips |
| I12 | Hazards | a received kit dump replaces that kit at once (documented: [X2](https://wiki.jamtronix.com/procussion/midi-documented/index.md#X2)); program map and master data likewise; Save Kit overwrites the destination ([K1](https://wiki.jamtronix.com/procussion/menu-map/index.md#K1)) |
| I13 | How a custom build gets in | a new pair of EPROMs (inferred); undone by refitting the old pair ([U2](https://wiki.jamtronix.com/procussion/boot-and-firmware/index.md#U2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the manual: channel messages, the SysEx commands `00`–`0D` (kits, parameters, zone maps, program map, master settings, configuration, name lists), the parameter-number encoding and every parameter | [midi-documented.md](https://wiki.jamtronix.com/procussion/midi-documented/index.md) |
| S2 | Undocumented MIDI | leads only: the Proteus family's front-panel messages, and commands past `0D` | [midi-undocumented.md](https://wiki.jamtronix.com/procussion/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the Proteus/1 XR machine as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) models the Procussion on it; the manual's outputs and specifications | [hardware.md](https://wiki.jamtronix.com/procussion/hardware/index.md) |
| S4 | Boot and firmware update | one version; EPROM swaps; the Proteus's diagnostics keys as a lead | [boot-and-firmware.md](https://wiki.jamtronix.com/procussion/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | no removable media; the kit, master settings, zone map and program map layouts as the manual gives them | [file-formats.md](https://wiki.jamtronix.com/procussion/file-formats/index.md) |
| S6 | Menu map | the Master and Edit menus at the level of their functions; **Remote Edit** lets MIDI notes 0–5 press the panel's keys, but nothing reads the display | [menu-map.md](https://wiki.jamtronix.com/procussion/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Remote Edit: MIDI notes press the panel**. With Remote Edit on in the Master menu, notes 0–5 play the current zone, toggle MASTER, toggle EDIT, move the cursor, increment and decrement, so a pad kit, or a script, can work every control but ENTER and VOLUME | documented ([operation manual](https://manualshive.com/en/manual/emu/procussion/2405024?page=29)) |
| F2 | **A Configuration request (`0A`) returns the version and revision string**, the kit and stack counts and each sound set's ID and instrument count (`0B`); a List request (`0C`) returns every kit, stack or instrument name as 13-byte strings (`0D`) | documented |
| F3 | Header `F0 18 06 dd`: the [Proteus](https://wiki.jamtronix.com/proteus/midi-documented/index.md)'s frame with product byte `06`; 14-bit values as two 7-bit bytes, low first, signed. The parameter number carries its type in its top two bits: kit, zone (with zone number), stack/layer (stack and layer), master (with channel) | documented |
| F4 | [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp) models it as the Proteus/1 XR's machine: MC68000 at 10 MHz with an MC68901 MFP for MIDI and timers, a 2×16 LCD, the E-mu Proteus sound chip; the set is marked not working, with no sound until the sound ROMs are dumped | reported |
| F5 | The XR machine has a factory debug serial port, a 6850 ACIA at `0xD00001` (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)), which the Proteus/1 XR firmware polls (reported: [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)); whether the Procussion's does is unknown | reported; for this unit an open question |
| F6 | A sound set is 4 MB of samples plus instrument data in the program ROMs; the unit can hold two, and instrument numbers carry the set in bits 9–11 | documented |
| F7 | No custom firmware is known; there is no Procussion entry on [altstrument](https://altstrument.org/) or under [awesome-music-gear-firmware: E-mu](https://github.com/Lapin/awesome-music-gear-firmware#e-mu) (checked 28 Dec 2026) | reported |

Related: [Proteus](https://wiki.jamtronix.com/proteus/index.md) (same board family and SysEx), [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/index.md) (a later E-mu module of the
same line, whose firmware is read in this repo).

## Sources

[sources.md](https://wiki.jamtronix.com/procussion/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
