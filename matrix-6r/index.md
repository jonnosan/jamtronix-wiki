# Oberheim Matrix-6R

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim (a division of ECC Development Corporation) |
| I2 | Model(s) covered | the Matrix-6R rack module, and the Matrix-6 keyboard it is built from: the same processor, display and voice boards, without the keyboard and levers; Oberheim shipped a separate program image for each (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)). The [Matrix-1000](https://wiki.jamtronix.com/matrix-1000/index.md) is the panel-less sibling |
| I3 | Firmware studied | none read. Oberheim 1.04, 1.05, 2.11, 2.13 and 2.13a named in documents and by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp); Tauntek's 2.14 and 2.15 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1986 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html)); the Matrix-6 keyboard 1985 (documented: owner's manual first edition, August 1985) |
| I8 | Latest official firmware | 2.13 (documented: [Oberheim's Revision 2.13 addendum](https://www.polynominal.com/oberheim-matrix-6/)); 2.13a for the keyboard (reported: [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)); no date found |
| I9 | Program storage | One 32 KB 27256 EPROM at U5, socketed, seen at 8000–FFFF (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); Oberheim's images differ by model (6: 2.13a; 6R: 2.11, 2.13, per [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)), Tauntek's 2.14/2.15 is one image for both ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm), reported) |
| I10 | Update path | EPROM swap; Oberheim sold updates through service centres (documented); no loader is known ([U1](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | 6809 disassembly; [MAME's matrix6r driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) boots the program without sound (reported); [Tauntek's code notes](http://www.tauntek.com/codeinfo.txt) explain its voice engine |
| I12 | Hazards | STORE held at power-on resets and initialises (documented); the rear Memory Protect switch gates RAM writes in hardware ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), reported); the cassette LOAD ALL replaces every patch (documented, [T3](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md#T3)) |
| I13 | How a custom build gets in | A 27256 in U5 in place of Oberheim's, undone by refitting it (reported); how [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)'s 2.15 is installed; see [U2](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#U2) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's MIDI page and the 2.13 addendum; SysEx opcodes from the Matrix-1000 manual and a summary of the 1987 MIDI specification | [midi-documented.md](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md) |
| S2 | Undocumented MIDI | not yet studied; others' notes on the voice engine and Tauntek's changes | [midi-undocumented.md](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp): 6809, VIA, ACIA, four 8254s, VFD, banked RAM gated by the protect switch | [hardware.md](https://wiki.jamtronix.com/matrix-6r/hardware/index.md) |
| S4 | Boot and firmware update | versions, the reset key, the service manual's calibration modes, the REMOTE connector | [boot-and-firmware.md](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 134-byte patch layout shared with the Matrix-1000; cassette and memory not decoded | [file-formats.md](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md) |
| S6 | Menu map | the three modes, their pages and columns, and the master parameters, from the Matrix-6 manual; a script can't press keys by MIDI | [menu-map.md](https://wiki.jamtronix.com/matrix-6r/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A front-panel REMOTE connector is read by the stock program**: when something answers, the 6R clocks 32 bits in and ORs them with its own switches, so a small device can press any panel key (no display data goes out) | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| F2 | The 6R is a 6809 at 2 MHz with a 6522 VIA, a 6850 ACIA, four 8254 timers and a 10937 display driver; the program is one 27256 at 8000, RAM three 8 KB chips at 2000–7FFF | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| F3 | The rear Memory Protect switch disconnects the write line of two RAM chips in hardware and is also read by the program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| F4 | Oberheim shipped separate images for the 6 (2.13a) and the 6R (2.11, 2.13), but Tauntek's 2.14/2.15 is one image for both; it makes MIDI parameter changes much faster, adds signed modulation amounts over MIDI and range-checks values | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| F5 | SysEx shares the Matrix-1000's header `F0 10 06`; the 6 and 6R take patches (01), splits (02), master data (03) and requests (04), and remote edits by 05 then 06 from 2.13 | documented ([Matrix-1000 manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)); reported ([CMU summary](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) |
| F6 | **STORE held at power-on** resets the processor and initialises; the service manual's calibration modes are key chords on master parameter 52 | documented ([service manual](https://www.polynominal.com/oberheim-matrix-6/)) |

### Matrix-6R and Matrix-1000 compared

See the [Matrix-1000's table](https://wiki.jamtronix.com/matrix-1000/index.md#matrix-1000-and-matrix-6r-compared).

## Sources

[sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
