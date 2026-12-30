# Alesis QSR

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the QSR 64-voice expandable synthesizer module (1996, one rack unit). The family is the QS series: the QS6, QS7 and QS8 keyboards and their .1 and .2 revisions, which the QSR matches without keys or real-time controllers (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/qsr)); the earlier QuadraSynth is the line's first model |
| I3 | Firmware studied | QSR 1.02 (April 22, 1997), read here from an EPROM dump after undoing its byte swap; addresses in this folder are for that build. Where a row cites the QS6.1 1.01 (from [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61/blob/main/docs/HARDWARE.md)) it says so |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1996 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/alesis/qsr), [soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)) |
| I8 | Latest official firmware | not found for the QSR; the QS SysEx has a new mix format from 2.00, so QS builds reached 2.00 (reported: [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
| I9 | Program storage | One 512 KB EPROM, run in place from address 0 (code); the dump's 16-bit words are byte-swapped against the CPU's order ([J1](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#J1), code) |
| I10 | Update path | An EPROM swap (code); the 1.02 code has no OS loader over MIDI or card, only the documented Flash-card sector messages ([U1](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra with an H8/500 module, language `H8:BE:16:H8520Max`, on the de-swapped image ([J2](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#J2), code); the QS6.1 emulator [alanmarcero/OpenAM-QS61](https://github.com/alanmarcero/OpenAM-QS61) (reported) |
| I12 | Hazards | Documented SysEx erases and writes Flash card sectors and replaces the user bank (reported: [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)); both CURSOR keys at power-on reset globals and edit buffers ([K1](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md#K1), documented) |
| I13 | How a custom build gets in | A new EPROM in place of the program chip (inferred); undone by refitting the original; none has been made |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the reference manual's MIDI functions and chart; Alesis's QS SysEx opcodes as implemented in [jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control) | [midi-documented.md](https://wiki.jamtronix.com/qsr/midi-documented/index.md) |
| S2 | Undocumented MIDI | one message: the 1.02 code holds a template for opcode `17`, outside the 1997 specification's `00`–`15`; when it is sent is not traced | [midi-undocumented.md](https://wiki.jamtronix.com/qsr/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the QS6.1's CPU, chips and memory map from an emulator project, assumed for the QSR | [hardware.md](https://wiki.jamtronix.com/qsr/hardware/index.md) |
| S4 | Boot and firmware update | the 1.02 image (byte-swapped dump), reset `0001F4`, the service manual's self-test keys and the ten tests in the code; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/qsr/boot-and-firmware/index.md) |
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
| F7 | **The program EPROM's dump is byte-swapped**: each 16-bit word is stored low byte first against the H8/510's big-endian order. Swapping each byte pair gives clean text ("QSR  V1.02      April 22, 1997" at `0x9ECA`) and a vector table whose reset entry is `0001F4` | code |
| F8 | **A self-test mode**: holding MIDI CH ← and → opens a ten-test menu (EPROM, SRAM, MIDI I/O, PC I/O, F/X DRAM, sound ROM, switches, encoder/LED, display, audio), chosen with the Cursor keys and STORE; the menu text is at `0x1A5AA` in 1.02 | documented ([QS service manual](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/Alesis%20QS%20Service%20Manual.pdf) 3.13); code |
| F9 | The 1.02 code holds SysEx templates for the dump header (`0xE35E`), the Flash ACK and NACK (`0xEB59`, `0xEB60`) and an opcode `17` not in the 1997 specification (`0xE7DE`); no message that reads the screen or presses keys was found, only the documented parameter edit (`10`) | code; documented ([Alesis QS SysEx specification](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/synthzoneftp-dump/QS8/Alesis-QS678R.txt)) |

## Sources

[sources.md](https://wiki.jamtronix.com/qsr/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
