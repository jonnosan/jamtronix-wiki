# Alesis QSR

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the QSR 64-voice expandable synthesizer module (1996, one rack unit). The family is the QS series: the QS6, QS7 and QS8 keyboards and their .1 and .2 revisions, which the QSR matches without keys or real-time controllers (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/qsr)); the earlier QuadraSynth is the line's first model |
| I3 | Firmware studied | none read. Addresses in this folder are for the QS6.1's 1.01 build as published by [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md) and are assumed, not shown, to carry over to the QSR |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1996 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/qsr), [soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)) |
| I8 | Latest official firmware | not found for the QSR; the QS SysEx has a new mix format from 2.00, so QS builds reached 2.00 (reported: [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
| I9 | Program storage | One 512 KB EPROM, a 16-bit word, on the QS7 and QS6.1 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp), [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61)); the QSR's is very probably the same (inferred) |
| I10 | Update path | An EPROM swap (inferred); no loader for owners is documented ([U1](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | H8/500 disassembly for the H8/510, and the QS6.1 emulator [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61) (reported); it boots a QS6.1 EPROM with all three Alesis chips, and [MAME's qs7](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp) is a stub |
| I12 | Hazards | Documented SysEx erases and writes Flash card sectors and replaces the user bank (reported: [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)); both CURSOR keys at power-on reset globals and edit buffers ([K1](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#K1), documented) |
| I13 | How a custom build gets in | A new EPROM in place of the program chip (inferred); undone by refitting the original; none has been made |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the reference manual's MIDI functions and chart; Alesis's QS SysEx opcodes as implemented in [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control) | [midi-documented.md](https://wiki.jamtronix.com/qsr/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/qsr/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the QS6.1's CPU, chips and memory map from an emulator project, assumed for the QSR | [hardware.md](https://wiki.jamtronix.com/qsr/hardware/index.md) |
| S4 | Boot and firmware update | the reinitialise keys and version check; EPROM program | [boot-and-firmware.md](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the PCMCIA cards and what each holds; card layout not decoded here | [file-formats.md](https://wiki.jamtronix.com/qsr/file-formats/index.md) |
| S6 | Menu map | the play, edit, Global and Store modes with their pages, from the reference manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/qsr/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A hardware-level emulator exists for the family**: [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61) runs a QS6.1 firmware EPROM on a clean-room H8/510 with the sound generator, effects and keyscan chips, and publishes the memory map, the chips' registers and the effects chip's microcode format. [peatlabs/project-q](https://github.com/peatlabs/project-q) (QEngine) emulates the QS and QSR as a player and editor | reported |
| F2 | The CPU is a Hitachi H8/510 (HD6415108) on a 20 MHz crystal, with three Alesis ASICs: the 64-voice sound generator (SG), the effects processor (FX, its program uploaded by the CPU) and the key scanner | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/alesis/qs.cpp), [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) |
| F3 | SysEx is `F0 00 00 0E 0E op …`: dumps and requests of programs, mixes, effects and globals, a direct parameter edit, a mode select, and **Flash card sector erase and write** over MIDI, which is how Alesis's Sound Bridge burns sample cards | documented (Sound Bridge, the manual); opcodes reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
| F4 | The SERIAL PORT carries the same MIDI data to a PC at 38.4 or 31.25 kbaud or to a Mac; the MIDI jacks are off while it is on | documented; reported ([peatlabs/project-q](https://github.com/peatlabs/project-q/blob/main/serial/README.md)) |
| F5 | Hold both CURSOR keys at power-on to reinitialise globals and edit buffers without touching stored programs; press both while running to see the version | documented ([QSR reference manual](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)) |
| F6 | No custom firmware is known. Neither [altstrument](https://altstrument.org/) nor [awesome-music-gear-firmware: Alesis](https://github.com/Lapin/awesome-music-gear-firmware#alesis) has a QS-series entry | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/qsr/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
