# Akai SG01k, SG01v, SG01p

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai (Akai Professional) |
| I2 | Model(s) covered | the three half-rack sound modules of 1995: SG01k (General MIDI), SG01v (vintage synth sounds) and SG01p (piano). One design with different sound ROMs, as far as the sources show |
| I3 | Firmware studied | none read; no version found |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1995 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Akai_SG01v), [soundprogramming.net](https://soundprogramming.net/synthesizers/akai/akai-sg01k/)); the SG01v reviewed in February 1996 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; no source names the program chip |
| I10 | Update path | not known; no update or loader is documented (a chip change inferred) |
| I11 | Tools to start with | x86 16-bit disassembly for the NEC V53 (µPD70236), and MAME's V53 and L7A1045 cores (inferred from the chips: [polynominal](https://www.polynominal.com/akai-sg01k/)); no emulator of the unit |
| I12 | Hazards | DATA UP + DOWN at power-on is a factory reset (reported: [polynominal](https://www.polynominal.com/akai-sg01k/)); a received SysEx dump replaces the sound and settings (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)) |
| I13 | How a custom build gets in | not known; the program chip is not identified |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: controllers and the dump facility from reviews and owners' pages; the manual's SysEx and NRPN pages exist but were not read | [midi-documented.md](https://wiki.jamtronix.com/sg01/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found | [midi-undocumented.md](https://wiki.jamtronix.com/sg01/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from owners' pages; no memory map | [hardware.md](https://wiki.jamtronix.com/sg01/hardware/index.md) |
| S4 | Boot and firmware update | a factory-reset key combination; nothing else known | [boot-and-firmware.md](https://wiki.jamtronix.com/sg01/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | no media; battery memory only | [file-formats.md](https://wiki.jamtronix.com/sg01/file-formats/index.md) |
| S6 | Menu map | the seven-button panel from a review; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sg01/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The chip set of Akai's S3000-era samplers**: an NEC µPD70236 (V53) CPU and the L7A1045 voice DSP, here with an L7A0986 ASIC and a µPD63210GT DAC. MAME emulates both the V53 and the L7A1045 for the [S3000XL](https://wiki.jamtronix.com/s3000xl/index.md) and [MPC2000](https://wiki.jamtronix.com/mpc2000/index.md), which makes a start on a driver | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)); the MAME cores from this repo's [S3000XL](https://wiki.jamtronix.com/s3000xl/hardware/index.md) page |
| F2 | 32 voices (30 with the reverb on), 16 parts; SG01k and SG01p 8 MB of samples (128 waves); SG01v 256 presets in two banks, 256 waveforms, two drum kits | reported ([polynominal](https://www.polynominal.com/akai-sg01p/), [Wikipedia](https://en.wikipedia.org/wiki/Akai_SG01v), [Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v)) |
| F3 | Panel edits are three macros (Shape, Tone, Special) also on CC 16, 17 and 18; envelopes, LFOs and filter beyond them only by NRPN or SysEx | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-sg01v), [polynominal](https://www.polynominal.com/akai-sg01v/)) |
| F4 | Only the basic settings and the last edited sound survive power-off (a CR2032); everything else must be kept as a SysEx dump | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |
| F5 | The SG01k is reported to have an RS-232 computer port | reported ([polynominal](https://www.polynominal.com/akai-sg01k/)) |

No custom firmware, emulator or open-source editor is known; none of the three is in [altstrument](https://altstrument.org/)
or the [awesome-music-gear-firmware list](https://github.com/Lapin/awesome-music-gear-firmware#akai).

## Sources

[sources.md](https://wiki.jamtronix.com/sg01/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
