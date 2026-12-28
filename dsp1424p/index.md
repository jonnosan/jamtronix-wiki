# Behringer Ultramizer Pro DSP1424P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer Spezielle Studiotechnik GmbH (now Music Tribe) |
| I2 | Model(s) covered | the **Ultramizer Pro DSP1424P** (2002), a 1U two-band digital dynamics processor (loudness maximiser, limiter, exciter, super bass, 3D width, denoiser) with 50 presets and MIDI. It is not a Virtualizer, but it comes from the same Behringer family of 8-bit-controller DSP boxes as the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) and [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md): **its MIDI menu is the DSP1000P's, page for page**, and it runs at the same 46.875 kHz |
| I3 | Firmware studied | none read; no version string found. No address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2002: the user's manual is version 1.0 of September 2002 and the preset list is dated 2002 (documented) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; very probably a socketed program EPROM, as on the DSP1000P and DSP2024P (inferred); see [V1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#V1) |
| I10 | Update path | None documented (documented: the manual names none); a chip change, as on its relatives ([U1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#U1), inferred) |
| I11 | Tools to start with | not known; if the board is the DSP1000P's kind, 8051 disassembly and a TMS57002 core, as in [that folder](https://wiki.jamtronix.com/dsp1000p/index.md#I11) (inferred) |
| I12 | Hazards | Store enable lets CC 86 overwrite presets (documented); a received bulk dump replaces memory ([M8](https://wiki.jamtronix.com/dsp1424p/midi-documented/index.md#M8), [K1](https://wiki.jamtronix.com/dsp1424p/menu-map/index.md#K1)) |
| I13 | How a custom build gets in | A replacement program EPROM, if it is socketed (inferred); keep the original; see [U2](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#U2) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Behringer documents: channel, omni, controller and program-change modes, CCs 70–87, store enable, bulk dump send and receive | [midi-documented.md](https://wiki.jamtronix.com/dsp1424p/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the DSP1000P's undocumented SysEx set is a lead to try | [midi-undocumented.md](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, converters and sample rate from the manual; no chip identified | [hardware.md](https://wiki.jamtronix.com/dsp1424p/hardware/index.md) |
| S4 | Boot and firmware update | a factory-defaults section exists in the manual but its keys were not in the copy read; no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | 50 presets in nonvolatile memory; dump layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dsp1424p/file-formats/index.md) |
| S6 | Menu map | complete from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/dsp1424p/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The MIDI menu matches the [DSP1000P's](https://wiki.jamtronix.com/dsp1000p/menu-map/index.md) page for page**: channel `c`, omni `O`, controller mode `C` 0–3, program-change mode `P` 0–3, store enable `S`, dump `d` 0/1/2, with IN/OUT stepping the pages; only the entry key differs (IN/OUT + PRESET instead of IN/OUT + STORE) and the store controller is CC 86 instead of CC 28 | documented; that the firmware shares code inferred |
| F2 | Audio runs at **46.875 kHz**, the DSP1000P's rate (its TMS57002 clocked for that rate), with 24-bit sigma-delta converters | documented; the relation inferred |
| F3 | Every parameter is a controller, 70–87, sent and received; program changes 0–49 pick presets 1–50; with store enable on, CC 86 stores the current settings to the preset its value names | documented |
| F4 | A bulk dump is sent from the `d` page with 2 and PRESET, and loaded with 1 and PRESET; the audio stops during a dump. The manual's own chart marks SysEx as neither sent nor received | documented |
| F5 | No custom firmware, emulator or teardown is known; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/dsp1424p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
