# Ensoniq SQ-R and SQ-R Plus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Ensoniq |
| I2 | Model(s) covered | the SQ-R (1990), the SQ-R Plus (21 voices, 16-bit piano waves) and the SQ-R Plus/32 (32 voices, more waves), one-unit racks of the SQ-1 keyboard without keys or sequencer (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/ensoniq/sq-R)). The family: the SQ-1, SQ-1 Plus, SQ-2 and KS-32 keyboards, all on Ensoniq's ES5505 and ES5510 platform with the VFX and SD-1 ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| I3 | Firmware studied | none read. SQ-R 1.02 is named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) ("1.2" at [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/), perhaps the same build); 1.15 (SQ-R Plus) and 2.03 (SQ-R/32) by [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/). Addresses in this folder are the SQ-1 platform's, from MAME |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1990 (reported: [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| I8 | Latest official firmware | 1.02 for the SQ-R (given as "1.2" by [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/), perhaps the same build), 1.15 for the SQ-R Plus and 2.03 for the SQ-R/32 are the newest reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/)); no Ensoniq list found |
| I9 | Program storage | Two 64 KB EPROMs, upper and lower bytes of the 68000's bus (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)); the manual calls it a 128 KB operating system (documented) |
| I10 | Update path | An EPROM pair swap by a service centre (inferred); no loader for owners is documented ([U1](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | 68000 disassembly (Ghidra's 68000) and [MAME's sqrack driver](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) (reported); the driver is marked not working, but MAME plays the same platform's VFX and SD-1 |
| I12 | Hazards | System held with Down arrow reinitialises all RAM (documented); received SysEx replaces sounds or presets when System Exclusive is on ([K1](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md#K1)) |
| I13 | How a custom build gets in | A new EPROM pair (inferred); undone by refitting the originals; none has been made |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the manual's System page and storage functions; Ensoniq's full external MIDI specification was available only by post and was not found | [midi-documented.md](https://wiki.jamtronix.com/sq-r/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/sq-r/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the SQ-1 platform's CPU, chips and memory map from MAME | [hardware.md](https://wiki.jamtronix.com/sq-r/hardware/index.md) |
| S4 | Boot and firmware update | the reinitialise keys; builds by name | [boot-and-firmware.md](https://wiki.jamtronix.com/sq-r/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the memory cards and what they hold; layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/sq-r/file-formats/index.md) |
| S6 | Menu map | the front-panel modes and the System bank's parameters from the musician's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sq-r/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The SQ-R runs on Ensoniq's VFX-family platform: a 68000 with the ES5505 (OTIS) sample-playback chip, the ES5510 (ESP) effects DSP and an MC68681 DUART for MIDI and the front panel. All three chips are emulated in MAME, which plays the VFX and SD-1 on them | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| F2 | The SQ-R and the SQ-1 share their wave ROMs, two 512 KB parts; the SQ-2 and KS-32, and so very probably the SQ-R Plus/32, add two 1 MB ROMs | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)); the Plus/32 inferred |
| F3 | The front panel is a separate serial device on the DUART's second channel, as on the VFX and SD-1, so the panel's key codes and display commands are a byte protocol MAME already models | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp)) |
| F4 | SysEx dumps of one or all sounds and presets go to another SQ-R or a storage device; reception needs System Exclusive on in the System bank. Ensoniq's byte layout was in a separate external MIDI specification | documented ([SQ-R musician's manual](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html)) |
| F5 | No custom firmware, emulator of the SQ-R itself or firmware study was found. [KSEdit](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-r/) edits the SQ family; [altstrument](https://altstrument.org/) and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) have no SQ entry | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/sq-r/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
