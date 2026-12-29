# Behringer Virtualizer 3D FX2000

A 1U dual-engine multi-effects processor: 71 algorithms (reverbs, delays, modulation, pitch, dynamics, filters, amp
and lo-fi, vocoder, sampler, two-effect combinations), 100 factory and 100 user presets. It follows the
[DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md) Virtualizer Pro, with the same 71-effect count and the same MIDI controller map, but **the
unit opened here is a different design**: an ST STM32F10x ARM controller and a Freescale DSP56300-family DSP, with no
EPROM. No FX2000 firmware has been read: no image exists in public and the unit's own was not read. This folder is
the manual's MIDI restated, a few things tried on one unit, and its board.

## The device

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) (documented) |
| I2 | Model(s) covered | the Virtualizer 3D FX2000 (documented); product number 0828-AAG (documented, the 2023 quick start guide) |
| I3 | Firmware studied | none: no image is published, and the unit's own program was not read; the version the unit reports was not read either. No firmware addresses in this folder |
| I4 | Units examined | one unit, made in 2016 (board date code 1610): over MIDI and audio on 28–30 Nov 2026 (program changes, bypass), and opened unpowered on 24 Dec 2026 to read its chips from photographs and check a few pins with a meter. No SysEx was sent to it |
| I5 | Findings as of | 29 December 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | not found |
| I8 | Latest official firmware | none issued (inferred: no update or image found on Behringer's site or anywhere else, searched 16 Dec 2026) |
| I9 | Program storage | Not known; most likely the STM32F10x controller's on-chip flash (inferred), as the opened board has no EPROM, socket or parallel flash (measured 24 Dec 2026); an 8-pin part, IC14, is unread ([F1](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#F1), [C5](https://wiki.jamtronix.com/fx2000/hardware/index.md#C5)) |
| I10 | Update path | None: Behringer issued no update (inferred); the documented SysEx carries presets and settings only (documented, [U1, U2](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's ARM Cortex (Thumb) setting, once an image exists (inferred); an STM32F1 emulator such as [Renode's stm32f103 platform](https://github.com/renode/renode/blob/master/platforms/cpus/stm32f103.repl); for the DSP, the DSP56300-family core in [dsp56300/dsp56300](https://github.com/dsp56300/dsp56300) (reported); the controller's map is ST's ([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md#memory-map), documented) |
| I12 | Hazards | Dump receive, CC 112 with STOR on, and STORE + PRESET at power-on overwrite presets (documented); none asks first ([TC1 to TC3](https://wiki.jamtronix.com/fx2000/menu-map/index.md#TC1)); on the board, taking the controller's read protection off erases its flash, the only copy of the program (documented: ST PM0075, [U4](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U4)) |
| I13 | How a custom build gets in | Not known; no update route exists (inferred); the controller's SWD port is the way to read it, and whether the empty header X25 carries it is not settled (documented, measured 24 Dec 2026: [X25](https://wiki.jamtronix.com/fx2000/hardware/index.md#the-x25-header), [U3 to U6](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U3)) |
| I14 | Presets | 100 factory (I.001–I.100) and 100 user (U.001–U.100), on 71 algorithms (documented; measured 30 Nov 2026, the numbering) |
| I15 | Processor | an ST STM32F10x (ARM Cortex-M3), probably an STM32F103RCT6, and a Freescale DSPB56364 audio DSP (measured 24 Dec 2026: the markings; inferred: the full controller part) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete as the manual has it: program change, CC 0 and 102–116, a whole-unit SysEx dump with no bytes given; four points where the unit differs | [midi-documented.md](https://wiki.jamtronix.com/fx2000/midi-documented/index.md) |
| S2 | Undocumented MIDI | none known: no firmware read, nothing undocumented sent to the unit | [midi-undocumented.md](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips of one opened unit, the controller's debug pins and fixed map from ST's documents; the empty header X25 not settled | [hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md) |
| S4 | Boot and firmware update | no update path; the factory-restore keys; where the program presumably is, and the read-protection hazard | [boot-and-firmware.md](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | no removable media; the stored presets and the dump not decoded | [file-formats.md](https://wiki.jamtronix.com/fx2000/file-formats/index.md) |
| S6 | Menu map | every page, from the manual; the SETUP entry details inferred. No script navigation, but every preset parameter and four settings have controllers | [menu-map.md](https://wiki.jamtronix.com/fx2000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Not the DSP2024P's design.** The unit opened (made in 2016) has an ST STM32F10x controller (ARM Cortex-M3, 64-pin LQFP) and a Freescale DSPB56364 DSP, with a 2 MB ISSI DRAM and a CoolAudio V4220M codec. There is no EPROM, socket or 8051, and no TMS57002. So the DSP1000P and DSP2024P findings (the data-line scramble, the 8051 code, the undocumented SysEx set) can't be carried over ([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md)) | measured 24 Dec 2026; inferred (what follows) |
| F2 | **No firmware anywhere.** Behringer issued no update and no image is published; the program is presumably in the controller's flash, readable only through its debug port, and only if read protection is off ([boot-and-firmware.md](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#firmware-update)) | inferred; documented (ST) |
| F3 | **Program change *n* recalls preset *n* + 1**, shown 001–100; the manual's text numbers the banks 000–100, its controller table 001–100 ([D1](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D1)) | measured 30 Nov 2026; documented |
| F4 | **Bypass with the output set to EXTN gives silence**, not the dry signal, and the bypass state survives program changes ([D2, D3](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D2)) | measured 28 and 30 Nov 2026 |
| F5 | **A program change mutes the output for about 100–200 ms** ([D4](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D4)) | measured 30 Nov 2026 |
| F6 | **No MIDI clock and no tap tempo**: the chart has clock and real-time commands as neither sent nor recognised, and no tempo parameter exists; delay times are set in seconds, so a tempo-matched delay means sending its Edit CCs (103–108) | documented; inferred |
| F7 | **An empty 2 × 5 header, X25, sits beside the controller**, with two grounds; it doesn't match the standard 10-pin Cortex debug layout, and the DSP's usual debug header has 14 pins, so what it carries is open ([X25](https://wiki.jamtronix.com/fx2000/hardware/index.md#the-x25-header)) | measured 24 Dec 2026; inferred |
| F8 | **The same 46.875 kHz sample rate** as the TMS57002-based DSP1000P, DSP2024P and DSP1424P, on a different DSP ([BB6](https://wiki.jamtronix.com/fx2000/hardware/index.md#BB6)) | documented |

## Files

- [midi-documented.md](https://wiki.jamtronix.com/fx2000/midi-documented/index.md) — the documented MIDI, and where the unit differs
- [midi-undocumented.md](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md) — nothing known yet; the open questions
- [hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md) — the chips seen, the X25 header, the controller's map
- [boot-and-firmware.md](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md) — where the program is, power-on keys, read protection
- [file-formats.md](https://wiki.jamtronix.com/fx2000/file-formats/index.md) — what it stores
- [menu-map.md](https://wiki.jamtronix.com/fx2000/menu-map/index.md) — the panel states and moves
- [sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md) — documents and tools

## Sources

[sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
