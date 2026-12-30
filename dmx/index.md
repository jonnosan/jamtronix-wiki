# DMX

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim Electronics |
| I2 | Model(s) covered | the DMX programmable digital drum machine in its three hardware forms (basic, expanded memory, factory MIDI), with Oberheim's MIDI / Memory Expansion and two later MIDI retrofits ([Electrongate](https://www.electrongate.com/dmxfiles/dmxmidiupgrade.html), [Kenton](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html)). The DX and DXa, its smaller sibling, are noted where the sources compare them |
| I3 | Firmware studied | **2.21, 1.00 and the diagnostic EPROM read** (addresses are for 2.21); the Revision 4 MIDI software is not available as an image. Software versions 1.00 and 2.00 from Oberheim's March 1982 service manual; 2.21 and a debug EPROM named in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp); Revisions 2, 3 and 4 from Oberheim's Revision 4 addendum |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | November 1981 (documented: [Oberheim, DMX service manual, March 1982](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)); [Wikipedia](https://en.wikipedia.org/wiki/Oberheim_DMX) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp) give 1980 (reported) |
| I8 | Latest official firmware | Revision 4, the MIDI / Memory Expansion software (documented: [Oberheim, DMX Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)); its version number not found |
| I9 | Program storage | Two 2732 EPROMs, 8 KB, at U18 and U17 (documented); socketed by inference, since update kits and the diagnostic EPROM go in them (inferred); each voice card holds its sound in an EPROM of its own ([firmware images](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#firmware-images), [H2](https://wiki.jamtronix.com/dmx/hardware/index.md#H2), [U3](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#U3)) |
| I10 | Update path | EPROM swap, no loader (documented); Oberheim sold update kits (ECO 308), and Revision 4 came with the MIDI / Memory Expansion hardware ([U1, U2](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `z80:LE:16:default` at base 0 on the 2.21 image ([J1](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#J1), code); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)'s DMX driver emulates the early DMX, voice cards included (reported); it carries ROM sets 1.00, 2.21 and the debug EPROM ([A1](https://wiki.jamtronix.com/dmx/sources/index.md#A1)); Oberheim's diagnostic EPROM in U18 runs nine service tests on a unit (documented, [K4](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#K4)) |
| I12 | Hazards | ERASE held at power-on clears all memory, ignoring memory protect (documented); a Revision 4 whole-memory SysEx dump replaces the receiver's memory without asking (documented, [X4](https://wiki.jamtronix.com/dmx/midi-documented/index.md#X4)); the diagnostic EPROM's memory and battery tests write a pattern into RAM (documented, [K1](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#K1), [T5](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#T5)) |
| I13 | How a custom build gets in | New EPROMs in U18 and U17, undone by refitting the old ones (inferred); untried; there is no loader and nothing is written to a chip ([U1, U4](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md#U1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: no MIDI on early units; Revision 4's MIDI functions (notes, channels, omni, clock, start and stop, song select, echo, sequence and memory dumps) from Oberheim's addendum, without byte tables | [midi-documented.md](https://wiki.jamtronix.com/dmx/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the dump SysEx format is not published, and the read builds have no MIDI; no remote panel | [midi-undocumented.md](https://wiki.jamtronix.com/dmx/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level, from the service manual and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp): memory map and I/O ports | [hardware.md](https://wiki.jamtronix.com/dmx/hardware/index.md) |
| S4 | Boot and firmware update | software history, version display, the **diagnostic EPROM's nine tests** (also read from its image), the fail-safe erase at power-on, start-up from the 2.21 code, a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/dmx/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the cassette signal and record layout from the service manual; the memory layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dmx/file-formats/index.md) |
| S6 | Menu map | modes, Revision 4 edit parameters and the diagnostic EPROM, from Oberheim's documents; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/dmx/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hold 3, 5 and 7 on the keypad** to show the software version for as long as they are held | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)) |
| F2 | **A diagnostic EPROM in socket U18** (in place of program EPROM 0) starts a test menu, SELECT TEST 0–8: display, RAM, switches, interrupt, voice triggers, battery, beep, cassette, tape sync. MAME carries a dump of it as the "debug" set, which names itself `DMX TEST VER.E`; its memory and battery tests write RAM | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)); code (the image read) |
| F3 | **ERASE held at power-on** clears all memory and resets the edit parameters, ignoring the memory-protect switch | documented ([Revision 4 addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)); reported for all versions ([Electrongate DMX FAQ](https://www.electrongate.com/dmxfiles/dmxfiles_faq.html)) |
| F4 | Two numbering schemes: EPROM revision letters (B = 1.00, C = 2.00, F = 2.21) and software "Revisions" 2 (2,000 notes), 3 (5,000 notes) and 4 (MIDI, 7,000 events). Tapes from software before 2.00 can't be read by 2.00 and later, and the reverse | documented ([service manual](https://polynominal.com/repair/oberheim-dmx/oberheim-dmx-service-manual.pdf); [addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| F5 | Revision 4 MIDI sends and receives notes (a 32-note map, set by playing notes in), clock, start, stop and song select, and moves single sequences, songs or the whole memory as SysEx; a received memory dump replaces everything | documented ([addendum](https://www.electrongate.com/dmxfiles/DMX_MIDI_addendum.pdf)) |
| F6 | Eight voice cards, each a 555 clock, a counter, one sample EPROM (eight for the cymbal, across two slots) and an AM6070 companding converter; the Z80 only triggers them. Everything is on I/O ports; only ROM and RAM are memory | documented; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp)) |
| F7 | Third-party: [Electrongate's MIDI board](https://www.electrongate.com/dmxfiles/dmxmidiupgrade.html) replaces the memory expansion board and is described as matching Oberheim's factory upgrade; [Kenton's interface](https://www.manualsdir.com/manuals/697116/kenton-dmx-oberheim.html) is a separate box with its own set-up button | reported |
| F8 | **The read builds are all pre-MIDI**: 1.00, 2.21 and the diagnostic EPROM use only I/O ports `00`–`60` and have no serial-port code. The Revision 4 MIDI software has not been found as an image, so its SysEx stays known only from Oberheim's addendum | code |
| F9 | At every start the 2.21 code checks a **RAM-valid byte at `0x2080` (`0x55`)** and re-initialises memory when it is missing; the tempo timer interrupt lands at `RST 38` → `0x1926` (a normal start leaves the Z80 in interrupt mode 0; only the re-initialise path sets mode 1) | code |

Related: [LinnDrum](https://wiki.jamtronix.com/linndrum/index.md) and [LM-1](https://wiki.jamtronix.com/lm-1/index.md), the Linn machines of the same years, built the same way from sample EPROMs and AM6070 converters; [Drumulator](https://wiki.jamtronix.com/drumulator/index.md) and [Drumtraks](https://wiki.jamtronix.com/drumtraks/index.md), the cheaper machines that followed.

## Sources

[sources.md](https://wiki.jamtronix.com/dmx/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
