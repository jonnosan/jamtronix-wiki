# Korg SQ-1 (step sequencer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | SQ-1 (2015): a 2 × 8-step analog-style step sequencer with two CV/gate outputs, sync in and out, MIDI OUT on a 3.5 mm jack and USB-MIDI. Not the SQ-1 mkII announced in Dec 2026, which adds MIDI IN and transpose (reported in the music press) |
| I3 | Firmware studied | **none read.** The firmware is inside the microcontroller's own flash, and Korg has never published an SQ-1 update; this folder has no addresses |
| I4 | Units examined | one SQ-1, on 24 Dec 2026: the two documented identification queries over USB, and its clock received. Not opened |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2015 (documented: [Korg](https://www.korg.com/jp/news/2015/0122/)) |
| I8 | Latest official firmware | none issued (documented: [Korg](https://www.korg.com/us/support/download/product/0/436/)) |
| I9 | Program storage | The FM3 microcontroller's own flash (reported: [Auxren](https://www.auxren.com/2015/08/inside-korg-sq1.html)); the part number, and so the flash size, is not published ([C1](https://wiki.jamtronix.com/sq-1/hardware/index.md#C1), [U3](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U3)) |
| I10 | Update path | None issued: the manual names USB, but no update was ever released (documented); how an update would start is not documented ([U1, U2](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Not known: no image has been read; getting one needs the case open, over SWD or the FM3's serial boot ROM (inferred, [F7](#F7), [U3](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U3)) |
| I12 | Hazards | Flash security, if set, yields only to a chip erase that destroys the firmware (reported: [Infineon developer forum](https://community.infineon.com/t5/Legacy-microcontrollers/Unlocking-flash-after-security-is-enabled/td-p/239518)); no published image exists to restore from (inferred, [U4](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U4), [U6](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U6)) |
| I13 | How a custom build gets in | Over SWD or the FM3's serial boot ROM, case open (inferred); untried; with no published image there is no official way back to stock ([U3](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U3), [U6](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md#U6)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Korg's MIDI implementation (rev 1.00), chart and FAQ, restated | [midi-documented.md](https://wiki.jamtronix.com/sq-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; none looked for in code (no firmware read) | [midi-undocumented.md](https://wiki.jamtronix.com/sq-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the CPU family and the boards from a published teardown; no memory map | [hardware.md](https://wiki.jamtronix.com/sq-1/hardware/index.md) |
| S4 | Boot and firmware update | where the firmware lives, the update path the manual names, why no image exists, how the chip could be read | [boot-and-firmware.md](https://wiki.jamtronix.com/sq-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | none: patterns live on the knobs, settings in internal memory, nothing is stored or dumped | [file-formats.md](https://wiki.jamtronix.com/sq-1/file-formats/index.md) |
| S6 | Menu map | complete at the level of LED pages, from the manual and FAQ; a script can start and stop it and play its CV outputs, but not change pages | [menu-map.md](https://wiki.jamtronix.com/sq-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The CPU is a **Cypress/Spansion FM3**, a 32-bit ARM Cortex-M3 microcontroller ([Auxren, "Inside the Korg SQ1"](https://www.auxren.com/2015/08/inside-korg-sq1.html)). The exact part number has not been published | reported |
| F2 | **No SQ-1 firmware update has ever been published**, although the manual names USB as the update path. The "System Updater 1.01" listed under the *MS-20M Kit + SQ-1* bundle updates the MS-20M module only ([betterfirmware's SQ-1 note](https://github.com/ericdahl-dev/betterfirmware/blob/main/research/devices/korg-sq1.md) opened it) | documented (download pages, checked 22 Dec 2026); reported (what the bundle file is) |
| F3 | The documented MIDI is small and, as far as anyone has found, complete: notes and clock out only while it is clock master; notes, clock and two CCs in over USB; Identity Request and Korg's Search Device. **No SysEx for patterns or settings**: there is nothing to dump | documented |
| F4 | Notes received over USB drive the CV/gate outputs: the SQ-1 doubles as a **two-voice USB-MIDI-to-CV converter** whenever its own sequence is not running | documented |
| F5 | Pattern data is the knob positions and button states on the panel; nothing to back up, no file format | documented; inferred (no store) |
| F6 | The only documented power-on combination opens the global settings; **no update, test or factory mode is known** | documented; inferred (none reported) |
| F7 | Reading the firmware needs the case open: the FM3's SWD debug port or its serial boot ROM. Whether Korg set the chip's flash security, which would block both short of a full erase, is not known | inferred |

## Sources

[sources.md](https://wiki.jamtronix.com/sq-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
