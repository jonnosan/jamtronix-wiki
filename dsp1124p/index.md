# Behringer Feedback Destroyer Pro DSP1124P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer Spezielle Studiotechnik GmbH, Willich, Germany (now Music Tribe) (documented: the [user's manual](https://archive.org/details/manualzilla-id-5948861)) |
| I2 | Model(s) covered | the **Feedback Destroyer Pro DSP1124P**, a 1U two-channel automatic feedback suppressor and 2 × 12-band parametric EQ with 10 presets and MIDI (documented). It is the 24-bit-converter successor of the [DSP1100P](https://wiki.jamtronix.com/dsp1100p/index.md), whose MIDI controller table it repeats number for number (documented); inside it is the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md)'s platform, an 8051-family controller loading a TI TMS57002 DSP from the same kind of scrambled EPROM (code). Behringer's product page calls it a 24-bit dual-engine feedback suppressor and lists it as legacy (documented: [behringer.com](https://www.behringer.com/en/products/0822-AAB)) |
| I3 | Firmware studied | version **1.4**, the 32 KB image `DSP1124_V14_27C256.BIN` from the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) ([B1](https://wiki.jamtronix.com/dsp1124p/sources/index.md#firmware-builds-read)), read in full once data bits 3 and 4 are swapped back, and its DSP programs disassembled (code). All addresses in this folder are for that build, unscrambled |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2001: the user's manual is version 1.0 of February 2001 and the specification sheet version 1.0 of June 2001 (documented) |
| I8 | Latest official firmware | 1.4, by the collection's file name (reported); Behringer names no version and its product page offers no file (documented, 29 Dec 2026) |
| I9 | Program storage | A 32 KB EPROM with data bits 3 and 4 swapped on the board, as on the DSP1000P (code); whether it is socketed is not known; presets in a 1 KB I²C EEPROM ([V1](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#V1), [P4](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#P4)) |
| I10 | Update path | None: the program runs only from the EPROM and nothing writes it (code); the manual's "software-upgradeable" can only mean a new chip ([U1](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra's 8051 setting, once data bits 3 and 4 are swapped back (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#ghidra-quick-start); [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) for the DSP programs; the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md#I11)'s tools apply unchanged |
| I12 | Hazards | Store enable lets CC 18 overwrite presets (documented); FILTER SELECT + STORE at power-on resets all ten presets (documented, [K1](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#K1)); a received bulk dump replaces memory, checked by one header byte only ([X1](https://wiki.jamtronix.com/dsp1124p/midi-undocumented/index.md#X1), code) |
| I13 | How a custom build gets in | A replacement EPROM, re-scrambled, if the chip is socketed (code: no checksum is checked; the socket not seen); 14,666 bytes of the image are free for new 8051 code; see [U2](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#U2) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Behringer documents: channel, omni, five controller modes, four program-change modes, CCs 10–19 for every filter parameter, store enable (CC 18), program change 0–9, bulk dump send and receive; the controllers and program changes checked against the code | [midi-documented.md](https://wiki.jamtronix.com/dsp1124p/midi-documented/index.md) |
| S2 | Undocumented MIDI | the bulk dump's framing and its one-byte check; **none of the DSP1000P's undocumented SysEx set**: Behringer's ID is nowhere in the code, and no other SysEx or controller is handled | [midi-undocumented.md](https://wiki.jamtronix.com/dsp1124p/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the **8051-family controller and the TI TMS57002 DSP, identified from the code**; the DSP host port, the display latch, the EEPROM, the EPROM map with 14.6 KB free, the two DSP programs | [hardware.md](https://wiki.jamtronix.com/dsp1124p/hardware/index.md) |
| S4 | Boot and firmware update | the EPROM and its scramble, the boot DSP load and the documented factory reset and **an undocumented version display**; no update route but a new chip; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | ten presets of 24 filters in a 1 KB I²C EEPROM; the dump's block count and packing from the code, its layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dsp1124p/file-formats/index.md) |
| S6 | Menu map | complete from the manual: the preset page, the filter keys and the six-page MIDI menu; no message reads the display or presses a key, so no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/dsp1124p/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **It is the DSP1000P's platform**: an 8051-family controller running a 32 KB EPROM with data bits 3 and 4 crossed, loading a TI TMS57002 through the same host port and load commands; very probably without the DSP1000P's delay memory ([P8](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#P8)) ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md)) | code |
| F2 | **The DSP program is loaded by the controller at power-on**, from the EPROM: one 258-word TMS57002 program, a cascade of parametric filters for the 24 bands, whose frequency, width and gain the controller writes as coefficients ([D1](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#D1)) | code |
| F3 | **14,666 bytes of the EPROM are unused** (`0x4189`–`0x7AD2`, zeros), far more than the DSP1000P's ~1.9 KB, so a custom build has room for new 8051 code beside the stock program | code |
| F4 | **Custom DSP programs for the DSP1000P should carry over, except those that use delay memory**: same DSP, load path, word formats, host port and scramble, so [virtualizer-303](https://github.com/jonnosan/virtualizer-303)'s loading method applies; its delays and reverbs need memory this unit very probably lacks ([P8](https://wiki.jamtronix.com/dsp1124p/hardware/index.md#P8)). The memory and the socket need a look inside a unit | code (the match); inferred (the port) |
| F5 | **No SysEx beyond the bulk dump**: unlike the DSP1000P there is no identify, meter, state or dump request, Behringer's ID `00 20 32` appears nowhere in 1.4, and there is no remote panel | code |
| F6 | **An undocumented version display**: a key held at power-on shows a fixed pattern until it is let go, as on the DSP1000P ([K2](https://wiki.jamtronix.com/dsp1124p/boot-and-firmware/index.md#K2)) | code |
| F7 | The MIDI menu matches the [DSP1000P's](https://wiki.jamtronix.com/dsp1000p/menu-map/index.md) page for page, and the controller table is the [DSP1100P's](https://wiki.jamtronix.com/dsp1100p/midi-documented/index.md) exactly: CCs 10–19 | documented; code (the handler) |
| F8 | No custom firmware, emulator or teardown is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |

Related: [DSP1100P](https://wiki.jamtronix.com/dsp1100p/index.md), its predecessor with the same controls and MIDI; [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md), the same
platform, studied on a unit; [DSP1224P](https://wiki.jamtronix.com/dsp1224p/index.md), its stablemate on the same platform; [DSP1424P](https://wiki.jamtronix.com/dsp1424p/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/dsp1124p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
