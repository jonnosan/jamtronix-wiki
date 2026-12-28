# Akai MPC3000

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai Electric (Akai Professional), designed with Roger Linn, who wrote the manual (documented) |
| I2 | Model(s) covered | MPC3000. A later limited edition differs only in its paint (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/akai/mpc3000)) |
| I3 | Firmware studied | none read. Written from Akai's manuals and other people's published work, mainly [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1994 (documented: manual dated May 1994; reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc3000), October 1994) |
| I8 | Latest official firmware | 3.12, the newest Akai version [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) carries (reported); whether Akai issued a later one was not found |
| I9 | Program storage | Two 27C020 OS EPROMs, low and high bytes, 512 KB (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); the panel's µPD78C10 has its own 27C256 ([V6](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#V6)); the OS runs from the EPROMs, with nothing loaded from disk to start it ([B1](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#B1), inferred) |
| I10 | Update path | EPROM swap, with no loader in any source read (reported, inferred); see [U1](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | x86 (V53) disassembly, and [MAME's `mpc3000` driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) (reported); MAME marks it not working, and [Tuth/MPC3K-VST](https://github.com/Tuth/MPC3K-VST) boots 3.12 in it; [christian-frei/mpc3000-extractor](https://github.com/christian-frei/mpc3000-extractor) for disk images (reported) |
| I12 | Hazards | not known: no firmware was read, and no test mode or power-on keys are in the manuals (documented); see [boot-and-firmware.md](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#boot-sequence) |
| I13 | How a custom build gets in | New EPROMs in place of the OS pair, the way [Vailixi 3.50](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000) ships (reported); or a boot floppy read at power-on, as the [Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/) and [SPODMOD](https://www.mpc3000xl.com/) do (reported); undone by refitting Akai's chips or removing the disk (inferred); see [U2](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#U2), [U3](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md#U3) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the manual's two implementation charts, its SysEx recording and the 3.1 additions (MMC, MTC out, Sample Dump) | [midi-documented.md](https://wiki.jamtronix.com/mpc3000/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found | [midi-undocumented.md](https://wiki.jamtronix.com/mpc3000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from the service manual; memory and I/O map, interrupts and DMA from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp) | [hardware.md](https://wiki.jamtronix.com/mpc3000/hardware/index.md) |
| S4 | Boot and firmware update | EPROM sets and versions; power-on auto-load from the manual | [boot-and-firmware.md](https://wiki.jamtronix.com/mpc3000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the file types from the manual; `.SND` and others from [izzyreal/mpc2000xl_kaitai](https://github.com/izzyreal/mpc2000xl_kaitai); disk images from [christian-frei/mpc3000-extractor](https://github.com/christian-frei/mpc3000-extractor) | [file-formats.md](https://wiki.jamtronix.com/mpc3000/file-formats/index.md) |
| S6 | Menu map | the mode keys, from the manual and MAME's key matrix; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/mpc3000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **An x86-family CPU**: a NEC V53 (µPD70236) at 16 MHz, with a separate µPD78C10 panel processor that scans keys, pads and the wheel and talks to it over a serial line | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)) |
| F2 | The sound is made by one L7A1045 DSP, the chip the MPC2000 and MPC2000XL reuse | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| F3 | **Third-party OSes exist**: Vailixi 3.50 on EPROM, which MAME also lists, and later ones on a boot floppy or EPROM: the [Track Mute Edition](https://www.deep88.com/vibecod/mpc3000/), [SPODMOD](https://www.mpc3000xl.com/) and [3K PLUS](https://altstrument.org/firmware/akai-mpc3000/3k-plus) | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), [mpcstuff.com](https://mpcstuff.com/vailixi-upgraded-3-50-os-eprom-chip-set-akai-mpc3000)) |
| F4 | The OS is in two EPROMs; there is no loader, so an update is a chip swap | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp)); inferred (no loader) |
| F5 | MIDI SysEx is passed through: up to 1,000 bytes a message can be recorded into a track; mixer moves are stored in sequences as SysEx events | documented |
| F6 | The 3.0 manual's charts and a 1995 review say there is no Sample Dump; the 3.1 update adds it, with MMC and MIDI files | documented; reported ([The Mix](https://www.muzines.co.uk/articles/back-to-the-future/12262)) |
| F7 | An emulation exists: MAME (marked not working) and a plugin built on it that boots 3.12 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc3000.cpp), [Tuth/MPC3K-VST](https://github.com/Tuth/MPC3K-VST)) |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/mpc3000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
