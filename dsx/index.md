# Oberheim DSX

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim Electronics |
| I2 | Model(s) covered | the DSX Digital Polyphonic Sequencer, in its 3,000-note and 6,000-note memory forms. It has no MIDI: it plays an OB-X, OB-SX, OB-Xa or OB-8 over Oberheim's 37-pin parallel computer interface, and eight CV and gate outputs. The [DMX](https://wiki.jamtronix.com/dmx/index.md) drum machine is its partner in Oberheim's System |
| I3 | Firmware studied | none read. Software versions 1.00 to 3.04 from Oberheim's DSX service manual (February 1982) and its engineering change orders 201 to 217 (to September 1984), all from [Electrongate](https://www.electrongate.com/obfiles/index.html). A third-party dump of 3.04 exists; not read |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1981 (inferred: software 1.00 shows (C)1981 and the schematics are dated 1 Dec 1981, documented in the [service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=16)); units were in the field by February 1982, when the service manual gives ECOs 201–203 to update them (documented, [service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=16)); [Vintage Synth Explorer](https://vintagesynth.com/oberheim/dsx) gives 1981 (reported); Oberheim's [3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf) says October 1982 (documented), which the 1981 dates contradict |
| I8 | Latest official firmware | 3.04, 17 Sep 1984, ECO 217 (documented: [DSX ECOs 201–217](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf#page=25)) |
| I9 | Program storage | Three socketed 2732 EPROMs, 12 KB, at U76, U63, U75 (documented); before ECO 202 the third was a 2716 ([V1](https://wiki.jamtronix.com/dsx/boot-and-firmware/index.md#V1), [H2](https://wiki.jamtronix.com/dsx/hardware/index.md#H2)) |
| I10 | Update path | EPROM swap only (documented); Oberheim shipped new EPROM sets with an ECO, and 3.01 needs ECO 202 and 6,000-note memory first ([U1](https://wiki.jamtronix.com/dsx/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in Z80 module: the CPU is a 2.46 MHz Z80 (documented); no emulator of the DSX known; the nearest is [MAME's DMX driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/dmx.cpp), a working Z80 emulation of the System's drum machine (reported); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/ob8.cpp) has the OB-8 and [OB-SX](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/obsx.cpp) at the other end of the bus (reported); [DSX Hack](https://defectiverecords.com/?p=1847), a paid program, writes the cassette format (reported) |
| I12 | Hazards | Installing 3.01 or later erases memory (documented); the DSX takes over the synth's bus and writes its RAM, so a bad program can upset the synth (inferred); EDIT MODE 4 + ERASE clears all memory (documented, [K2](https://wiki.jamtronix.com/dsx/boot-and-firmware/index.md#K2)); a single-sequence tape load erases that sequence even when the load fails (documented) |
| I13 | How a custom build gets in | New 2732s in the three sockets, undone by refitting the old ones (inferred); Oberheim's diagnostic cassette shows the stock loader can bring in a test program from tape (documented, [B4](https://wiki.jamtronix.com/dsx/boot-and-firmware/index.md#B4)), a route that needs no chip change (inferred); no custom program is known |

Rows I9 to I13 are the device's firmware starter.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: the DSX has no MIDI. Its notes reach MIDI only through an OB-8's MIDI interface (3.01 on); the parallel computer interface is documented instead | [midi-documented.md](https://wiki.jamtronix.com/dsx/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: no MIDI | [midi-undocumented.md](https://wiki.jamtronix.com/dsx/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips, sockets, I/O and the computer-interface protocol from the service manual and schematics; the memory map at region level, inferred from the schematic | [hardware.md](https://wiki.jamtronix.com/dsx/hardware/index.md) |
| S4 | Boot and firmware update | software history 1.00 to 3.04 with dates and EPROM labels; the 3 + 5 + 7 version keys; the diagnostic cassette and its eight tests (0–7) | [boot-and-firmware.md](https://wiki.jamtronix.com/dsx/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the cassette format's framing and tones from the service manual; the sequence data not decoded | [file-formats.md](https://wiki.jamtronix.com/dsx/file-formats/index.md) |
| S6 | Menu map | pages only: the modes, SEQUENCE and SELECT MODE pages, edit modes 4 to 8, cassette mode and the test program, from Oberheim's documents; no script can drive it | [menu-map.md](https://wiki.jamtronix.com/dsx/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The DSX takes over the synth's bus.** When the OB synth reaches its keyboard, programmer or switch routine it pulls a line that is a non-maskable interrupt in the DSX; the DSX requests the synth's bus (BUSRQ), and while the synth's Z80 waits it writes the synth's RAM directly (the notes for its eight voices at `4010`–`4017`, the program number at `402E`, a flag at `40AA`) | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=15) for the interrupt and bus request, [page 13](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=13) for the RAM locations) |
| F2 | **Code from cassette**: Oberheim's diagnostic cassette is loaded like a data tape, and the DSX then runs a test program with eight working tests, 0 to 7 (RAM, interrupt, interface, LEDs, display, CV converter, metronome, external keyboard); 8 and 9 only report that there is no test. So the stock loader can take in a program, not only data | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=6)); the general route inferred |
| F3 | **3 + 5 + 7 held** shows the software version on the display | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=16)) |
| F4 | Program in three socketed EPROMs, 2732s from version 2.00 (ECO 202 rewires the third socket); eight versions from 1.00 (1981) to 3.04 (September 1984), each an EPROM set | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=16) to 2.00, [ECOs 201–217](https://www.electrongate.com/obfiles/DSX/DSX_ECOs_201-217.pdf) after) |
| F5 | Cassette data is one cycle of 4800 Hz for a 1 and of 2400 Hz for a 0, in blocks framed by a `55` sync byte, a length and a checksum; 3.01 adds a per-track ID so single sequences load and bad tapes partly recover | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=9), [page 10](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=10), [3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=10)) |
| F6 | Battery-backed 6116 RAM, up to fifteen 2 KB chips: 3,000 notes in the basic form, 6,000 with the expansion; the software tells the two apart when memory is empty | documented ([service manual](https://www.electrongate.com/obfiles/DSX/DSXServiceManual.pdf#page=5)) |
| F7 | MIDI only by way of an OB-8: from 3.01 chosen CV tracks are echoed to the OB-8's MIDI Out; [Encore Electronics' OB8-MK](https://encoreelectronics.com/cont_ob8mk.html) kit also passes DSX notes out of the OB-8's MIDI port | documented ([3.01 guide](https://www.electrongate.com/obfiles/DSX/DSX_rev_301_sw_op_guide.pdf#page=5)); the kit reported |

Related: [DMX](https://wiki.jamtronix.com/dmx/index.md), the System's drum machine, which clocks the DSX and shares its Z80, display and cassette design (inferred from both service manuals). No DSX entry is listed on [altstrument's Oberheim page](https://altstrument.org/manufacturers/oberheim/) or in [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware), which has no Oberheim heading (28 Dec 2026).

## Sources

[sources.md](https://wiki.jamtronix.com/dsx/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
