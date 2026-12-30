# Ensoniq SQ-R and SQ-R Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Ensoniq |
| I2 | Model(s) covered | the SQ-R (1990), the SQ-R Plus (21 voices, 16-bit piano waves) and the SQ-R Plus/32 (32 voices, more waves), one-unit racks of the SQ-1 keyboard without keys or sequencer (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/sq-R)). The family: the SQ-1, SQ-1 Plus, SQ-2 and KS-32 keyboards, all on Ensoniq's ES5505 and ES5510 platform with the VFX and SD-1 ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| I3 | Firmware studied | SQ-R **1.02** read here: the two 64 KB EPROMs interleaved into one 128 KB image at `0xC00000` (the same as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)'s sqrack set); addresses in this folder are for 1.02. 1.15 (SQ-R Plus) and 2.03 (SQ-R/32) are reported by [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/); 2.03 was read by [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) ([ensqsqed KEY-MAP.md](https://github.com/lentferj/ensqsqed/blob/main/docs/KEY-MAP.md)) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1990 (reported: [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| I8 | Latest official firmware | 1.02 for the SQ-R (given as "1.2" by [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/), perhaps the same build), 1.15 for the SQ-R Plus and 2.03 for the SQ-R/32 are the newest reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/)); no Ensoniq list found |
| I9 | Program storage | Two 64 KB EPROMs, upper and lower bytes of the 68000's bus (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)); the manual calls it a 128 KB operating system (documented) |
| I10 | Update path | An EPROM pair swap by a service centre (inferred); no loader for owners is documented ([U1](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in 68000 (`68000:BE:32:default`), the image loaded at `0xC00000` (code); [MAME's sqrack driver](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) for the map (reported); the driver is marked not working, but MAME plays the same platform's VFX and SD-1 |
| I12 | Hazards | System held with Down arrow reinitialises all RAM (documented); received SysEx replaces sounds or presets when System Exclusive is on ([K1](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md#K1)) |
| I13 | How a custom build gets in | A new EPROM pair (inferred); undone by refitting the originals; none has been made |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the manual's System page and storage functions; Ensoniq's MIDI System Exclusive Implementation Specification v1.43 (the SQ family's, which says the SQ-R takes the same header) is not held here, but [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) transcribes it | [midi-documented.md](https://wiki.jamtronix.com/sq-r/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: the 1.02 code's SysEx checks match the documented header and message types | [midi-undocumented.md](https://wiki.jamtronix.com/sq-r/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the SQ-1 platform's CPU, chips and memory map from MAME | [hardware.md](https://wiki.jamtronix.com/sq-r/hardware/index.md) |
| S4 | Boot and firmware update | the reinitialise keys; the 1.02 reset path and boot signature; diagnostic text whose entry is not traced; builds by name | [boot-and-firmware.md](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the memory cards and what they hold; layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/sq-r/file-formats/index.md) |
| S6 | Menu map | the front-panel modes and the System bank's parameters from the musician's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sq-r/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The SQ-R runs on Ensoniq's VFX-family platform: a 68000 with the ES5505 (OTIS) sample-playback chip, the ES5510 (ESP) effects DSP and an MC68681 DUART for MIDI and the front panel. All three chips are emulated in MAME, which plays the VFX and SD-1 on them | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| F2 | The SQ-R and the SQ-1 share their wave ROMs, two 512 KB parts; the SQ-2 and KS-32, and so very probably the SQ-R Plus/32, add two 1 MB ROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)); the Plus/32 inferred |
| F3 | The front panel is a separate serial device on the DUART's second channel, as on the VFX and SD-1, so the panel's key codes and display commands are a byte protocol MAME already models | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| F4 | SysEx dumps of one or all sounds and presets go to another SQ-R or a storage device; reception needs System Exclusive on in the System bank. Ensoniq's byte layout was in a separate external MIDI specification | documented ([SQ-R musician's manual](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html)) |
| F5 | No custom firmware or emulator of the SQ-R itself was found. [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) has read the SQ-R/32's OS 2.03 for its key map ([ensqsqed KEY-MAP.md](https://github.com/lentferj/ensqsqed/blob/main/docs/KEY-MAP.md)). [KSEdit](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/) edits the SQ family; [altstrument](https://altstrument.org/) and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) have no SQ entry | reported |
| F6 | **The 1.02 code checks the documented SysEx header**: `F0`, maker `0F`, family `06`, a model byte below 2, then the device number against the base channel, then a message type 0–5; data come as nibble pairs, and System Excl must be on ([C1](https://wiki.jamtronix.com/sq-r/midi-undocumented/index.md#C1)) | code |
| F7 | **Virtual buttons**: Ensoniq's specification lets a host press front-panel buttons with SysEx; an SQ-R Plus accepts its own eighteen button numbers and refuses others with error 02 | reported ([ensqsqed BUTTON-MAP.md](https://github.com/lentferj/ensqsqed/blob/main/docs/BUTTON-MAP.md), tried by its author on an SQ-R Plus, 21 Oct 2026) |
| F8 | The 1.02 image holds "Analog Tests" and a demo mode beside the documented reinitialise; how the tests are reached is not traced ([K2](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md#K2)) | code (the text) |

## Sources

[sources.md](https://wiki.jamtronix.com/sq-r/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
