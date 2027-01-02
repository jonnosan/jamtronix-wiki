# Behringer Modulizer Pro DSP1224P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer Spezielle Studiotechnik GmbH, Willich, Germany (now Music Tribe) (documented: the [specification sheet](https://archive.org/details/manualsbase-id-119784)) |
| I2 | Model(s) covered | the **Modulizer Pro DSP1224P** (2001), a 1U stereo multi-effects unit of 24 modulation, filter, dynamics and guitar effects with 100 presets and MIDI (documented). It is the 24-bit-converter successor of the DSP1200P Modulizer Pro, which is the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md)'s hardware with a different EPROM (reported: [Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html)); its firmware is the DSP1000P's design throughout: an 8032 loading a TI TMS57002, the same EPROM scramble and the same undocumented SysEx set (code) |
| I3 | Firmware studied | the image labelled `DSP12XXP_BS_V12_512` from the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) ([B1](https://wiki.jamtronix.com/dsp1224p/sources/index.md#firmware-builds-read)): its 32 KB program, read in full once data bits 3 and 4 are swapped back, and its seven DSP programs disassembled (code). All addresses in this folder are for that build, unscrambled |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2001: the specification sheet is version 1.0 of March 2001 (documented) |
| I8 | Latest official firmware | 1.2, if the label's `V12` is the version (reported: the label; inferred: the reading) |
| I9 | Program storage | A 64 KB one-time-programmable EPROM holding the 32 KB program twice (code; the chip reported); an HT27C512, data bits 3 and 4 swapped on the board, as on the DSP1000P (code); presets in a 1 KB I²C EEPROM ([V1](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#V1), [P4](https://wiki.jamtronix.com/dsp1224p/hardware/index.md#P4)) |
| I10 | Update path | None: the program runs only from the EPROM and nothing writes it (code); a new program means a new chip ([U1](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra's 8051 setting, once data bits 3 and 4 are swapped back (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#ghidra-quick-start); [MAME's TMS57002 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/tms57002) for the DSP programs; the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md#I11)'s tools apply unchanged |
| I12 | Hazards | Store enable lets CC 60 overwrite presets (documented for the DSP1200P; the CC 60 handler is in the code); EFFECT + STORE at power-on resets the presets ([K1](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#K1)); a received whole-unit dump replaces every preset and setting ([X5](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md#X5), code) |
| I13 | How a custom build gets in | A replacement 27C512 EPROM, re-scrambled, the program twice (code: no checksum is checked); the stock chip is one-time-programmable, so use an erasable 27C512 for trials; keep the original; see [U2](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#U2) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the DSP1224P's own user's manual was not found in a readable copy; the DSP1200P's CCs 50–62, program changes, store enable and bulk dump; **CCs 50–62 confirmed in the DSP1224P's code**, the rest carried over by inference | [midi-documented.md](https://wiki.jamtronix.com/dsp1224p/midi-documented/index.md) |
| S2 | Undocumented MIDI | **the DSP1000P's undocumented SysEx set**, model byte `04`: identify, a live read of the output meters, a state read and a whole-unit dump on request; a harmless off-by-one that lets CC 63 through | [midi-undocumented.md](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the 8032 and the TMS57002 confirmed from the code; the EPROM map, the eight DSP effect programs, which effects each serves, and their coefficient tables, the DSP host port, the EEPROM | [hardware.md](https://wiki.jamtronix.com/dsp1224p/hardware/index.md) |
| S4 | Boot and firmware update | the EPROM, its scramble and its doubled layout, a **power-on DSP-memory test with an undocumented "rr" fault display**, the factory reset; no update route but a new chip; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 100 presets and the settings in a 1 KB I²C EEPROM; the dump is that EEPROM, 146 packed blocks ending `AllOK` | [file-formats.md](https://wiki.jamtronix.com/dsp1224p/file-formats/index.md) |
| S6 | Menu map | from the DSP1200P's manual, very probably the same panel; nothing reads the display or presses a key, so no script can drive it | [menu-map.md](https://wiki.jamtronix.com/dsp1224p/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **It is the DSP1000P's design**: an 8032 running a 32 KB program with data bits 3 and 4 crossed, loading a TI TMS57002 through the same host port, commands and load routines; its MIDI, I²C EEPROM and display code follow the same plan, laid out at different addresses ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md)) | code |
| F2 | **Eight DSP effect programs, all loaded by the controller from the EPROM** (`0x65D4`–`0x7B4E`), 122 to 256 instructions each, and a table that gives each of the 24 effects its program; the DSP1000P has six ([D1–D8](https://wiki.jamtronix.com/dsp1224p/hardware/index.md#dsp-programs)) | code |
| F9 | **Four of the eight are in the later [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md) nearly whole**, serving effects of the same names ([compared](https://wiki.jamtronix.com/topics/compare-virtualizer-dsp1000p-dsp2024p/index.md#what-came-from-the-modulizer)) | code |
| F3 | **The DSP1000P's undocumented SysEx set answers, with model byte `04`**: identify, the output meters, the state flags and a whole-unit dump ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md); [X1](https://wiki.jamtronix.com/dsp1224p/midi-undocumented/index.md#X1)) | code |
| F4 | **A power-on DSP-memory test** shows "rr" and halts on failure, as the DSP1000P's does ([B2](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#B2)) | code |
| F5 | **DSP1000P custom firmware carries over in part**: the DSP programs, the TMS57002 tools, the scramble and the SysEx method apply unchanged; [virtualizer-303](https://github.com/jonnosan/virtualizer-303)'s 8051 side is built against the DSP1000P's image, and the routines it relies on sit at other addresses here, so it needs re-basing before it runs | code (the match); inferred (the work) |
| F6 | **The program sits twice on the 64 KB chip**: the two halves of the public image are identical, as Circuitbenders say of the DSP1024P and DSP1224P | code; reported ([Circuitbenders](https://www.circuitbenders.co.uk/newsarchive/behringulizer.html)) |
| F7 | Behringer offered a free **MODULIZER** design program for total remote control from a PC; the code offers it the controllers, program changes and the SysEx set above, but no way to read the panel or press keys | documented (the program); code (what it can reach) |
| F8 | No custom firmware or emulator for this model is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |

Related: [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md), the same design, studied on a unit; [DSP1124P](https://wiki.jamtronix.com/dsp1124p/index.md), its stablemate on the
same platform; [DSP1424P](https://wiki.jamtronix.com/dsp1424p/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/dsp1224p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
