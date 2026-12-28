# Lexicon JamMan

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Lexicon Inc., Bedford, Massachusetts |
| I2 | Model(s) covered | the **JamMan** (1993–97), a 1U tap-tempo echo, sampler and looper with MIDI clock. Software by Bob Sellon, from Gary Hall's looping modifications of the PCM-42 (reported: [Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html), [Wikipedia](https://en.wikipedia.org/wiki/Lexicon_JamMan)). Not the later DigiTech JamMan pedals, which share only the name |
| I3 | Firmware studied | none read; no version number of the program ROM was found in any source. No address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | reviewed December 1993 (reported: [Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/jam-today/10812)); introduced January 1994, discontinued January 1997 (reported: [Looper's Delight](https://loopersdelight.com/tools/jamman/jamman.html)) |
| I8 | Latest official firmware | not found: no Lexicon update is recorded; a third-party ROM from Stec was planned in 1997, its release unconfirmed ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html), reported) |
| I9 | Program storage | A program ROM run by a Z80 (reported); its size, part and socket not found ([V1](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md#V1)) |
| I10 | Update path | None from Lexicon (inferred); a new program ROM is the only route, and no loader is documented ([U1](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Z80 disassembly (Ghidra, MAME unidasm) for the host (inferred); the Lexichip's microcode has no known tool or emulator ([H2](https://wiki.jamtronix.com/jamman/hardware/index.md#H2)) |
| I12 | Hazards | No nonvolatile memory, so nothing to brick (reported); the ZIP DRAMs and ROM are static-sensitive ([U3](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md#U3)) |
| I13 | How a custom build gets in | A replacement program ROM (inferred); Bob Sellon planned one with a jumper that doubles the ROM space ([U2](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md#U2), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Lexicon documents: 20 program changes for the panel functions, MIDI clock in and out, a temporary channel change | [midi-documented.md](https://wiki.jamtronix.com/jamman/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no SysEx at all by the chart | [midi-undocumented.md](https://wiki.jamtronix.com/jamman/midi-undocumented/index.md) |
| S3 | Hardware and memory map | a Z80 host, a Lexichip DSP with writable control store, four ZIP DRAMs (U20–U23), from the service manual's diagnostics as owners copied them; no memory map | [hardware.md](https://wiki.jamtronix.com/jamman/hardware/index.md) |
| S4 | Boot and firmware update | a **diagnostics menu at power-on** (RESET/BYPASS + FUNCTION) with 16 tests and tools; no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | none: nothing is kept at power-off | [file-formats.md](https://wiki.jamtronix.com/jamman/file-formats/index.md) |
| S6 | Menu map | complete: three modes on one knob and the diagnostics menu; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/jamman/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Holding RESET/BYPASS and FUNCTION at power-on opens a diagnostics menu** ("d"): the MODE knob picks one of 16 items, among them ROM, SRAM, WCS, interrupt and DRAM tests, a burn-in loop, an audio test, a MIDI loop-back test, a MIDI troubleshooting tool, a sine generator, an error log and the MIDI channel setting (item 15); item 9 returns to normal play | documented (item 15 and 9: the owner's manual); reported (the rest: [Looper's Delight, from the service manual](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| F2 | The host is a **Z80**; it reaches the audio DRAM through four registers in the **Lexichip**, which runs a microcode program of its own for the DRAM test | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)) |
| F3 | Audio memory is four socketed ZIP DRAMs; four 1 M × 4 parts raise the time from 8 to 32 s; the diagnostics detect 256 K or 1 M parts. At 31.25 kHz and 16 bits, 32 s is 2 MB | documented (upgrade); reported (detection); inferred (arithmetic) |
| F4 | Every panel function is a **program change 1–20 on channel 1**; the meaning of each depends on the mode, and 20 mutes and restarts the loop together with a drum machine | documented |
| F5 | The unit keeps nothing at power-off: the channel set in diagnostics goes back to 1 at the next power-on | documented; reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html)) |
| F6 | No custom firmware or emulator is known; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026). The author's 1997 plan for a new ROM (multiple loops, undo, MIDI learn, SysEx, an EEPROM for settings) is the nearest thing | reported ([Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_upgrade.html)) |

## Sources

[sources.md](https://wiki.jamtronix.com/jamman/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
