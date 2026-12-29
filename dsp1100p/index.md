# Behringer Feedback Destroyer Pro DSP1100P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer International GmbH, Willich, Germany (now Music Tribe) (documented: the [user's manual](https://archive.org/details/manual_DSP1100P_OM_BEHRINGER_EN)) |
| I2 | Model(s) covered | the **Feedback Destroyer Pro DSP1100P** (1998), a 1U two-channel automatic feedback suppressor and 2 × 12-band parametric EQ with 10 presets and MIDI, with 20-bit converters (documented). Its successor the DSP1124P has 24-bit converters and the same controls and MIDI table; both run at the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md)'s 46.875 kHz, and the DSP1100P's manual appeared the same month as the DSP1000P's (documented; the family relation inferred) |
| I3 | Firmware studied | none: **no dump is public anywhere we checked** on 29 Dec 2026: not in the Internet Archive's [vintage-synth-firmware-collection](https://archive.org/details/vintage-synth-firmware-collection) (972 files, none for this model), not in [MAME](https://github.com/mamedev/mame) (no driver), not on Behringer's [product page](https://www.behringer.com/en/products/0822-AAH) (its one firmware file is named for the DSP9024), and not in an archive.org search for "DSP1100P" (manuals only). No address appears in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1998: the user's manual is version 1.0 of October 1998 (documented) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; very probably a program EPROM, as on the DSP1000P and the DSP1124P (inferred); presets in memory that needs no battery (documented); see [V1](https://wiki.jamtronix.com/dsp1100p/boot-and-firmware/index.md#V1) |
| I10 | Update path | None documented beyond the manual's claim that the system software can be updated (documented); a chip change, as on its relatives ([U1](https://wiki.jamtronix.com/dsp1100p/boot-and-firmware/index.md#U1), inferred) |
| I11 | Tools to start with | not known; if the board is the DSP1000P's kind, 8051 disassembly and TMS57002 cores, as in [that folder](https://wiki.jamtronix.com/dsp1000p/index.md#I11) (inferred); a dump is needed first |
| I12 | Hazards | Store enable lets CC 18 overwrite presets (documented); FILTER SELECT + STORE at power-on resets all ten presets (documented, [K1](https://wiki.jamtronix.com/dsp1100p/boot-and-firmware/index.md#K1)); a received bulk dump replaces memory ([TC1](https://wiki.jamtronix.com/dsp1100p/menu-map/index.md#TC1)) |
| I13 | How a custom build gets in | A replacement program EPROM, if it is socketed (inferred); read and keep the original first, since no copy is public; see [U2](https://wiki.jamtronix.com/dsp1100p/boot-and-firmware/index.md#U2) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Behringer documents: channel, omni, five controller modes, four program-change modes, CCs 10–19 for every filter parameter, store enable (CC 18), program change 0–9, bulk dump send and receive | [midi-documented.md](https://wiki.jamtronix.com/dsp1100p/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the DSP1000P's undocumented SysEx set is a lead to try | [midi-undocumented.md](https://wiki.jamtronix.com/dsp1100p/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O, converters, sample rate and panel from the manual; two 24-bit DSPs and 4580 op-amps documented; no chip identified | [hardware.md](https://wiki.jamtronix.com/dsp1100p/hardware/index.md) |
| S4 | Boot and firmware update | the factory-reset keys; no image public; no update procedure | [boot-and-firmware.md](https://wiki.jamtronix.com/dsp1100p/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | ten presets of 24 filters in nonvolatile memory; dump layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dsp1100p/file-formats/index.md) |
| S6 | Menu map | complete from the manual: the preset page, the filter keys and the six-page MIDI menu; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/dsp1100p/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **No firmware dump is public**: the firmware collection has its successor the DSP1124P's 1.4 and three other DSP siblings' images, but nothing for the DSP1100P; MAME has no driver; Behringer's product page lists one firmware file, named for a different model, the DSP9024 | reported (the collection, MAME); documented (Behringer's page); inferred (that the file is not for this unit, by its name; not downloaded) |
| F2 | **Two 24-bit DSPs**, one per channel engine by the manual's description, with 20-bit converters at 46.875 kHz, the DSP1000P's TMS57002 rate | documented; the relation inferred |
| F3 | **The MIDI menu matches the [DSP1000P's](https://wiki.jamtronix.com/dsp1000p/menu-map/index.md) page for page**: IN/OUT + STORE opens it; channel `c`, omni `O`, controller mode `C` (0–4), program-change mode `P`, store enable `S`, dump `d` 0/1/2 | documented; that the firmware shares code inferred |
| F4 | **The controller table is the DSP1124P's exactly**: CC 10 selects a filter, 11–16 set its mode, engine, frequency, fine tune, bandwidth and gain, 17 the feedback threshold, 18 stores, 19 sets the bypass | documented |
| F5 | The manual calls the design "software-upgradeable" and says a PC editor was being written; no update procedure is given | documented |
| F6 | No custom firmware, emulator or teardown is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026) | reported |

Related: DSP1124P, its successor; [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md), the firmware-read sibling of the same
year.

## Sources

[sources.md](https://wiki.jamtronix.com/dsp1100p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
