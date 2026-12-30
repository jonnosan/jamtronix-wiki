# Roland JV-880 and JV-1080

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the **JV-880** (1992, 1U rack: the JV-80's sound engine) and the **JV-1080** (1994, 2U rack, 64 voices, four expansion slots), with their SR-JV80 wave expansion boards, PCM cards and DATA cards. The JV-2080, XP-50 and JV-1010 are later relatives, named where others' work on them applies |
| I3 | Firmware studied | **JV-1080 1.02**: the 1 MB program ROM (internal name NU-10B, dated 1994/09/12 in its text), read; the SH-1's internal 64 KB ROM was not in the dump (code). The JV-880's 1.01 is read in its own folder, [jv-880](https://wiki.jamtronix.com/jv-880/index.md); JV-880 versions 1.00 and 1.01 named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp). JV-1080 addresses here are CPU addresses for 1.02 ([J1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J1)); JV-880 addresses are [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)'s |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | JV-880 1992 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp); documented: the owner's manual is dated 1992); JV-1080 1994 (documented: service notes of October 1994; reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_JV-1080)) |
| I8 | Latest official firmware | not found; JV-880 1.01 is the newest build [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) names (reported); for the JV-1080, 1.02 is the build read here (code), and whether a later one exists is not known; Roland's support pages offer no update for either |
| I9 | Program storage | Split between mask ROM inside the CPU and an external program ROM in a socket (documented); JV-880: H8/532 with 32 KB inside and a 256 KB ROM at IC17 in a socket; JV-1080: SH-1 with 64 KB inside and 1 MB as a mask ROM or two 4 Mbit EPROMs, in sockets ([V1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#V1)–[V4](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#V4)) |
| I10 | Update path | Chip swap: the CPU and the program ROM are replaced together (documented); Roland's service parts include programmed and blank EPROMs; no loader over MIDI or card ([U1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in SuperH, language `SuperH:BE:32:SH-1`, for the JV-1080 (code; [J1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J1)–[J6](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J6)); an H8/500 module for the JV-880 (its own folder); [Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) runs the JV-880's firmware, [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md) the JV-1080's (reported); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp) has a JV-880 skeleton with no sound |
| I12 | Hazards | The JV-1080's test mode wipes user memory on entry and on exit (documented); it initialises internal memory and then loads the factory data; the JV-880's does so only in its test 10; a CPU and program ROM from different versions fail ("ROM Combination Error" on the JV-1080); DT1 SysEx writes any user patch at once (documented) |
| I13 | How a custom build gets in | New EPROMs in the program ROM socket, with a CPU whose internal ROM matches (inferred); undone by refitting the old chips (inferred); the internal part can't be rewritten, so a new build must live with it ([U2](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#U2)); on the JV-1080 the reset and start-up code are in that internal part, which the 1.02 dump lacks (code); untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for both: Roland's address-mapped SysEx (RQ1, DT1, model IDs `46` and `6A`), the base address tables, channel messages and GM mode | [midi-documented.md](https://wiki.jamtronix.com/jv-1080/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found in the JV-1080's 1.02 receive code; no screen read or key press; the JV-880's in [its own folder](https://wiki.jamtronix.com/jv-880/midi-undocumented/index.md) | [midi-undocumented.md](https://wiki.jamtronix.com/jv-1080/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and ICs from Roland's service notes; the JV-880 memory map from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp); the JV-1080's chips and sizes from the service notes and [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md), and a partial memory map from the 1.02 code | [hardware.md](https://wiki.jamtronix.com/jv-1080/hardware/index.md) |
| S4 | Boot and firmware update | both test modes and how they are entered, the version display, the CPU and ROM pairing; the JV-1080's program placement, test-mode code and a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | what each memory holds; the SR-JV80 board format as reported by [PythonBlue/SRJV](https://github.com/PythonBlue/SRJV) | [file-formats.md](https://wiki.jamtronix.com/jv-1080/file-formats/index.md) |
| S6 | Menu map | the modes and the Utility functions of both, from the owner's manuals; no key-press message, but SysEx reaches every parameter | [menu-map.md](https://wiki.jamtronix.com/jv-1080/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Both run in emulation on their own firmware**: the JV-880 in [Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) (JV-880 support by giulioz) and the plug-ins built on it ([giulioz/jv880_juce](https://github.com/giulioz/jv880_juce), [giulioz/mini-jv880](https://github.com/giulioz/mini-jv880)); the JV-1080, JV-2080 and XV-3080 in The Usual Suspects' [88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md) (GM mode only, no panel) | reported |
| F2 | **The JV-1080's CPU is an SH-1** (HD6437034, or the one-time-programmable HD6477034) beside Roland's XP sound chip (MBCS30109); the JV-880 has an **H8/532** (HD6435328) with the GP4 chip (TC6116) | documented (service notes); reported ([88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| F3 | **Part of each program is inside the CPU's mask ROM**, so Roland's service notes replace the CPU and the program ROM together for a revision; the JV-1080's test mode checks that the two match | documented |
| F4 | **Hidden test modes**: JV-880, EDIT + COMPARE held at power-on (11 tests, the ROM version and date); JV-1080, SHIFT + ENTER for ROM Play, then the VALUE knob pressed with two buttons held (6 tests, the version) | documented (service notes) |
| F5 | Every parameter and memory is reachable by Roland's address-mapped SysEx: model `46` (JV-880), `6A` (JV-1080), device ID = unit number − 1 | documented |
| F6 | The expansion boards are plain parallel ROMs: an 8-bit data bus and 20 address lines, cloned in flash by [tadas-s/roland-expansion-clone](https://github.com/tadas-s/roland-expansion-clone), with custom contents built by [PythonBlue/SRJV](https://github.com/PythonBlue/SRJV) | reported |
| F7 | No custom firmware for either is known. The nearest is [yonie/jv-1010-mods](https://github.com/yonie/jv-1010-mods) for the later JV-1010, which patches Roland's MIDI-file update ([altstrument: JV-1010](https://altstrument.org/devices/roland-jv-1010/)); the JV-1080 and JV-880 have no such update route | reported; the last clause inferred |
| F8 | **The JV-1080's 1.02 program maps at `0x0A000000`**: the 1 MB image begins with a table of four-byte addresses that land on SH-1 function starts inside it; its reset and start-up code are in the CPU's internal ROM, which the dump lacks ([J1](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#J1)) | code |
| F9 | **The JV-1080's test mode is in the program ROM**: its menu text and an initialise routine that shows a test-mode variant when a flag in battery RAM (`0x0901ED5C`) is set; entered from ROM Play as the service notes say ([K2](https://wiki.jamtronix.com/jv-1080/boot-and-firmware/index.md#K2)) | code; documented (entry) |
| F10 | **No remote panel on the JV-1080**: the 1.02 receive code takes Roland's documented RQ1/DT1 and channel messages, and no message reads the screen or presses a key | code |

## Sources

[sources.md](https://wiki.jamtronix.com/jv-1080/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
