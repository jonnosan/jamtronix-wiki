# MFB Tanzmaus

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MFB, Ingenieurbüro Manfred Fricke, Berlin. Manfred Fricke died in June 2021 (reported: [CDM, 29 Jun 2021](https://cdm.link/2021/06/rip-berlin-synth-drum-machine-legend-manfred-frickes-of-mfb/)); owners have since reported that MFB no longer answers and has ceased operating (reported: [Elektronauts, Tanzbär mk1 thread](https://www.elektronauts.com/t/mfb-tanzbar-mk1/586?page=4)), and the mfberlin.de domain now carries an unrelated site (reported, 31 Dec 2026) |
| I2 | Model(s) covered | the **Tanzmaus** drum computer: five analogue instruments (bass drum, snare, rim shot, clap, tom) and two sample instruments with 16 samples each, a 64-pattern step sequencer with per-step sounds and five LFO tracks |
| I3 | Firmware studied | **1.63**, decoded here from MFB's update file to the same image the published decoder gives, and read for its vector table and CPU ([sources.md](https://wiki.jamtronix.com/tanzmaus/sources/index.md#firmware-builds-read)); 1.6 to 1.63 were first decoded by [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md) (reported) |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2016: shown at NAMM in January 2016 (reported: [Synthtopia, 1 Feb 2016](https://www.synthtopia.com/content/2016/02/01/mfb-tanzmaus-tanzbar-lite-analog-drum-machines-2016-namm-show/)), after a preview in August 2015 (reported: [Matrixsynth](https://www.matrixsynth.com/2015/08/new-mfb-tanzmaus-analogue-drumcomputer.html)); the manual is dated ©2015, its file Jan 2016 (documented) |
| I8 | Latest official firmware | 1.63 (written v1_6.3 by owners), in MFB's update package on its old site (reported: [Elektronauts, post 85](https://www.elektronauts.com/t/mfb-tanzmaus/13803/85); [the maker's file, archived](https://web.archive.org/web/20190428161354/http://mfberlin.de/wp-content/sysex/mfb%20tanzmaus%20update.rar)) |
| I9 | Program storage | the internal flash of an STM32F303CC, by a board photo (reported); behind a loader the OS file doesn't carry ([B3](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md#B3)) (reported) |
| I10 | Update path | an OS `.syx` over MIDI, from MFB's update package ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md#U1)) (reported); the manual gives no update procedure (documented) |
| I11 | Tools to start with | an ARM Cortex-M4 (Thumb-2) disassembler at `0x08000000`; [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs) has an OS-file decoder and notes (reported); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | a received bank dump overwrites the selected bank when stopped; nothing arms it ([midi-documented.md](https://wiki.jamtronix.com/tanzmaus/midi-documented/index.md#R6)) (documented); sample SysEx overwrites a slot ([X3](https://wiki.jamtronix.com/tanzmaus/midi-undocumented/index.md#X3)) (reported) |
| I13 | How a custom build gets in | MFB's update route: steps 1 and 16 held at power-on, then a `.syx`; its frame and checksum are decoded ([U1](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md#U1), [U3](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md#U3)) (documented; reported); untried |
| I14 | Memory | 64 patterns (four banks of 16; bank 1 MFB's), 32 sample slots (two instruments × 16) (documented) |
| I15 | Processor | STMicroelectronics STM32F303CCT6 (Cortex-M4F, LQFP48), with two Adesto SPI DataFlash chips for samples, from a board photo ([H1](https://wiki.jamtronix.com/tanzmaus/hardware/index.md#H1)) (reported: [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/pcb-visual-analysis.md)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the manual: the CC list, the received message types, the setup functions, the bank dump | [midi-documented.md](https://wiki.jamtronix.com/tanzmaus/midi-documented/index.md) |
| S2 | Undocumented MIDI | the **bank dump** (decoded by [Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)), the **sample upload** and the **OS file** (decoded by [francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs)), restated here; none checked by us | [midi-undocumented.md](https://wiki.jamtronix.com/tanzmaus/midi-undocumented/index.md) |
| S3 | Hardware and memory map | sockets from the manual; the CPU, memories and analogue parts from a board photo (reported) | [hardware.md](https://wiki.jamtronix.com/tanzmaus/hardware/index.md) |
| S4 | Boot and firmware update | the version display on setup step 16; the update loader's power-on keys (steps 1 and 16); OS 1.6 to 1.63, their file frame and the image's vector table | [boot-and-firmware.md](https://wiki.jamtronix.com/tanzmaus/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the bank dump's framing and pattern layout, the sample slots | [file-formats.md](https://wiki.jamtronix.com/tanzmaus/file-formats/index.md) |
| S6 | Menu map | play, manual trigger and record modes, the shift functions and the setup menu, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tanzmaus/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Bank dump: Shift + step 9 sends the current bank; a bank arriving while stopped overwrites the selected bank, with no arming.** On the wire it is 16 × (13 messages of 317 bytes + one of 84), each `F0 00 21 0B 00 03 00 00 seq [pattern] … F7`, the payload 7-bit packed and every byte bit-mirrored | documented (manual p. 37); the bytes reported ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)) |
| F2 | **Sample upload is `F0 00 21 0B 04 00 cmd`:** `06` picks the slot, `05` carries 24 twelve-bit samples with a page address and a 7-bit CRC, `07` ends; one-way, 22 ms apart, OS 1.6 or later, sequencer stopped in Play mode | reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/sysex.md), from the source of MFB's sample tool) |
| F3 | **The OS file is 52-byte `F0 00 21 0B 04 00 01` frames** with a 14-bit address and a 21-bit XOR-linear checksum, decoded for 1.6, 1.61, 1.62 and 1.63; the image runs from `0x08000000` and holds no flash-writing code, so the loader is separate and is not in the file | reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/firmware.md)) |
| F4 | **Firmware version on the panel: Shift + Setup (step 16), then step 16.** Two step lights show it: one of steps 1–6 for the whole number, one of 7–16 for the first decimal (steps 1 and 7 = 1.0) | documented (manual p. 36) |
| F5 | The CPU is reported as an **STM32F303CCT6** with an 8 MHz resonator, two Adesto SPI DataFlash chips (32 and 8 Mbit) for the samples, shift registers for keys and lights, an LM13700 and a TL064 in the audio path. The project's author says its notes were made with AI help and may hold errors | reported ([francoisromain/tanzmaus-specs](https://github.com/francoisromain/tanzmaus-specs/blob/main/reverse/pcb-visual-analysis.md)) |
| F6 | MIDI channels 1–9 are learned per instrument (setup 1); each instrument's CCs come on its own channel; program change 0–63 is received | documented (manual p. 35, 38) |
| F7 | MFB's maker ID `00 21 0B` is confirmed by two independent decodes: the Tanzmaus bank dump ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing)) and the Tanzbär 2 sample transfer ([linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app)) | reported |
| F8 | **OS 1.63 read**: the OS file's checksum is confirmed on every frame of four versions; the receiver also takes command `02`, a bulk-data loader using the sample upload's CRC, and `04`, which does nothing; the unit never replies to SysEx, Identity Request included ([X8](https://wiki.jamtronix.com/tanzmaus/midi-undocumented/index.md#X8), [X9](https://wiki.jamtronix.com/tanzmaus/midi-undocumented/index.md#X9)) | code |

Related: the [Tanzbär](https://wiki.jamtronix.com/tanzbar/index.md) (2013) and the [Tanzbär 2](https://wiki.jamtronix.com/tanzbar-2/index.md) (2018), MFB's larger drum machines.

## Sources

[sources.md](https://wiki.jamtronix.com/tanzmaus/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
