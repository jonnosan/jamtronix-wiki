# Lexicon 300 (M300)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Lexicon Inc., Bedford, Massachusetts (documented: the [V3.0 owner's manual](https://archive.org/details/Lexicon_300_V3.0_owners_manual)) |
| I2 | Model(s) covered | the **Lexicon 300 Digital Effects System**, which Lexicon calls the Model 300 and which the firmware collection files as the M300: a 2U stereo reverb and effects processor with two DSP engines (Machine A and B), AES/EBU, S/PDIF and optical digital I/O, a time code reader and Dynamic MIDI (documented). The **300L** is the same unit run from a LARC remote on its COMM port (documented: the [300L owner's manual](https://freeverb3-vst.sourceforge.io/doc/Lexicon/lex300L-om.pdf)). Not the 2006 MX300 |
| I3 | Firmware studied | main program 3.00, from ROMs U23 and U22 joined end to end: `Lexicon M300 Firmware [see note].zip` in the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) ([B1](https://wiki.jamtronix.com/m300/sources/index.md#firmware-builds-read)); 3.5L and the front-panel images were identified, not disassembled (code) |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | not found in the documents read; the V3.0 owner's manual, part 070-09678 rev 2, carries a 1997 copyright (documented) |
| I8 | Latest official firmware | 3.5, with 3.5L for LARC operation (reported: the collection's note); the newest manual read is for 3.0 (documented) |
| I9 | Program storage | ROMs at U23 and U22, 128 KB each, one after the other on the 68008's 8-bit bus, not interleaved (code); a separate front-panel controller, an 8051 with a 16 KB ROM (code); see [V1](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md#V1) |
| I10 | Update path | A ROM change, which for 3.5 also needs a custom GAL chip (reported: the collection's note); the image has no MIDI loader (code); Lexicon sold upgrade kits, now gone ([U1](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's own 68000 language and our labels (code: [Ghidra quick start](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md#ghidra-quick-start)); 3.00 is a debug build with source file names and a `DEBUG>` monitor; no public tool for the DSP engines |
| I12 | Hazards | Purge Tools' FACTORY erases every register, table and event list (documented, [TC1](https://wiki.jamtronix.com/m300/menu-map/index.md#TC1)); a 3.5 ROM set without its GAL does not complete the upgrade (reported) |
| I13 | How a custom build gets in | New ROMs at U22 and U23 (inferred); keep the originals and the GAL; the DSP programs are loaded by the host, so new effects can ride in the same ROMs ([U3](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md#U3)) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's channels, program-change modes and map table, Dynamic MIDI patch sources, automation by SysEx or NRPN, dumps and the chart; the SysEx bytes are in a separate Lexicon document, "Model 300 MIDI Implementation Details", not read | [midi-documented.md](https://wiki.jamtronix.com/m300/midi-documented/index.md) |
| S2 | Undocumented MIDI | the receiver also takes universal SysEx, `F0 7E` and `F0 7F`, which the chart doesn't list (code); no key or display message found | [midi-undocumented.md](https://wiki.jamtronix.com/m300/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, converters, sample rates and the audio block diagram from the manual; a 68008 host, an 8051 front-panel controller and two proprietary DSP engines loaded by the host (code); the memory map in part | [hardware.md](https://wiki.jamtronix.com/m300/hardware/index.md) |
| S4 | Boot and firmware update | public images of 3.00, 3.5L and the front panel; the upgrade's GAL; no power-on keys documented; **a `DEBUG>` serial monitor in 3.00** (code); a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 100 setup and 100 effect presets, 50 + 50 registers, a 50-event list; dumps not decoded | [file-formats.md](https://wiki.jamtronix.com/m300/file-formats/index.md) |
| S6 | Menu map | the six modes and Control mode's nine pages from the manual; algorithm pages summarised; nothing watched on a unit | [menu-map.md](https://wiki.jamtronix.com/m300/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The firmware is public**: main program 3.00 and 3.5L (two 128 KB ROMs each) and front-panel controller 1.00 and 2.01, in the Internet Archive's [firmware collection](https://archive.org/details/vintage-synth-firmware-collection) | reported |
| F2 | **3.5 needs a custom GAL as well as new ROMs**, by the collection's note; 3.5L switches a 3.5 unit to LARC operation | reported |
| F3 | **Two proprietary DSP engines** that run as one (Single setups) or as two (Dual Mono, Cascade), with 64× delta-sigma A/Ds and 8× oversampled D/As at 48 or 44.1 kHz | documented |
| F4 | **Every parameter can be sent and received as SysEx or as NRPNs** (CC 98/99 with data increment and decrement), and one 300 can drive any number of others; the bytes are in a separate Lexicon document not read here | documented |
| F5 | **A DE-9 COMM port** is reserved on the 300 and carries the LARC on the 300L | documented |
| F6 | **The host is a Motorola 68008 and 3.00 is a debug build**: source file names, named routines, a task kernel and an on-board `DEBUG>` monitor with breakpoints, download and reboot commands; which port it uses is not known | code; inferred (the 68008, from the 8-bit ROM layout and 20-bit addresses) |
| F7 | **The DSP engines' programs come from the host ROMs**: a loader in U22 downloads each algorithm's program and coefficients to the engines through a command register, so new algorithms are new data in the ROMs, once the engines' format is known | code |
| F8 | **The SysEx receiver takes `F0 06` (Lexicon) and the universal `F0 7E` and `F0 7F`**; the last two are not in the chart, and `F0 7F` probably serves MIDI time code | code; inferred (the use) |
| F9 | No custom firmware or emulator is known, and MAME has no driver; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |

Related: [PCM 80](https://wiki.jamtronix.com/pcm80/index.md) and [LXP-15](https://wiki.jamtronix.com/lxp-15/index.md), Lexicon neighbours with Dynamic MIDI; Lexicon's SysEx ID is
`06` ([midi.org](https://midi.org/sysexidtable)).

## Sources

[sources.md](https://wiki.jamtronix.com/m300/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
