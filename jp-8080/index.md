# Roland JP-8080 (JP-8000 family)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the JP-8080, a 6U rack and desktop virtual analogue synth with a vocoder and external input (1998), and its keyboard predecessor the JP-8000 (1996), which shares the sound engine on one fewer DSP |
| I3 | Firmware studied | none read. JP-8080 1.04 named by [williamhayesyoung/jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin); JP-8000 1.05 from Roland; addresses here are [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib)'s |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | JP-8000 1996, JP-8080 1998 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_JP-8000)) |
| I8 | Latest official firmware | JP-8000: operating system 1.05, an SMF update from Roland (documented: [Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)); JP-8080: 1.04 is the newest named (reported: [jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin)); no Roland update found |
| I9 | Program storage | One program image, 512 KB on the JP-8000, 1 MB on the JP-8080 (reported); flash on the JP-8000 (inferred); see [V1](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#V1) |
| I10 | Update path | JP-8000: an SMF of SysEx played into MIDI In (documented); JP-8080: none published ([U2](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | H8/300H disassembly for the H8/3002 (reported); [Gearmulator](https://github.com/dsp56300/gearmulator)'s JE-8086 runs both models' stock program on emulated ESP chips (reported) |
| I12 | Hazards | A received bulk dump replaces the user area (documented); factory reset erases it ([K1](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#K1), documented); memory is battery-backed SRAM ([P4](https://wiki.jamtronix.com/jp-8080/hardware/index.md#P4), documented) |
| I13 | How a custom build gets in | JP-8000: an update SMF in Roland's format (inferred); JP-8080: not known; no custom firmware exists for either (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the JP-8080: Roland's MIDI implementation 1.00 with the address map (system, temporary performance, user patches and performances, motion data), RQ1 and DT1, the Identity Reply, CCs, clock | [midi-documented.md](https://wiki.jamtronix.com/jp-8080/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; where the JP-8080 keeps its system parameters in RAM, from [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp) | [midi-undocumented.md](https://wiki.jamtronix.com/jp-8080/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU, the ESP chips and the memory map from [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib) and [The Usual Suspects](https://theusualsuspects.io/technical/je8086); the ESP's instruction set from [giulioz's 39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps) | [hardware.md](https://wiki.jamtronix.com/jp-8080/hardware/index.md) |
| S4 | Boot and firmware update | the JP-8000's SMF update; the JP-8080's image | [boot-and-firmware.md](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | patch and performance sizes, SmartMedia cards; not decoded | [file-formats.md](https://wiki.jamtronix.com/jp-8080/file-formats/index.md) |
| S6 | Menu map | the JP-8080's play pages, the eight EDIT groups and the factory reset, from Roland's manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/jp-8080/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Sound is made by Roland's ESP chips** (Toshiba-made TC170C140), four on the JP-8000 and five on the JP-8080, under an H8/3002 at 16 MHz; nothing else in the voice is a standard part | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h), [39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps)) |
| F2 | **The ESP has been reverse-engineered to bit accuracy**: from die images and by driving the chip's test routines, giulioz and The Usual Suspects worked out its instruction set; the stock program now runs in [Gearmulator](https://github.com/dsp56300/gearmulator)'s JE-8086 and in a browser ([giulioz/je8086-web](https://github.com/giulioz/je8086-web)) | reported ([39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps), [Hackaday](https://hackaday.com/2025/12/29/39c3-recreating-sandstorm)) |
| F3 | **Every parameter is addressable by Roland DT1 SysEx**: model ID `00 06`, an address map from system settings to motion data, and an Identity Reply with family `06 01` | documented ([JP-8080 owner's manual](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf)) |
| F4 | The JP-8000's operating system was updated by Roland as a standard MIDI file (1.05, the last) | documented ([Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)) |
| F5 | The JP-8080 has a second MIDI input, REMOTE KBD IN, that plays the arpeggiator and RPS like the panel and always takes SysEx | documented ([owner's manual](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf)) |
| F6 | No custom firmware is known; [altstrument](https://altstrument.org/) has no JP entry and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#roland)'s Roland heading has none | reported (both lists, 28 Dec 2026) |

Relatives: the [Access Virus](https://wiki.jamtronix.com/virus/index.md), [Nord Rack 2](https://wiki.jamtronix.com/nord-rack-2/index.md) and [Microwave II](https://wiki.jamtronix.com/microwave/index.md) are the same era's virtual analogue racks, all on Motorola DSPs rather than custom chips.

## Sources

[sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
