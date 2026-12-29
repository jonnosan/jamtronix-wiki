# Oberheim Xpander and Matrix-12

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim (ECC/Oberheim) |
| I2 | Model(s) covered | the **Xpander** (desktop or rack, six analogue voices, no keyboard) and the **Matrix-12**, its keyboard sibling: a second six-voice board, a 61-note keyboard and two levers, without the Xpander's CV and gate inputs and voice outputs; the voice architecture, page system and SysEx are shared (documented; reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)). The [Matrix-6R](https://wiki.jamtronix.com/matrix-6r/index.md) and [Matrix-1000](https://wiki.jamtronix.com/matrix-1000/index.md) are a later, simpler design |
| I3 | Firmware studied | read 29 Dec 2026: the Matrix-12 main 1.1 (five 2764s, the main target), the Xpander main 1.2 and 1.0, and voice 1.4, which is the same in both models' sets ([sources.md](https://wiki.jamtronix.com/xpander/sources/index.md#firmware-builds-read)); start, interrupts, MIDI interrupt, the MIDI pages and the SysEx header and sender in code, the SysEx receive dispatch located but not enumerated. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp) also carries voice 1.6 |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | Xpander 1984: owner's manual first edition June 1984 (documented); 1984 to 1988 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Oberheim_Xpander), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)). Matrix-12 1985 (reported: the same); its owner's manual first edition September 1986 (documented) |
| I8 | Latest official firmware | Xpander main 1.2 with voice 1.4, Matrix-12 main 1.1 with voice 1.6, by owners' accounts citing Oberheim's 1985 update notes (reported: [AH list thread, Nov 2018](https://analogue.bytenoise.co.uk/message/7c69134d063b786903d71735c67a8eaf38f6f9b9)); the MIDI specification also names main software 1.4 and later ([V7](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#V7), documented); no dates found |
| I9 | Program storage | 2764 EPROMs, four for the main CPU and two for the voice CPU (documented: [service manual parts list](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#V1)); 28-pin sockets are listed for both boards, so they are socketed (inferred); five main EPROMs on the Matrix-12 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| I10 | Update path | EPROM swap at an Oberheim service centre (documented); no loader or MIDI update is described; the cassette carries patches only ([U1](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `6809:BE:16:default` for both CPUs (code); our labels files are in the [Ghidra quick start](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#ghidra-quick-start); [MAME's `xpander` and `matrix12`](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp) run the main and voice programs from schematics, no sound yet (reported); [Oberheim's MIDI specification, transcribed](https://github.com/xplorer2716/OberheimXpanderMidiSpec) with a patch-format header (reported) |
| I12 | Hazards | Incoming patch dumps and SysEx store write memory at once unless Memory Protect is on (documented); CLEAR held at power-on offers a memory reset, patches kept ([K1](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#K1)); SERVICE's UNTUNE erases the calibration until the next tune ([S5](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md#S5)); on a Matrix-12 with 6264 RAM the protect switch no longer cuts writes in hardware (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| I13 | How a custom build gets in | New 2764 EPROMs in the main or voice sockets, undone by refitting Oberheim's (inferred); no custom firmware for either model is known |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete at the level of Oberheim's MIDI specification (as transcribed) and both owner's manuals: channel messages, the MIDI pages, and fourteen SysEx commands including page select, page edit, programmer switches and display text | [midi-documented.md](https://wiki.jamtronix.com/xpander/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found: the code sends the documented header and echoes page selection with `0B`; the receive dispatch is a routine address in RAM; no command beyond the specification's was found, not all branches followed. The Matrix-6R's undocumented `F0 10 02 0D` has the form of the Xpander's documented programmer-switch command | [midi-undocumented.md](https://wiki.jamtronix.com/xpander/midi-undocumented/index.md) |
| S3 | Hardware and memory map | both CPUs' maps, chips and the halt-based CPU link from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp) and the service manual | [hardware.md](https://wiki.jamtronix.com/xpander/hardware/index.md) |
| S4 | Boot and firmware update | EPROM sets and versions, the power-on memory reset, the SERVICE page tests and calibrations, EPROM swaps only; start and interrupt vectors and the SERVICE and calibration menus in code; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/xpander/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery RAM, cassette interface, the single-patch SysEx layout (as transcribed) | [file-formats.md](https://wiki.jamtronix.com/xpander/file-formats/index.md) |
| S6 | Menu map | the page system: single, multi, tune and master pages with Page 2, the master sub-pages and service tests; a script can select any page, press the page buttons and turn the knobs by documented SysEx, and write text to the displays, but not read them | [menu-map.md](https://wiki.jamtronix.com/xpander/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Oberheim documents a remote panel**: with SYSTEMX on, every page selection, button and knob turn is echoed as SysEx and the same messages are obeyed: page and sub-page select (`0B`), page edit with the six top and six bottom buttons and the six encoders (`0A`), programmer switches (`0D`), up/down (`0E`) and modulation edits (`0F`) | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| F2 | **Text can be written to the displays**: command `05` (Xpander) or `06` (Matrix-12) shows up to 80 ASCII characters on the two middle displays; nothing reads the displays back | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| F3 | SysEx header `F0 10 02`: Oberheim's ID and device number 2 for both models (4 in Matrix-12 multi-patch dumps), with no checksum; message length is fixed by the command, and `F7` is ignored on receipt | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| F4 | **Two 6809s**: the main CPU on the processor board halts the voice CPU to write straight into its RAM; four 2764 EPROMs for the main program and two for the voice program, which runs the digital envelopes, LFOs and calibrations | documented (service manual); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/xpander.cpp)) |
| F5 | **A built-in service menu** (Master, Page 2, Service) tests the RAMs and EPROMs of both CPUs, the LEDs, the displays and the DAC, and can clear all auto-tune corrections; CLEAR held at power-on offers a memory reset that keeps patches | documented (service manual, owner's manual) |
| F6 | Tune Request (`F6`) selects the Tune page and runs a full auto-calibration of oscillators, pulse widths and filters | documented ([MIDI specification](https://github.com/xplorer2716/OberheimXpanderMidiSpec)) |
| F7 | The Matrix-6R's undocumented second SysEx path `F0 10 02 0D 01` / `02` ([Matrix-6R F8](https://wiki.jamtronix.com/matrix-6r/index.md#F8)) has the same header, command and first data byte as the Xpander's programmer-switch message for SINGLE (`01`) and MULTI (`02`) | documented (the Xpander side); inferred (that the 6R kept the Xpander's command) |
| F8 | **One voice program for both models**: voice 1.4 is the same, byte for byte, in the Xpander's and the Matrix-12's sets; the Matrix-12's code names two voice processors (VOICE 0 and 1), the Xpander's one | code; inferred (two voice CPUs in the Matrix-12, from its messages) |
| F9 | **Page navigation goes out as SysEx**: when echo is on, the main program sends `F0 10 02 0B` page sub-page `F7` as pages change, the documented page-select message; the SysEx header `F0 10 02` is built by one routine | code |
| F10 | **No screen read and no service command over MIDI**: display text (`05`/`06`) is write-only, and the SERVICE menu and calibrations are reached from the panel only | documented; code (the menus) |

## Sources

[sources.md](https://wiki.jamtronix.com/xpander/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
