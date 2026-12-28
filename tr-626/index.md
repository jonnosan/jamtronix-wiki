# Roland TR-626 and TR-505

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the **TR-626** Rhythm Composer (30 PCM voices, eight outputs, M-128D memory card, tape and MIDI) and its smaller predecessor the **TR-505** (16 voices, one stereo output, no card). Both use the voice circuit of the [TR-707](https://wiki.jamtronix.com/tr-707/index.md): a Hitachi 6301-family CPU feeding the MB63H114 address counter. Where the two differ, the row says which |
| I3 | Firmware studied | none read. Both programs are inside the CPU: TR-505 version 1.0 and 1.1 (mask ROM), TR-626 three CPU parts (one-time PROM, later mask ROM), from Roland's service notes. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp) marks the TR-505's program as not dumped, but an archive of EPROM images lists a file named as TR-505 firmware, not checked (reported); none is known for the TR-626 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | TR-626 1987 (documented: [TR-626 service notes, Sep 1987](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf); reported late 1987 by [Sound On Sound, Nov 1998](https://www.soundonsound.com/reviews/roland-tr626)); TR-505 1986 (documented: [TR-505 service notes, June 1986](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)) |
| I8 | Latest official firmware | TR-505: version 1.1, units from serial 690700 (documented: [TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)). TR-626: the program of CPU part 15179268, also in mask-ROM part 15179271 (serial 823200 on), which adds SysEx (documented: [TR-626 service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)); no version number found |
| I9 | Program storage | Inside the CPU: a one-time PROM on early units, mask ROM later (documented); HD63701Y0 then HD6301Y0 ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#V3)); TR-505: mask ROM ([V1](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#V1)) (documented) |
| I10 | Update path | A new CPU; there is no loader, and Roland's service part for every TR-626 is the mask-ROM CPU 15179271 ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#U1)) (documented) |
| I11 | Tools to start with | not known; no checked dump of either program is known ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#firmware-images)) (reported); [MAME's TR-505 driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp) is a skeleton without the program (reported) |
| I12 | Hazards | MODE + PATTERN GROUP A at power-on erases all memory (documented); patterns, tracks and settings ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#K1)); received data sets replace memory bank 1 ([midi-documented.md](https://wiki.jamtronix.com/tr-626/midi-documented/index.md#R6)) (documented); TR-505 test 3 erases RAM ([T3](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#T3)) (documented) |
| I13 | How a custom build gets in | A CPU programmed with a build of your own [inferred]; the program changes only with the CPU ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#U1)) (documented); untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for both: Roland's implementations and charts restated, with the TR-626's SysEx data set (model `1D`) | [midi-documented.md](https://wiki.jamtronix.com/tr-626/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the layout within the TR-626's `00 20`–`2D 10` is not published, and no program has been read | [midi-undocumented.md](https://wiki.jamtronix.com/tr-626/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, sound path and sound-ROM layout from the service notes and [HKA Design](https://hkadesign.org.uk/tr626expansion.html); the CPU's memory map not found | [hardware.md](https://wiki.jamtronix.com/tr-626/hardware/index.md) |
| S4 | Boot and firmware update | power-on keys for both; the TR-505's **service test mode**; the TR-626's three CPU parts and what changed | [boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage media, the TR-626 bulk dump's address range, the sound-ROM layout; pattern bytes not decoded | [file-formats.md](https://wiki.jamtronix.com/tr-626/file-formats/index.md) |
| S6 | Menu map | modes, the MIDI pages, the SysEx transfer and the TR-505 test mode, from the manuals and service notes; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tr-626/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The TR-626 has a SysEx bulk transfer, but only on later units.** CPU part 15179270 (units up to serial 800199) lacks it; part 15179268 (820200–823199) and the mask-ROM part 15179271 (823200 on) add SysEx send and receive and a Song Position sent when a bar is chosen from the keys | documented ([TR-626 service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)) |
| F2 | The TR-626 bulk transfer is Roland's one-way **DT1** (`12`), model ID **`1D`**, device ID the basic channel, two-byte addresses `00 20` to `2D 10`: patterns, tracks and each voice's level and pitch, of memory bank 1 only. There is no request message; sender and receiver are each started by hand from the MIDI pages (`Esc t`, `Esc r`) | documented ([TR-626 service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf); [TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf)) |
| F3 | **TR-505 service test mode: hold CLEAR and INST/METRO at power-on.** The LCD shows the test program's version (1.0 or 1.1); main keys 1–10 run ten tests (switches, LCD, RAM, MIDI loop, tape out, tape in, footswitch, factory preset load, tempo knob, level DAC). Test 3 erases memory | documented ([TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf)) |
| F4 | Power-on keys: **MODE + PATTERN GROUP A** initialises everything on both models; on the TR-626, **LEVEL** held at power-on resets only each voice's level and pitch. [Polynominal](https://www.polynominal.com/roland-tr626/) gives TRACK 1 + MODE for the TR-626 instead | documented ([TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf), [TR-505 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-505_OM.pdf)); the other key pair reported |
| F5 | Samples are **8-bit linear PCM at 25 kHz**, played through the TR-707's MB63H114 address counter. The TR-626 adds a gate array (MB671189) that clocks each channel at its own rate, which is how its ±7 pitch steps work, and its 256 KB sound ROM has address lines 6 and 8 swapped | documented (service notes); reported ([HKA Design](https://hkadesign.org.uk/tr626expansion.html), [ostrich-7765's TR-626 analysis](https://github.com/Helge666/ostrich-not-emu/blob/main/instruments/ostrich-7765/analysis/TR-626.md)) |
| F6 | The TR-626 sends a fixed velocity for each accent step: -3 to +3 give 18, 25, 35, 48, 66, 91 and 127. A received note's velocity replaces the voice's level setting | documented ([TR-626 service notes](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf)) |
| F7 | No program dump of the TR-626 is known, and the TR-505's is uncertain: a file named as its firmware is in an archive of EPROM images, unchecked; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp) has only a TR-505 skeleton with the sound ROM, and there is no TR-626 driver. The sounds can be played from ROM images by [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765) | reported |

Related: the [TR-707](https://wiki.jamtronix.com/tr-707/index.md), whose voice board both models reduce to a few chips (its service notes are the reference the TR-505 and TR-626 notes point to), and the [TR-808](https://wiki.jamtronix.com/tr-808/index.md), [TR-909](https://wiki.jamtronix.com/tr-909/index.md) and [TR-606](https://wiki.jamtronix.com/tr-606/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/tr-626/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
