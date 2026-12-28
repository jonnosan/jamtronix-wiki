# Sony DPS-V55 and DPS-V77

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Sony Corporation |
| I2 | Model(s) covered | the **DPS-V55** and **DPS-V55M** (1998), a 2U four-channel multi-effects processor; the two differ only in their power supply (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)). Its elder sibling the **DPS-V77** (1996), the stereo flagship with digital I/O and the same 52-bit effects engine (reported: [Sound On Sound, Jan 1999](https://www.soundonsound.com/reviews/sony-dps-v55m)), is covered from its documents. Not the earlier half-rack DPS-R7, D7, M7 and F7 |
| I3 | Firmware studied | none read. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp) names a DPS-V55 build **1.02** (a 128 KB EPROM at IC704); the V55M manual's MIDI chart is dated 1 Mar 1998, the V77's 21 Aug 1995. Addresses here are MAME's |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | DPS-V77: reviewed September 1996 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/sony-dpsv77)); DPS-V55: 1998 by its EPROM label (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)), reviewed January 1999 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/sony-dps-v55m)) |
| I8 | Latest official firmware | not found; 1.02 is the only DPS-V55 build named (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| I9 | Program storage | One 128 KB EPROM (MX 27C1000) on a Fujitsu MB90641A (reported); socket not stated ([V1](https://wiki.jamtronix.com/dps-v55/boot-and-firmware/index.md#V1)) |
| I10 | Update path | An EPROM swap (inferred); Sony published no update or loader ([U1](https://wiki.jamtronix.com/dps-v55/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | [mehmooda/F2MC-16LX](https://github.com/mehmooda/F2MC-16LX) for Ghidra; [MAME's DPS-V55 skeleton](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp) (reported); it runs no sound and the CXD2707 DSP is not emulated ([T1](https://wiki.jamtronix.com/dps-v55/sources/index.md#tools)) |
| I12 | Hazards | SAVE + SYSTEM at power-on rewrites all user memory and settings (documented); a weak cell loses the 200 user programs ([K1](https://wiki.jamtronix.com/dps-v55/boot-and-firmware/index.md#K1), [B2](https://wiki.jamtronix.com/dps-v55/boot-and-firmware/index.md#B2)) |
| I13 | How a custom build gets in | A new 27C1000-size EPROM at IC704 (inferred); keep the original to undo it ([U2](https://wiki.jamtronix.com/dps-v55/boot-and-firmware/index.md#U2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the System menu, the program table, bulk transfers and the controller rows of both charts; the separate MIDI guide with SysEx bytes was not found | [midi-documented.md](https://wiki.jamtronix.com/dps-v55/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/dps-v55/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the DPS-V55's CPU, EPROM, battery SRAM, LCD wiring and its CPU addresses, from MAME; the V77's from documents only | [hardware.md](https://wiki.jamtronix.com/dps-v55/hardware/index.md) |
| S4 | Boot and firmware update | a factory-reset key and the battery and RAM messages; no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/dps-v55/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery SRAM and MIDI bulk transfers; layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dps-v55/file-formats/index.md) |
| S6 | Menu map | complete for the DPS-V55's panel, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/dps-v55/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The DPS-V55 runs on a **Fujitsu MB90641A** (F²MC-16L family) with a 4 MHz crystal, from a **128 KB EPROM** at the top of its 16 MB space (`FE0000`–`FFFFFF`) and **32 KB of battery SRAM** at `FC0000`; the effects run on a **Sony CXD2707** with a 49.152 MHz crystal | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| F2 | The LCD is an HD44780-type controller on the CPU's port 1, with E, R/W and RS on port 5 bits 3, 2 and 1; 16 of its 20 character cells are visible on two lines | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp)) |
| F3 | Tools exist for the CPU: a Ghidra processor module ([mehmooda/F2MC-16LX](https://github.com/mehmooda/F2MC-16LX)), MAME's F²MC-16 core with this very part, and the MAME skeleton for the unit | reported |
| F4 | **SAVE + SYSTEM held at power-on** restores the factory memory ("All Initialize!!") | documented |
| F5 | MIDI controller 7 sets the master level and controller 4 acts as the TAP key, in play mode only; bulk transfers send the system settings or any range of user programs 201–400 | documented |
| F6 | No custom firmware is known; the units are not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/dps-v55/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
