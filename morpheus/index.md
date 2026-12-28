# E-mu Morpheus and UltraProteus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the Morpheus Z-Plane synthesizer (1U rack, 8 MB of samples) and the UltraProteus (the same machine with 16 MB of samples and its own filter set). The [Proteus](https://wiki.jamtronix.com/proteus/index.md) modules are the line before them |
| I3 | Firmware studied | none read; no version numbers found in any source |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Morpheus 1993, UltraProteus 1994 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Proteus)); a Morpheus review appeared in December 1993 (reported: [Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; no source names the program chips; EPROMs, as in the rest of the family, inferred |
| I10 | Update path | not known; no update file or loader is documented, so a chip swap is inferred |
| I11 | Tools to start with | 68020 disassembly for the CPU (reported: [Sound On Sound](https://www.muzines.co.uk/articles/morphology/10809)); no emulator runs the firmware; [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus), [emorphed](https://github.com/lentferj/emorphed), [Morphedit](https://github.com/SaintFlipper/morphedit) for the SysEx |
| I12 | Hazards | A midimap or preset sent to a location replaces it without asking (documented); diagnostics on two cursor keys at power-on can Initialize (reported, UltraProteus: [polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)) |
| I13 | How a custom build gets in | not known; the program chips are not identified; new EPROMs would be the route if they are EPROMs (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: E-mu printed the whole SysEx chapter in the operation manual; the header, configuration, tuning and program-map commands are restated, with what editors report | [midi-documented.md](https://wiki.jamtronix.com/morpheus/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the Proteus front-panel messages are a lead, untried | [midi-undocumented.md](https://wiki.jamtronix.com/morpheus/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from a 1993 review; no memory map | [hardware.md](https://wiki.jamtronix.com/morpheus/hardware/index.md) |
| S4 | Boot and firmware update | the diagnostics keys (UltraProteus); no versions or update path found | [boot-and-firmware.md](https://wiki.jamtronix.com/morpheus/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | memory regions and the card; no byte layout decoded | [file-formats.md](https://wiki.jamtronix.com/morpheus/file-formats/index.md) |
| S6 | Menu map | modes only, from reviews and editors; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/morpheus/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A 68020 with five custom AMI ASICs**, an ADSP-2115 on a piggyback board for the effects, and six 18-bit AD1860 DACs: a different, later board than the [Proteus](https://wiki.jamtronix.com/proteus/hardware/index.md)'s 68000 | reported ([Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/morphology/10809)) |
| F2 | **SysEx product `0C`** for both models; only the instrument and filter numbers differ between them. With its Proteus SysEx option on, the unit also takes [Proteus](https://wiki.jamtronix.com/proteus/midi-documented/index.md) (`04`) presets | documented (`0C`, and that ID `04` is answered: operation manual); the option reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus)) |
| F3 | **One Preset List Request returns every preset name**, in panel order | reported ([emorphed](https://github.com/lentferj/emorphed)) |
| F4 | **Bank Select is CC 32** with CC 0 at zero; measured bank numbers: RAM presets 0, ROM presets 1, RAM hyperpresets 2, card presets 3, card hyperpresets 4 | reported ([emorphed](https://github.com/lentferj/emorphed), tried there on a Morpheus in October 2026) |
| F5 | **Both cursor keys held at power-on open diagnostics** on the UltraProteus; the same entry is read from the [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/boot-and-firmware/index.md)'s code | reported ([polynominal](http://www.polynominal.com/site/studio/gear/synth/emu-ultraproteus/index.html)) |
| F6 | No emulator runs the firmware: [xy5662tfk5-web/emu-morpheus](https://github.com/xy5662tfk5-web/emu-morpheus) is a research scaffold with a 68020 core that boots nothing yet, and [UltraPro](https://github.com/ambientsoundartist/UltraPro) is a clean-room synth inspired by the UltraProteus | reported |

No custom firmware is known, and neither unit is listed in [altstrument](https://altstrument.org/) or the
[awesome-music-gear-firmware list](https://github.com/Lapin/awesome-music-gear-firmware#e-mu).

## Sources

[sources.md](https://wiki.jamtronix.com/morpheus/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
