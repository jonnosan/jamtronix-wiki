# Akai XE8

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Electric Co.) |
| I2 | Model(s) covered | the **XE8 MIDI Drum Expander** (1988), a 1U, 8-voice, 16-bit sample player with 16 sounds in 1 MB of ROM, two slots for 1 MB sound cards, 32 programs, a mix output and eight individual outputs. Its likely sibling is the XR10 drum machine (1990 in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp)), whose board MAME describes (inferred: same maker, voice count and ROM size) |
| I3 | Firmware studied | none read; no version number found in any source |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1988: reviewed Dec 1988 at £499 (reported: [Sound On Sound](https://www.muzines.co.uk/articles/akai-xe8-drum-box/4029)); reviewed again Apr 1989 at £499 with two cards (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; no service manual or board photo was found ([Q1](https://wiki.jamtronix.com/xe8/boot-and-firmware/index.md#Q1)); the XR10's program is 32 KB in its CPU's space ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp), reported) |
| I10 | Update path | not known; Akai documents no update ([U1](https://wiki.jamtronix.com/xe8/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | not known; the CPU is not identified. If the board matches the XR10's, the third-party Ghidra processor module [aleph-void/AV-Ghidra-SLEIGH-NEC-uPD78xx](https://github.com/aleph-void/AV-Ghidra-SLEIGH-NEC-uPD78xx) (reported) or [MAME's µPD7810 disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/upd7810/upd7810_dasm.cpp), and [MAME's xr10](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp), are the start (inferred) |
| I12 | Hazards | copying a program overwrites the destination at once (documented); memory protect, on from the factory, must be off to edit; a new lithium battery loses the memory ([M2](https://wiki.jamtronix.com/xe8/file-formats/index.md#M2)) |
| I13 | How a custom build gets in | not known; open the unit and identify the program chip first ([Q1](https://wiki.jamtronix.com/xe8/boot-and-firmware/index.md#Q1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the chart (Akai ID `47`, XE8 ID `4A`), notes, program change 1–32, modes; the SysEx data format was never published in the manual | [midi-documented.md](https://wiki.jamtronix.com/xe8/midi-documented/index.md) |
| S2 | Undocumented MIDI | the whole SysEx format is unpublished; nothing decoded | [midi-undocumented.md](https://wiki.jamtronix.com/xe8/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications from the manual; no chip identified; the XR10's chips as a lead | [hardware.md](https://wiki.jamtronix.com/xe8/hardware/index.md) |
| S4 | Boot and firmware update | power-on display only; no update path, no power-on keys documented | [boot-and-firmware.md](https://wiki.jamtronix.com/xe8/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery-backed program memory and ROM cards; nothing decoded | [file-formats.md](https://wiki.jamtronix.com/xe8/file-formats/index.md) |
| S6 | Menu map | complete at the level of the 11-position PLAY/EDIT SELECT switch and its three parameters each, from the manual; nothing a script can press | [menu-map.md](https://wiki.jamtronix.com/xe8/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The SysEx format was never published**: the manual's Utility page sends the program memory out of MIDI OUT and tells owners to ask Akai's sales department for the content; the chart gives only Akai's ID `47` and the XE8's `4A`. A reviewer found plain program dumps with no editing messages | documented ([operator's manual](https://www.manualslib.com/manual/999905/Akai-Xe8.html)); reported ([Music Technology](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58)) |
| F2 | The panel is a rotary PLAY/EDIT SELECT switch of 11 positions, a three-way P-SEL parameter key, and two 2-digit LED displays; every setting is a position, a parameter and a value | documented |
| F3 | 16-bit linear samples at 32 or 44 kHz; 8 notes at once, up to 8 sounds layered on one note; 16 sounds per program from the internal ROM and two card slots (front EXT1, rear EXT2), up to 3 MB in all | documented |
| F4 | Each sound goes to one of eight mono individual outputs, by free or fixed assignment; two sounds on one output cut each other off; the free assigner picks the output whose sound is quietest | documented |
| F5 | The XR10 (1990 in MAME), with the same 8-voice, 1 MB, 16-bit sample engine, runs a µPD78C10 with two TMP82C37 DMA controllers and the TMW4007 and TMW4008 gate arrays; the XE8 may share it | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/xr10.cpp)); the link to the XE8 inferred |
| F6 | No custom firmware or emulator is known; the XE8 is not on [altstrument](https://altstrument.org/) or under [awesome-music-gear-firmware: Akai](https://github.com/Lapin/awesome-music-gear-firmware#akai), whose entries are MPCs (checked 28 Dec 2026) | reported |

Related: [MPC60](https://wiki.jamtronix.com/mpc60/index.md) and [S900](https://wiki.jamtronix.com/s900/index.md), Akai's other 1980s sample players in this repo.

## Sources

[sources.md](https://wiki.jamtronix.com/xe8/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
