# Behringer V-AMP PRO and BASS V-AMP PRO

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (documented: both user's manuals) |
| I2 | Model(s) covered | the **V-AMP PRO** (LX1PRO), a 2U rack guitar amp modeller and multi-effects unit with digital outputs, and the **BASS V-AMP PRO** (LX1B PRO), its bass counterpart (documented). The two run builds of **one firmware**: the same start-up, interrupt layout, MIDI parser and SysEx grammar, relocated (code). Where they differ, this folder says which |
| I3 | Firmware studied | V-AMP PRO **2.2.3** (9 May 2003, 64 KB) and BASS V-AMP PRO **1.09** (10 Jul 2003, 128 KB), public dumps of the program chips ([B1, B2](https://wiki.jamtronix.com/v-amp-pro/sources/index.md#firmware-builds-read)), read in full. Addresses are for these builds; on the BASS, an address in the second 64 KB is given as a file offset |
| I4 | Units examined | none |
| I5 | Findings as of | 1 Jan 2027 |
| I6 | Study level | firmware read |
| I7 | Released | V-AMP PRO: by March 2003, the date of the user's manual version 1.1 (documented: [manualsdir copy](https://www.manualsdir.com/manuals/52249/behringer-v-amp-pro-v-amp-2-v-ampire.html)); BASS V-AMP PRO: 2003, the year in its 1.09 build string (code) |
| I8 | Latest official firmware | not found: Behringer's legacy pages offer no file for either model (documented, 1 Jan 2027); the versions here are the dumpers' |
| I9 | Program storage | One one-time-programmable EPROM beside an 80C32; socketed or not is not known; 27C512 on the V-AMP PRO, HT27C010 on the BASS (reported: the dumpers' notes) |
| I10 | Update path | None: no SysEx command writes code memory, and the chip is one-time programmable (code; reported: the chip type) |
| I11 | Tools to start with | Ghidra's 8051 setting on the raw image, which is not scrambled (code); for the BASS, split it into two 64 KB banks; the [xemu dsp56300 disassembler](https://github.com/xemu-project/dsp56300) once a DSP program is found; labels for Ghidra in the [quick start](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | A received SysEx dump overwrites every preset (documented: [S2](https://wiki.jamtronix.com/v-amp-pro/midi-documented/index.md#S2)); D+E at power-on then both arrows restores the factory presets over yours (documented: [K1](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#K1)) |
| I13 | How a custom build gets in | A new EPROM in place of the one-time-programmable chip: a hardware change, not tried (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the manuals' MIDI chapters and implementation charts: about 60 controllers, program change 0–124 and 127 for the tuner, the panel dump functions; SysEx marked "see SysEx Documentation", a document not found | [midi-documented.md](https://wiki.jamtronix.com/v-amp-pro/midi-documented/index.md) |
| S2 | Undocumented MIDI | **the SysEx wire format, from the code**: `F0 00 20 32`, the channel or `7F`, store and load commands, single-preset, all-presets and 7-byte parameter packets, a **preset request** and a **DSP memory read**; no flash command | [midi-undocumented.md](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md) |
| S3 | Hardware and memory map | an 80C32 with a DSP56364 (the [FX2000](https://wiki.jamtronix.com/fx2000/index.md)'s DSP) driven over a bit-banged serial bus; the external RAM's settings and SysEx state; the BASS's second 64 KB bank | [hardware.md](https://wiki.jamtronix.com/v-amp-pro/hardware/index.md) |
| S4 | Boot and firmware update | the start-up, the vectors, the documented factory reset, the interesting strings and both factory preset tables; no update route; no test mode found | [boot-and-firmware.md](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 125 presets of 48 bytes (V-AMP PRO) or 56 bytes (BASS), each ending in a 16-character name; the factory sets in the program chip | [file-formats.md](https://wiki.jamtronix.com/v-amp-pro/file-formats/index.md) |
| S6 | Menu map | from the manuals: presets and banks, EDIT with five functions, tuner, configuration, digital out, store, the panel dumps and the power-on reset; no message reads the display, so no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/v-amp-pro/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The SysEx wire format**: `F0 00 20 32 <channel or 7F> <cmd> <type> … F7`, with `0D` to store and `11` or `7F` to load into the edit buffer; type `20` one preset, `21` all 125, `22` the channel, `25` 16 characters, `3E` a 7-byte parameter packet, `60` a preset request, `7E` a DSP memory read ([X1](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X1)) | code |
| F2 | **A preset can be requested over MIDI**: `60 pp` is answered with `F0 00 20 32 <ch> 11 20 pp 30 …`, so a librarian needs no button presses ([X4](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X4)); the manuals describe only the panel dumps | code; documented (the panel dumps) |
| F3 | **DSP memory can be read over MIDI**: `7E hi lo nn` returns `nn` 24-bit values from the DSP56364 ([X9](https://wiki.jamtronix.com/v-amp-pro/midi-undocumented/index.md#X9)) | code |
| F4 | **One firmware, two products**: V-AMP PRO 2.2.3 and BASS V-AMP PRO 1.09 share start-up, interrupts, parser and grammar; the BASS adds a second 64 KB bank | code |
| F5 | **The preset is 48 bytes on the V-AMP PRO and 56 on the BASS**, each with a 16-character name at the end; the 125 factory presets sit in the program chip ([R1](https://wiki.jamtronix.com/v-amp-pro/file-formats/index.md#R1)) | code |
| F6 | **Not scrambled**, unlike the EPROMs of the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) family: the vectors and strings read straight from the dumps ([V3](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#V3)) | code |
| F7 | **The DSP56364 is driven over a bit-banged serial bus** from port 1, not the hardware SPI of the [FX2000](https://wiki.jamtronix.com/fx2000/index.md); its program is in neither dump, so most likely in a serial memory of its own ([H3](https://wiki.jamtronix.com/v-amp-pro/hardware/index.md#H3)) | code; inferred |
| F8 | **No flash or update command** over MIDI: a stray message can't start a write (code); the documented factory reset is the only power-on key known ([K1](https://wiki.jamtronix.com/v-amp-pro/boot-and-firmware/index.md#K1)) | code; documented |
| F9 | No custom firmware, emulator or teardown is known; neither unit is on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 1 Jan 2027) | reported |

Related: [FX2000](https://wiki.jamtronix.com/fx2000/index.md), the same DSP56364 in a later Behringer design; [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) and
[DSP1124P](https://wiki.jamtronix.com/dsp1124p/index.md), Behringer's older 8051 units, whose EPROMs are scrambled.

## Sources

[sources.md](https://wiki.jamtronix.com/v-amp-pro/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
