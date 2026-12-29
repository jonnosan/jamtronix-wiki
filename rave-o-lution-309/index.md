# Quasimidi Rave-O-Lution 309

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Quasimidi Musikelektronik GmbH, Kirchhain, Germany (documented); the firm closed early in 2001 (reported: the note at the front of the [owner's retyped manual](https://www.vintagesynth.com/sites/default/files/2017-05/309Man.pdf)) |
| I2 | Model(s) covered | Rave-O-Lution 309, a desktop groovebox (kick, snare, hi-hat, percussion and bass/lead sections, a pattern and song sequencer, effects); rack ears were a Quasimidi accessory (documented). A black version followed in 1997 (reported: [sequencer.de](https://www.sequencer.de/syns/quasimidi/RaveOlution309.html)). The Synth, Drums & Percussion and Audio expansions are covered where the sources describe them |
| I3 | Firmware studied | OS 2.0E, read 29 Dec 2026 from the same image as [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)'s `qmrave` set ([sources.md](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md#firmware-builds-read)): the start, the bank switch, the MIDI and SysEx receiver and the power-on tests, in its first 64 KB bank. Other facts are from Quasimidi's German owner's manual (1997) and others' published findings |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1996 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Quasimidi_Rave-O-Lution_309), [Vintage Synth Explorer](https://www.vintagesynth.com/quasimidi/rave-o-lution-309)); reviewed May 1997 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/quasimidi-rave-o-lution-309)); the manual is dated 1997 (documented) |
| I8 | Latest official firmware | 3.00a, the newest version seen on sold units (reported: [a 2025 sale listing on MATRIXSYNTH](https://www.matrixsynth.com/2025/06/quasimidi-raveolution309.html)); no Quasimidi release note for it was found. 2.0, December 1997, came with the expansions (reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)) |
| I9 | Program storage | One OS chip in a socket under a plate on the base (reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)); the 2.0E image is 512 KB (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)); user data in RAM kept by a CR2025 cell ([file-formats.md](https://wiki.jamtronix.com/rave-o-lution-309/file-formats/index.md#M1)) |
| I10 | Update path | Swap the OS chip (reported: [Sound On Sound](https://www.soundonsound.com/node/4922609)); 2.0 came as a chip with each expansion, with a chip-removal tool and instructions; no update over MIDI is documented ([boot-and-firmware.md](https://wiki.jamtronix.com/rave-o-lution-309/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `8051:BE:16:default` for the 80C552-family CPU, bank by bank (code); our labels file is in the [Ghidra quick start](https://wiki.jamtronix.com/rave-o-lution-309/boot-and-firmware/index.md#ghidra-quick-start) (MAME names the part, reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp)); MAME's `qmrave` set is a skeleton that runs nothing and makes no sound; a 512 KB image on a 64 KB-address CPU means bank switching to work out (inferred) |
| I12 | Hazards | WRITE held at power-on wipes all user memory (documented); sound, song and temporary dumps sent back replace memory (documented that they are played back; what they overwrite inferred); a display plug fitted the wrong way round stops the unit booting (reported: [MATRIXSYNTH](https://www.matrixsynth.com/2012/06/quasimidi-rave-o-lution-resources-via.html)); a battery change loses memory (documented); the code also has a board test behind a key pattern at power-on ([K2](https://wiki.jamtronix.com/rave-o-lution-309/boot-and-firmware/index.md#K2)) |
| I13 | How a custom build gets in | A new chip in the OS socket (inferred from the update path); the stock chip put back undoes it (inferred); no custom OS is known, see [hardware.md](https://wiki.jamtronix.com/rave-o-lution-309/hardware/index.md#logical-modified-firmware); the chip type and pinout are not published |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: channels, controllers and the chart are documented; the SysEx section is missing from the only manual found | [midi-documented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx format read from the code: a dump, a dump request, a wave-memory clear and the Universal Identity reply | [midi-undocumented.md](https://wiki.jamtronix.com/rave-o-lution-309/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications from the manual; CPU and LCD controller from MAME; sound chips not identified | [hardware.md](https://wiki.jamtronix.com/rave-o-lution-309/hardware/index.md) |
| S4 | Boot and firmware update | factory reset key; a board test and a version display at power-on, from the code; four OS versions named; update by chip swap; Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/rave-o-lution-309/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery RAM and three SysEx dumps; no dump format published | [file-formats.md](https://wiki.jamtronix.com/rave-o-lution-309/file-formats/index.md) |
| S6 | Menu map | Edit, Write, Record and System pages from the manual; no key-press remote is documented, so a script cannot navigate | [menu-map.md](https://wiki.jamtronix.com/rave-o-lution-309/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Five sections on five consecutive MIDI channels from the System channel (kick first, bass/lead last); 33 controllers documented for sound parameters, plus Local Off by controller 122 | documented |
| F2 | Three SysEx dumps from the WRITE menu (temporary, all sounds, all songs), received back by playing them in; their format is not in the manual found, whose transcriber left the SysEx part out | documented; reported ([retyped manual](https://www.vintagesynth.com/sites/default/files/2017-05/309Man.pdf)) |
| F3 | **The SysEx format, from the code**: `F0 3F dd 25 cc … F7`, Quasimidi's ID `3F` and the 309's model `25`. Command `44` writes data into a memory area named by three type bytes (the forum's kick-level message is one); `52` asks for an area and the unit sends it back as a `44` dump; `44 77 7F 7F` clears the wave memory; and the unit answers the Universal Identity Request with ID `3F 25` and its version | code; reported (the kick-level message: [Cycling '74 forum](https://cycling74.com/forums/raveolution-309-sysex)) |
| F4 | The OS is one socketed chip: 2.0 came with the expansions as a chip swap; versions 2.0E and 3.00a are named by others | reported ([Sound On Sound](https://www.soundonsound.com/node/4922609), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp), [MATRIXSYNTH](https://www.matrixsynth.com/2025/06/quasimidi-raveolution309.html)) |
| F5 | **An 80C552-family CPU**: the code uses the 80C552's ADC, Timer 2 and ports 4 and 5, which an 80C652 lacks; MAME's skeleton driver, shared with the Quasimidi Sirius, names a Philips 80C552 at 12 MHz and an HD44780 2 × 16 LCD; a teardown photo's marking was read as 80C652 | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/qmsirius.cpp); the photo, via [MATRIXSYNTH](https://www.matrixsynth.com/2012/06/quasimidi-rave-o-lution-resources-via.html)) |
| F6 | WRITE held at power-on asks Initialize All? and then clears memory to the factory state | documented |
| F7 | **A hidden board test**: two keys held at power-on start QM309 Board-Test (display, RAM, ROM, both expansion slots, panel), another pair shows the version; no SysEx reaches it, and no message reads the display or presses a key | code |

## Sources

[sources.md](https://wiki.jamtronix.com/rave-o-lution-309/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
