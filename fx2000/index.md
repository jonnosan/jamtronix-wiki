# Behringer Virtualizer 3D FX2000

A 1U dual-engine multi-effects processor: 71 algorithms (reverbs, delays, modulation, pitch, dynamics, filters, amp
and lo-fi, vocoder, sampler, two-effect combinations), 100 factory and 100 user presets. It follows the
[DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md) Virtualizer Pro, with the same 71-effect count and the same MIDI controller map, but **the
unit opened here is a different design**: an ST STM32F10x ARM controller and a Freescale DSP56300-family DSP, with no
EPROM. The controller's flash was read from a unit over its debug port and decompiled off line: a MIDI update
loader, the application, and the DSP's program inside the controller's flash. This folder is the manual's MIDI
restated, what the code shows, a few things tried on one unit, and its board.

## The device

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe) (documented) |
| I2 | Model(s) covered | the Virtualizer 3D FX2000 (documented); product number 0828-AAG (documented, the 2023 quick start guide) |
| I3 | Firmware studied | the controller's whole 256 KB flash, **built September 2009**, read from a unit and decompiled off line: the loader, the application and the DSP program it carries ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#firmware-builds-read)). The DSP56300 program has since been disassembled with a dedicated DSP56300 toolchain, and its memory map read from a running unit. All firmware addresses in this folder are for that image, with the flash at `0x08000000` |
| I4 | Units examined | one unit, made in 2016 (board date code 1610): over MIDI and audio on 28–30 Nov 2026 (program changes, bypass), and opened unpowered on 24 Dec 2026 to read its chips from photographs and check a few pins with a meter; on 30 Dec 2026 its controller's flash was read over SWD, three equal reads. On 31 Dec 2026 a modified application was flashed through the MIDI update loader (held open by EDIT + SETUP at power-on) and used to read the DSP's memory on the running unit and to host-load and run a test overlay on the DSP; the stock presets were recalled afterward |
| I5 | Findings as of | 31 December 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | not found; the program's build string is dated September 2009 (code) |
| I8 | Latest official firmware | none issued (inferred: no update or image found on Behringer's site or anywhere else, searched 16 Dec 2026); the build read here is from September 2009 (code) |
| I9 | Program storage | The STM32F103's on-chip flash: loader, application and the DSP's program (code); user presets and settings in its top seven pages (code) ([F1](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#F1)) |
| I10 | Update path | A MIDI update loader in the bottom 8 KB of flash, held at power-on by EDIT + SETUP (code); Behringer issued no update file (inferred) ([U1](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's `ARM:LE:32:Cortex` on the flash image at `0x08000000`, with our [labels](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/fx2000/ghidra-labels.csv) (code: [Ghidra quick start](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#ghidra-quick-start)); an STM32F1 emulator such as [Renode's stm32f103 platform](https://github.com/renode/renode/blob/master/platforms/cpus/stm32f103.repl); for the DSP, the DSP56300-family core in [dsp56300/dsp56300](https://github.com/dsp56300/dsp56300) (reported); Ghidra has no DSP563xx module (inferred) |
| I12 | Hazards | Test mode, factory restore and a completed update erase the user presets: back up first; the undocumented test mode (EFFECT + COMPARE at power-on) rewrites the user presets and settings when it ends (code), as do STORE + PRESET at power-on (documented) and a completed firmware update (code); back up one dump frame per preset ([F1](https://wiki.jamtronix.com/fx2000/file-formats/index.md#F1)); dump receive and CC 112 with STOR on overwrite presets without asking (documented); on the board, taking the controller's read protection off erases its flash (documented: ST PM0075, [U12](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U12)) |
| I13 | How a custom build gets in | Through the MIDI update loader, in 321-byte packets checked by the STM32's own CRC32 (code); a modified application flashed this way runs on the controller, and through it custom DSP code can be host-loaded and run on the DSP (measured 31 Dec 2026); the DSP's program is in the same image in a known framing, and its per-algorithm overlay interface is decoded ([E9](https://wiki.jamtronix.com/fx2000/hardware/index.md#E9), [U9](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U9)) |
| I14 | Presets | 100 factory (I.001–I.100) and 100 user (U.001–U.100), on 71 algorithms (documented; measured 30 Nov 2026, the numbering) |
| I15 | Processor | an ST STM32F10x high-density part with 256 KB of flash, by its marking an STM32F103RC (ARM Cortex-M3) and a Freescale DSPB56364 audio DSP (measured 24 Dec 2026: the markings; measured 30 Dec 2026: the controller's ID code and flash size, over SWD; inferred: the 3 of F103) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete as the manual has it: program change, CC 0 and 102–116, a SysEx dump with no bytes given; the code agrees on every controller; where the unit differs, including a dump of one preset, not the whole memory | [midi-documented.md](https://wiki.jamtronix.com/fx2000/midi-documented/index.md) |
| S2 | Undocumented MIDI | read from the code: no SysEx command set at all, no remote panel; the dump frame decoded; the loader's update stream | [midi-undocumented.md](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips of one opened unit; the flash map and the DSP's load path from the code; the DSP56364's own memory map, overlay call ABI and audio I/O read live and from its disassembly; the debug header X25 | [hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md) |
| S4 | Boot and firmware update | the MIDI update loader decoded from the code; three power-on key pairs, two undocumented; a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | no removable media; the dump frame and the flash region holding the presets, from the code | [file-formats.md](https://wiki.jamtronix.com/fx2000/file-formats/index.md) |
| S6 | Menu map | every page, from the manual; the SETUP entry details inferred. No script navigation, but every preset parameter and four settings have controllers | [menu-map.md](https://wiki.jamtronix.com/fx2000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Not the DSP2024P's design.** The unit opened (made in 2016) has an ST STM32F103RC controller (ARM Cortex-M3; the 3 inferred) and a Freescale DSPB56364 DSP, with a 2 MB ISSI DRAM and a CoolAudio V4220M codec. There is no EPROM, socket or 8051, and no TMS57002. So the DSP1000P and DSP2024P findings (the data-line scramble, the 8051 code, the undocumented SysEx set) can't be carried over ([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md)) | measured 24 and 30 Dec 2026; code |
| F2 | **Everything is in the controller's flash**: an 8 KB write-protected MIDI update loader, the application (80 pages of 2 KB, with its own CRC32), the DSP56364's program inside the application, and the user presets and settings in the top seven pages ([memory map](https://wiki.jamtronix.com/fx2000/hardware/index.md#memory-map)) | code |
| F3 | **The DSP is loaded by the controller** over SPI into the DSP's host interface: a resident kernel, then one of about 29 overlays per algorithm; parameters go over the same link ([E1 to E4](https://wiki.jamtronix.com/fx2000/hardware/index.md#E1)) | code; inferred (the DSP side of the link) |
| F4 | **No SysEx command set.** The program parses no incoming SysEx by command byte; the only SysEx is the panel's DUMP and DR.EN, and the DUMP sends **one preset and the settings** per frame, not the whole memory the manual describes ([X1, X2](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md#X1), [D6](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D6)) | code; not tried on a unit |
| F5 | **An undocumented test mode, EFFECT + COMPARE at power-on, that erases**: it tests flash, RAM, DSP, display, keys, knobs and audio, then rewrites the user presets and settings as the factory restore does. EDIT + SETUP at power-on holds the update loader ([B2, B3](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#B2)) | code; not tried on a unit |
| F6 | **No remote panel**: nothing over MIDI reads the display or presses a key, in the loader or the application ([X4](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md#X4)) | code |
| F7 | **Program change *n* recalls preset *n* + 1**, shown 001–100; the manual's text numbers the banks 000–100, its controller table 001–100 ([D1](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D1)) | measured 30 Nov 2026; documented |
| F8 | **Bypass with the output set to EXTN gives silence**, not the dry signal, and the bypass state survives program changes ([D2, D3](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D2)) | measured 28 and 30 Nov 2026 |
| F9 | **A program change mutes the output for about 100–200 ms** ([D4](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D4)) | measured 30 Nov 2026 |
| F10 | **No MIDI clock and no tap tempo**: the chart has clock and real-time commands as neither sent nor recognised, and the receive parser drops every real-time byte; delay times are set in seconds, so a tempo-matched delay means sending its Edit CCs (103–108) | documented; code |
| F11 | **X25 is the controller's SWD port**: SWCLK, SWDIO and ground on three of its pins, on 2.54 mm pitch ([X25](https://wiki.jamtronix.com/fx2000/hardware/index.md#the-x25-header)) | measured 30 Dec 2026 |
| F12 | **The same 46.875 kHz sample rate** as the TMS57002-based DSP1000P, DSP2024P and DSP1424P, on a different DSP ([BB6](https://wiki.jamtronix.com/fx2000/hardware/index.md#BB6)) | documented |
| F13 | **The DSP56364 is now mapped and runs code of one's own.** Its program was disassembled (Ghidra has no DSP563xx module, so a separate DSP56300 toolchain); its memory was read on a running unit — audio input at X `0x2004`/`0x2005`, output bus Y `0x40f2`/`0x40ea` ([E7, E8](https://wiki.jamtronix.com/fx2000/hardware/index.md#E7)). The kernel runs each algorithm as a per-block subroutine at `P:0x021f` ending in `rts`, the stock default being `nop; rts` ([E9](https://wiki.jamtronix.com/fx2000/hardware/index.md#E9)) | measured 31 Dec 2026; code |
| F14 | **Custom code runs on both processors.** A modified controller application flashed through the MIDI update loader runs on the STM32 (the loader checks only the CRC32). Through such an application the DSP's memory was read live and a minimal pass-through overlay host-loaded to the DSP and run in place of a stock algorithm — the output changing, then restored by recalling the preset ([E10](https://wiki.jamtronix.com/fx2000/hardware/index.md#E10), [modified firmware](https://wiki.jamtronix.com/fx2000/hardware/index.md#logical-modified-firmware)) | measured 31 Dec 2026 |

## Files

- [midi-documented.md](https://wiki.jamtronix.com/fx2000/midi-documented/index.md) — the documented MIDI, and where the unit differs
- [midi-undocumented.md](https://wiki.jamtronix.com/fx2000/midi-undocumented/index.md) — what the code adds: no SysEx commands, the dump frame, the update stream
- [hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md) — the chips, the X25 header, the flash map, the DSP's load path
- [boot-and-firmware.md](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md) — the flash layout, power-on keys, the update loader, a Ghidra quick start
- [file-formats.md](https://wiki.jamtronix.com/fx2000/file-formats/index.md) — the dump frame and where presets are stored
- [menu-map.md](https://wiki.jamtronix.com/fx2000/menu-map/index.md) — the panel states and moves
- [sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md) — documents, the image read, tools
- [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/fx2000/ghidra-labels.csv) — our names for the image's routines, tables, RAM and I/O

## Sources

[sources.md](https://wiki.jamtronix.com/fx2000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
