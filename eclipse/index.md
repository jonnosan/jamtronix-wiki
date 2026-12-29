# Eventide Eclipse

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Eventide Inc., Little Ferry, New Jersey (documented: [Eventide's Eclipse user manual](https://s3.amazonaws.com/com.eventide.downloads/Product+Manuals/EclipseUserManual.pdf)) |
| I2 | Model(s) covered | the **Eclipse**, a 1U Harmonizer-brand multi-effects processor with two effects blocks, about 100 algorithms, 24-bit converters at up to 96 kHz, AES/EBU, S/PDIF, optical and ADAT I/O, a CompactFlash slot and an RS-232 port (documented); sold from software 4 as the **Eclipse V4** (documented: [Eventide's product page](https://www.eventideaudio.com/rackmount/eclipsev4/)). One hardware design, by the manual; Eventide's 3.5 notes mention an audio fix for units built after August 2005 |
| I3 | Firmware studied | software V4.01's `system.exe`, read 29 Dec 2026: the whole DSP program, with the update kit's flash map ([sources.md](https://wiki.jamtronix.com/eclipse/sources/index.md#firmware-builds-read)); Eventide publishes V4.01, V3.51 and the bootloader on its [downloads pages](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-mac-win/), and an owner's [Internet Archive item](https://archive.org/details/eventide-eclipse-full-data) holds the same with the schematics; V3.51 and the algorithm images were not read |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2001: the manual's copyright starts in 2001 (documented); reviewed September 2001 (reported: [Sound On Sound, Sep 2001](https://www.soundonsound.com/reviews/eventide-eclipse)) |
| I8 | Latest official firmware | V4.01, release notes dated 21 Oct 2009 (documented: [Eventide's V4 release notes](https://www.eventideaudio.com/downloads/eclipse-v4-release-notes/)); the manual's latest edition, 4.0.2, is of May 2018 |
| I9 | Program storage | A parallel flash, written in place by Eventide's updater (documented: the update; reported: the flash, on the schematic); the update kit's map puts the system at `0x28000` beside the FPGA bitstream, the loader, the algorithms and the presets ([U7](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md#U7)); user programs and setups sit in battery-backed memory with a checksum ([B3](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md#B3)) |
| I10 | Update path | An upgrade CompactFlash card (1 held at power-on) or Eventide's serial updater (2 held) (documented); 115,200 baud on the RS-232 port; the files are on [Eventide's site](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-mac-win/) ([U1](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md#U2)); the system also answers a SysEx identity query with a list of download protocols ([U3](https://wiki.jamtronix.com/eclipse/midi-undocumented/index.md#U3)) |
| I11 | Tools to start with | Ghidra's `DSP56300:LE:24:default` on `system.exe` with its 24-bit words byte-swapped (code); there is no host CPU; our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | Installing V4.01 erases all user programs (documented); power-on keys clear memory (8) or the setup (SETUP) ([K1](https://wiki.jamtronix.com/eclipse/menu-map/index.md#K1)); a received Internal Progs dump replaces internal memory, and a corrupt one loses it (documented); versions before 4.01 hang on FAT32 cards (documented); the system checks its ROM at start and stops with an error to contact Eventide when the check fails (code) |
| I13 | How a custom build gets in | Through the card or serial route, as a `system.exe` in Eventide's update kit (code: the kit's layout; inferred: the route); undone by reinstalling Eventide's V4.01 the same way (inferred); what the ROM check covers and what the loader checks before writing were not read; no custom firmware is known |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the manual's MIDI setup, program change with three MIDI maps and bank select, 16 assignable external controllers, dedicated program and bypass controllers, MIDI clock in and out, SysEx device ID, parameter echo as SysEx and three dump types; the SysEx byte format is not in the manual | [midi-documented.md](https://wiki.jamtronix.com/eclipse/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx frame `F0 1C 70` device `…` `F7`, up to 35 received commands through handler tables built at start-up, and an XML identity reply naming the download protocols (code); the 3.5 remote functions not yet told apart | [midi-undocumented.md](https://wiki.jamtronix.com/eclipse/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the DSP56307 runs everything; the FPGA, codec and flash from the schematic; the DSP's peripheral map and the flash map from the code | [hardware.md](https://wiki.jamtronix.com/eclipse/hardware/index.md) |
| S4 | Boot and firmware update | the two update routes, five power-on keys, the version page (documented); the update kit's flash map, the ROM check and a full self-test suite (code); Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/eclipse/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | internal programs 0–99, factory 100–499, card programs 500–999 on a FAT CompactFlash card; setups; dumps; not decoded | [file-formats.md](https://wiki.jamtronix.com/eclipse/file-formats/index.md) |
| S6 | Menu map | the five areas and their pages, the setup store, the power-on prompts, from the manual; programs, controllers and bypass by MIDI, no documented key press or display read | [menu-map.md](https://wiki.jamtronix.com/eclipse/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Eventide still publishes the firmware**: software V4.01 and V3.51 and the bootloader are on Eventide's [downloads pages](https://www.eventideaudio.com/downloads/eclipse-software-v4-01-mac-win/), and an owner's [Internet Archive item](https://archive.org/details/eventide-eclipse-full-data) adds the main and front-panel schematics | documented (Eventide's pages); reported (the item) |
| F2 | **Two update routes behind power-on keys**: 1 held loads an upgrade CompactFlash card, 2 held starts a serial update utility that waits for Eventide's PC program at 115,200 baud, 8N1; a straight (not null-modem) DE-9 cable | documented |
| F3 | **Five power-on keys in all**: PROGRAM offers to discard the current program; SETUP offers factory defaults; 8 offers to clear internal memory; 1 and 2 the updates above | documented |
| F4 | **The serial port carries the MIDI protocol**: whatever goes out of MIDI Out also goes out of the RS-232 port when it is on, and commands are taken from either; dumps go both ways too | documented |
| F5 | **Every parameter change can be echoed as SysEx** (Sequence Out), and played back to set it again, so the parameter message exists, though the manual doesn't give its bytes; Eventide's 3.5 notes add H8000-compatible MIDI remote functions | documented |
| F6 | **One processor does everything**: a Motorola DSP56307 runs the audio, the panel and all MIDI and serial traffic; there is no separate control CPU, so the whole MIDI surface is in the one DSP program `system.exe` | reported (the schematic); code (the program) |
| F7 | No custom firmware or emulator of the unit is known; the unit is not on [altstrument](https://altstrument.org/) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 29 Dec 2026); DSP56300 core emulators exist ([processors](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/processors)) | reported |
| F8 | **The SysEx frame is `F0 1C 70` device `…` `F7`**: `1C` is Eventide's maker ID, `70` the Eclipse; received commands (up to 35) go through two handler tables built in RAM at start-up, so the image alone doesn't say which command does what; the dumps and Sequence Out that the manual describes use this frame | code |
| F9 | **An XML identity reply**: the system answers with an XML document over SysEx giving the maker, device, serial number and the versions of boot, system, code generator, algorithms, presets and MIDI, and a list of download protocols | code |
| F10 | **A full factory self-test suite**: card, flash, RAM, battery memory, analog and digital levels, optical, coaxial, ADAT, clocks, thru, word clock, display and speaker tests, a run-all, and a test program loaded from the card (`A:\TEST.BIN`); how it is entered was not traced | code |

Related: [H3000](https://wiki.jamtronix.com/h3000/index.md), the Eventide line the manual says the Eclipse builds on;
[VoicePrism Plus](https://wiki.jamtronix.com/voiceprism-plus/index.md), whose card's DSP56362 was read with the same Ghidra language.

## Sources

[sources.md](https://wiki.jamtronix.com/eclipse/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
