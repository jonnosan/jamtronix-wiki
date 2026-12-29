# Access Virus (A, B, C, Rack, Rack XL, Classic)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Access Music Electronics, Germany |
| I2 | Model(s) covered | the first three Virus generations: Virus A (desktop, 1997), Virus B (desktop, 1999, with a keyboard version), Virus Rack (2001, B hardware), Virus C (desktop, 2002; the kc keyboard and the Indigo share its OS), Virus Rack XL (2002, C hardware) and Virus Classic (2004, B hardware). The later Virus TI, TI2 and Snow use other chips; their firmware read is on its own page, [Access Virus TI](https://wiki.jamtronix.com/virus-ti/index.md) |
| I3 | Firmware studied | a Virus C flash dump, OS 6.6 (build `vc_650g` of 14 Dec 2009), read 29 Dec 2026: its 8051 code, the start, the bank switch and bank map, the MIDI and SysEx receiver with its commands, the OS-update receiver and the power-on tests; a Virus B 4.9 dump compared with it ([sources.md](https://wiki.jamtronix.com/virus/sources/index.md#firmware-builds-read)); the DSP program disassembled ([hardware.md](https://wiki.jamtronix.com/virus/hardware/index.md)). OS versions named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) and [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/romfile.cpp): A 2.8, B 4.9T, Rack 2.1T, C 6.5 and 6.6, Rack XL 6.5, Classic 4.9; addresses here are others' |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | Virus A 1997, B 1999, Rack 2001, C and Rack XL 2002, Classic 2004 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| I8 | Latest official firmware | A 2.8 (no date given), B 4.9T (January 2004), Classic 4.9 (March 2004), C 6.6 (December 2004), Rack XL 6.5 (November 2003): the newest builds [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp) names (reported); that none came later is not confirmed; the C 6.6 dump read here carries its own build date, 14 Dec 2009 (code) |
| I9 | Program storage | One 512 KB flash, AM29F040, holds the 8051 OS, the DSP program and presets (reported); package DIP, socket not stated; see [H3](https://wiki.jamtronix.com/virus/hardware/index.md#H3) |
| I10 | Update path | An OS file of SysEx played into MIDI In, then burnt to flash (documented); Virus A: STORE held at power-on first ([U1](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `8051:BE:16:default` for the microcontroller's fixed bank (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#ghidra-quick-start); DSP56300 for the DSP code (reported); [Gearmulator](https://github.com/dsp56300/gearmulator)'s Osirus runs the stock DSP program, with the 8051's side rewritten in C++ (reported); [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) splits the flash image (reported) |
| I12 | Hazards | Power loss while the flash is burnt (documented); an update rewrites bank 0, which holds the reset code, so no safe boot block is known ([B4](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#B4), inferred); single and multi bank dumps overwrite RAM banks ([D7](https://wiki.jamtronix.com/virus/midi-documented/index.md#D7), documented); keys held at power-on also start factory tests ([K3](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#K3); code) |
| I13 | How a custom build gets in | An update file in Access's packet format, played into MIDI In (inferred from the update format [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp) decodes); undone by playing Access's own file again, while the unit still boots (inferred); or the flash chip reprogrammed out of the unit (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Access publishes: CCs on page A, poly pressure on page B, SysEx parameter change on pages A to C, single and multi dumps and requests, bank, arrangement, global, total and controller requests, SysEx program change | [midi-documented.md](https://wiki.jamtronix.com/virus/midi-documented/index.md) |
| S2 | Undocumented MIDI | the OS update packets, decoded by [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/midiFileToRomData.cpp) and read in the Virus C's receiver; one undocumented, gated write command (`12`); the classic models lack the TI's extra pages | [midi-undocumented.md](https://wiki.jamtronix.com/virus/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, clocks, the 8051's banked flash and the DSP's memory from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools) and [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c) | [hardware.md](https://wiki.jamtronix.com/virus/hardware/index.md) |
| S4 | Boot and firmware update | the flash layout, the DSP boot stream, the update and copy procedures; the update receiver and the power-on tests from the code; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 256-byte single and the flash's preset banks; no removable media | [file-formats.md](https://wiki.jamtronix.com/virus/file-formats/index.md) |
| S6 | Menu map | top-level modes and the system pages used for dumps and updates, from Access's manuals; a script can't navigate it | [menu-map.md](https://wiki.jamtronix.com/virus/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Two processors**: an 8051-family microcontroller (SAB 80C535 on A and B, SAF 80C515 on C) runs the panel, MIDI, presets and flash; one Motorola DSP56300-family chip (56303, 56311 or 56362) makes the sound, loaded by the 8051 through its host port at every boot | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp), [dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| F2 | **Everything is in one 512 KB flash**, in sixteen 32 KB banks: 8051 code in banks 0–2, the DSP program and data from bank 3 (offset `0x18000`), flash-writing routines in bank 7, presets from bank 8 | reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)); on the Virus C 6.6 image: bank 0 fixed 8051 code, 1 tables, 2 edit-mode code, 3–7 the DSP image (its five chunks run through bank 6 to part way into bank 7), then in bank 7 the 8051's DSP-boot and flash-writing loader, 8 empty, 9–15 presets (code) |
| F3 | **The OS updates over MIDI**: a standard MIDI file of SysEx is played in, buffered and checked, and only written when STORE is pressed; a bad transfer leaves the old OS in place | documented ([Virus C manual](https://www.virus.info/download/170)); the Virus C code checks each block's checksum and bank, reports a missed or short block, refuses a copy-protected update, and asks for STORE before writing (code) |
| F4 | **The stock DSP program runs in emulation**: [Gearmulator](https://github.com/dsp56300/gearmulator)'s Osirus plug-in runs the A, B and C DSP code from an owner's flash image or update file, with a C++ model of the 8051's protocol in place of the 8051 code | reported ([The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)) |
| F5 | **A Virus can send its own OS to another**: STORE held at power-on, then a key sequence, plays the OS out of MIDI Out into a second unit | documented ([Virus C manual](https://www.virus.info/download/170)) |
| F6 | No custom firmware for these models is known; [altstrument](https://altstrument.org/) and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) have no Access entry | reported (both lists, 28 Dec 2026) |
| F7 | **Factory tests at power-on**: the Virus C's start-up code tests for fourteen different keys held at switch-on, among them the documented STORE and LFO 1 SHAPE; others start the update screen and factory tests: a knob test, a key test and edit-mode and key-table tests | code; documented (the two) |
| F8 | The dump read is OS 6.6, as its own display text says, built 14 Dec 2009 with the tag `vc_650g`; MAME dates its 6.6 to December 2004. A Virus B 4.9 dump has the same SysEx command set at other addresses, though 56% of its bytes differ A Virus C 5.5 dump (`Vc_500S`, 17 Feb 2003) matches 6.6 byte for byte in banks 8 to 15 and differs in banks 0 to 7, the 8051 OS and the DSP engine. | code |

Relatives: the [Novation A-Station](https://wiki.jamtronix.com/a-station/index.md) also pairs a microcontroller with a DSP56300-family chip; the [Nord Rack 2](https://wiki.jamtronix.com/nord-rack-2/index.md) and [Microwave II](https://wiki.jamtronix.com/microwave/index.md) run on the same DSP family under a 68331.

## Sources

[sources.md](https://wiki.jamtronix.com/virus/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
