# MFB Tanzbär (mk1)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MFB, Ingenieurbüro Manfred Fricke, Berlin. Manfred Fricke died in June 2021 (reported: [CDM, 29 Jun 2021](https://cdm.link/2021/06/rip-berlin-synth-drum-machine-legend-manfred-frickes-of-mfb/)); owners have since reported that MFB no longer answers and has ceased operating (reported: [Elektronauts, Tanzbär mk1 thread](https://www.elektronauts.com/t/mfb-tanzbar-mk1/586?page=4)), and the mfberlin.de domain now carries an unrelated site (reported, 31 Dec 2026) |
| I2 | Model(s) covered | the **Tanzbär** analogue drum computer of 2013 (called mk1 here): 14 drum tracks, two note tracks with CV/gate and two simple synth voices, 144 patterns. Not the Tanzbär Lite (2016) or the [Tanzbär 2](https://wiki.jamtronix.com/tanzbar-2/index.md) (2018), which are different machines |
| I3 | Firmware studied | none read. No version number is printed in the manual, and no update file is public: owners report MFB sent it on request (reported) |
| I4 | Units examined | none: nothing was sent to a unit |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2013: shown at Musikmesse in April 2013 (reported: [MusicRadar](https://www.musicradar.com/news/tech/musikmesse-2013-new-mfb-dominion-1-analogue-synth-and-tanzbar-drum-machine-573480)), shipping from July 2013 (reported: [Matrixsynth, 10 Jul 2013](https://www.matrixsynth.com/2013/07/mfb-tanzbar-now-shipping.html)); the manual's file is dated Sep 2013 (documented) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | not known; the CPU is not identified ([hardware.md](https://wiki.jamtronix.com/tanzbar/hardware/index.md#H1)) |
| I10 | Update path | a USB cable soldered onto the main board, then the maker's tool (reported); no SysEx route ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar/boot-and-firmware/index.md#U1)) (reported: [Sound On Sound, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar)) |
| I11 | Tools to start with | not known; an Atmel USB driver used for updates hints at an Atmel part ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar/boot-and-firmware/index.md#U2)) (inferred) |
| I12 | Hazards | received SysEx always overwrites the current pattern bank; no setting gates it ([midi-documented.md](https://wiki.jamtronix.com/tanzbar/midi-documented/index.md#R5)) (documented); Setup 7 clears the bank, Setup 10 resets the global settings ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar/boot-and-firmware/index.md#K1)) (documented) |
| I13 | How a custom build gets in | not known; the update route needs the case open and a soldered USB cable ([boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar/boot-and-firmware/index.md#U1)) (reported); no image or loader format is public |
| I14 | Memory | 144 patterns: three sets (A, B, C) of three banks of 16; set A holds the factory patterns (documented) |
| I15 | Processor | not identified: no document, photo or teardown found names it (see [hardware.md](https://wiki.jamtronix.com/tanzbar/hardware/index.md#H1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of the manual: fixed channels, the note map, the CC chart (p. 30), clock, the bank dump | [midi-documented.md](https://wiki.jamtronix.com/tanzbar/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the 114,848-byte bank dump's format is not published and nobody is reported to have decoded it | [midi-undocumented.md](https://wiki.jamtronix.com/tanzbar/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the sockets, the CV/gate interface and the voice list from the manual; no chip is identified | [hardware.md](https://wiki.jamtronix.com/tanzbar/hardware/index.md) |
| S4 | Boot and firmware update | no power-on keys documented; the setup menu's resets; the soldered-USB update as a reviewer and owners report it | [boot-and-firmware.md](https://wiki.jamtronix.com/tanzbar/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the pattern memory and the bank dump's size; no byte layout | [file-formats.md](https://wiki.jamtronix.com/tanzbar/file-formats/index.md) |
| S6 | Menu map | the modes, the shift functions and the ten setup functions, from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tanzbar/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Bank dump: Shift + Dump (step 9) sends the current bank of 16 patterns as SysEx, 114,848 bytes.** Reception is always on and replaces the current bank without asking; a bad transfer makes every step light flash red. The byte layout is not published | documented ([Tanzbär user manual](https://r2.gear4music.com/media/21/210442/download_210442.pdf), p. 25) |
| F2 | **MFB's SysEx maker ID is `00 21 0B`**, as two independent decodes of its later machines show ([Windfisch/tanzmaus-reversing](https://github.com/Windfisch/tanzmaus-reversing) for the Tanzmaus, [linuxbender/tanzbaer-2-app](https://github.com/linuxbender/tanzbaer-2-app) for the Tanzbär 2). That the mk1 dump uses it too is not checked | reported; for the mk1 inferred |
| F3 | Channels are fixed: note track CV1 on channel 1, CV2/3 on 2, the drums on 3 (notes 36–49), and every CC on **channel 10**, received only at **MIDI In 1**; MIDI In 2 takes clock only. A learn function can move the drum notes to other notes and a channel 3–16 | documented (manual p. 24–25, 30) |
| F4 | **Updates need a USB cable soldered onto the main board**; there is no SysEx update | reported ([Sound On Sound, Nov 2013](https://www.soundonsound.com/reviews/mfb-tanzbar)) |
| F5 | The update is reported to have used an **Atmel USB driver and a Java program**, with the file sent by MFB on request rather than posted; that the CPU is an Atmel part with USB is only a guess from this | reported ([Gearspace, MFB Tanzbär thread](https://gearspace.com/board/electronic-music-instruments-and-electronic-music-production/865929-mfb-tanzbar.html)); CPU inferred |
| F6 | No power-on keys are documented. The setup menu (Shift + step 16) has a factory reset of the global settings (step 10, patterns kept) and a clear of the current bank (step 7, pressed twice) | documented (manual p. 28–29) |
| F7 | A CV/gate interface on the top panel: CV1 (lead pitch), CV2 (bass pitch), CV3 (bass filter), two gates, and Sync and Start sockets that are inputs or outputs, all at 3 V. The clock out carries the shuffle and can be divided by the scale setting | documented (manual p. 8, 26–27) |

Related: the [Tanzbär 2](https://wiki.jamtronix.com/tanzbar-2/index.md) and the [Tanzmaus](https://wiki.jamtronix.com/tanzmaus/index.md), MFB's later drum machines.

## Sources

[sources.md](https://wiki.jamtronix.com/tanzbar/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
