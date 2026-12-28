# Kawai XD-5

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Kawai Musical Instrument Manufacturing |
| I2 | Model(s) covered | the **XD-5 16-bit Digital Percussion Synthesizer** (1990), a 2U module of 256 waves (215 PCM samples and 41 digital cyclic waves) through two digital filters, with 64 single tones, 16 kits and 16 output patches, eight outputs and a DC-16 card slot. A reviewer calls it a K4 at a higher sample rate ([Music Technology](https://www.muzines.co.uk/articles/kawai-xd5/2168), reported) |
| I3 | Firmware studied | none read. Kawai names its last update HP019B, version 1.2 ([Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z), documented); the manual's MIDI chart is version 1.0, August 1990 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1990: the manual's MIDI chart is dated August 1990 (documented); reviewed May 1991 (reported: [Music Technology](https://www.muzines.co.uk/articles/kawai-xd5/2168)) |
| I8 | Latest official firmware | 1.2, as the update part HP019B (documented: [Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)); no date given |
| I9 | Program storage | not known; Kawai issued 1.2 as a part number, so a ROM chip (inferred); the K4's program is one 27C512 at U8 ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/kawai/k4.cpp), reported) |
| I10 | Update path | a ROM chip swap: the update is part HP019B (documented: [Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)); fitting it is a service job (inferred) |
| I11 | Tools to start with | not known; the CPU is not identified. The K4's is a NEC µPD78310 at 12 MHz ([MAME k4](https://github.com/mamedev/mame/blob/master/src/mame/kawai/k4.cpp), reported), the likeliest lead; Kawai's own SysEx banks and utility ([Kawai US](https://kawaius.com/faq/what-downloads-are-available-for-other-kawai-legacy-digital-instruments-xd-5-z1000-gb-drp-r50), documented) |
| I12 | Hazards | card LOAD replaces all internal data and FORMAT erases a card (documented: [M2](https://wiki.jamtronix.com/xd-5/file-formats/index.md#M2)); SYSTEM + PREV at power-on resets (documented); power must not fail during SAVE or LOAD |
| I13 | How a custom build gets in | not known; a replacement program ROM, as Kawai's own update was (inferred); save everything to a card or SysEx first ([U2](https://wiki.jamtronix.com/xd-5/boot-and-firmware/index.md#U2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's chart, control and program changes, the SysEx frame (Kawai `40`, group `00`, model `06`), the internal/card select message; the dump request table is only partly legible in the copy read | [midi-documented.md](https://wiki.jamtronix.com/xd-5/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/xd-5/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications from the manual; no chip identified; the K4's as a lead | [hardware.md](https://wiki.jamtronix.com/xd-5/hardware/index.md) |
| S4 | Boot and firmware update | Kawai's reset keys and its 1.2 update part; nothing else documented | [boot-and-firmware.md](https://wiki.jamtronix.com/xd-5/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | internal memory and the DC-16 card: what each holds; the byte layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/xd-5/file-formats/index.md) |
| S6 | Menu map | play and edit modes, the parameter groups and SYSTEM and WRITE pages, from the manual; nothing a script can press | [menu-map.md](https://wiki.jamtronix.com/xd-5/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Kawai still lists the XD-5's update and reset**: update HP019B (V1.2), and SYSTEM + PREV held at power-on to reset | documented ([Kawai US](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |
| F2 | SysEx frame `F0 40 0n ff 00 06 s1 s2 … F7`: Kawai, channel, function, the synthesizer group `00`, the XD-5's model `06`, two subcommands; the one message given in full, `F0 40 00 30 00 06 00 00 F7` (internal) or `… 06 02 00 F7` (card), sets which memory program changes select, and the unit sends it when its INT/EXT keys are pressed | documented ([owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN)) |
| F3 | Program change 0–63 selects single tones and 64–95 kits; Kawai's factory banks are published as SysEx with a utility ([Kawai US downloads](https://kawaius.com/faq/what-downloads-are-available-for-other-kawai-legacy-digital-instruments-xd-5-z1000-gb-drp-r50)) | documented |
| F4 | A reviewer says the XD-5 is based on the K4 with a higher sample rate (reported: [Music Technology](https://www.muzines.co.uk/articles/kawai-xd5/2168)); its PCM is 16-bit at 44.1 kHz (documented: [owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN)). Whether its board is the K4's is not known: the K4's CPU (µPD78310) and 27C512 program ROM ([MAME k4](https://github.com/mamedev/mame/blob/master/src/mame/kawai/k4.cpp), reported) are leads only | reported; documented; the board link inferred |
| F5 | Each of the 16 output patches is a mixer: each tone goes to one of eight submix channels A–H, and each channel to a pan position on the stereo pair or one of the six individual outputs (documented: [owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN)). A reviewer calls it the equivalent of an 8 × 8 mixer (reported: [Music Technology](https://www.muzines.co.uk/articles/kawai-xd5/2168)) | documented; reported |
| F6 | No custom firmware or emulator is known. [altstrument](https://altstrument.org/)'s only Kawai page is the [K1](https://altstrument.org/devices/kawai-k1/), and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) has no Kawai heading (checked 28 Dec 2026) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/xd-5/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
