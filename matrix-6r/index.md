# Oberheim Matrix-6R

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim (a division of ECC Development Corporation) |
| I2 | Model(s) covered | the Matrix-6R rack module, and the Matrix-6 keyboard it is built from: the same processor, display and voice boards, without the keyboard and levers; Oberheim shipped a separate program image for each (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)). The [Matrix-1000](https://wiki.jamtronix.com/matrix-1000/index.md) is the panel-less sibling |
| I3 | Firmware studied | Matrix-6R: **OS 2.13 read** (the last official), from a copy of the EPROM; addresses in this folder are for it. Not read: the 6R's 2.11, the keyboard's 2.13a (a different image), Tauntek's 2.14 and 2.15; 1.04 and 1.05 are named in documents |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1986 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [polynominal](https://www.polynominal.com/oberheim-matrix-6/Oberheim-matrix6R.html)); the Matrix-6 keyboard 1985 (documented: owner's manual first edition, August 1985) |
| I8 | Latest official firmware | 2.13 (documented: [Oberheim's Revision 2.13 addendum](https://www.polynominal.com/oberheim-matrix-6/)); 2.13a for the keyboard (reported: [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)); no date found |
| I9 | Program storage | One 32 KB 27256 EPROM at U5, socketed, seen at 8000–FFFF (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); the 2.13 image is a flat 6809 program, no packing, reset at 0x8000 ([V3](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#V3), code). Oberheim's images differ by model (6: 2.13a; 6R: 2.11, 2.13, per [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)), Tauntek's 2.14/2.15 is one image for both ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm), reported) |
| I10 | Update path | EPROM swap; Oberheim sold updates through service centres (documented); 2.13 has no loader, and no message can write the program ([U1](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#U1), [U4](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#U4), code) |
| I11 | Tools to start with | 6809 disassembly: [Ghidra](https://github.com/NationalSecurityAgency/ghidra)'s built-in 6809 reads the image as it is (code); MIDI is dispatched through jump tables from the timer interrupt ([E4](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md#E4)); [MAME's matrix6r driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) boots the program without sound (reported); [Tauntek's code notes](http://www.tauntek.com/codeinfo.txt) explain its voice engine |
| I12 | Hazards | SysEx opcode 07 sends the program into the middle of a routine, effect undefined ([U4](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md#U4), inferred); STORE held at power-on resets and initialises (documented); the rear Memory Protect switch gates RAM writes in hardware ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), reported), but SysEx master data (03) is written with it on, as it lives in RAM0, which the switch never cuts ([E12](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md#E12), code); Tune Request (F6) runs a full autotune (code); the cassette LOAD ALL replaces every patch (documented, [T3](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md#T3)) |
| I13 | How a custom build gets in | A 27256 in U5 in place of Oberheim's, undone by refitting it (reported); how [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)'s 2.15 is installed; see [U2](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#U2). From the 2.13 read a custom build is feasible: no checksum or signing, hookable jump tables, the spare ROM0 socket for room ([CF1](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#CF1)–[CF5](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#CF5), code) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the owner's manual's MIDI page and the 2.13 addendum; SysEx opcodes from the Matrix-1000 manual and a summary of the 1987 MIDI specification; how 2.13's code handles every opcode and system message | [midi-documented.md](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md) |
| S2 | Undocumented MIDI | from 2.13's code: a second SysEx path (`F0 10 02 0D`), the opcode-07 flaw, Tune Request as autotune, the protect-switch gap for master data; no remote panel; others' notes on the voice engine and Tauntek's changes | [midi-undocumented.md](https://wiki.jamtronix.com/matrix-6r/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp): 6809, VIA, ACIA, four 8254s, VFD, banked RAM gated by the protect switch; 2.13's code uses each range, though its VFD feed and timer set-up were not traced; RAM0's variables and the interrupts from the code | [hardware.md](https://wiki.jamtronix.com/matrix-6r/hardware/index.md) |
| S4 | Boot and firmware update | versions, the reset key, a power-on diagnostic path in the code (buttons open), the service manual's calibration modes, the REMOTE connector; no loader; custom firmware feasible | [boot-and-firmware.md](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 134-byte patch layout shared with the Matrix-1000; the patch store split across RAM1 and RAM2, the split store in RAM2, and the patch packing routines (code); cassette and stored field layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/matrix-6r/file-formats/index.md) |
| S6 | Menu map | the three modes, their pages and columns, and the master parameters, from the Matrix-6 manual; by 2.13's code no message presses keys or reads the display | [menu-map.md](https://wiki.jamtronix.com/matrix-6r/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A front-panel REMOTE connector is read by the stock program**: when something answers, the 6R clocks 32 bits in and ORs them with its own switches, so a small device can press any panel key (no display data goes out) | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| F2 | The 6R is a 6809 at 2 MHz with a 6522 VIA, a 6850 ACIA, four 8254 timers and a 10937 display driver; the program is one 27256 at 8000, RAM three 8 KB chips at 2000–7FFF | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| F3 | The rear Memory Protect switch disconnects the write line of two RAM chips in hardware and is also read by the program | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)) |
| F4 | Oberheim shipped separate images for the 6 (2.13a) and the 6R (2.11, 2.13), but Tauntek's 2.14/2.15 is one image for both; it makes MIDI parameter changes much faster, adds signed modulation amounts over MIDI and range-checks values | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| F5 | SysEx shares the Matrix-1000's header `F0 10 06`; the 6 and 6R take patches (01), splits (02), master data (03) and requests (04), and remote edits by 05 then 06 from 2.13 | documented ([Matrix-1000 manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)); reported ([CMU summary](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) |
| F6 | **STORE held at power-on** resets the processor and initialises; the service manual's calibration modes are key chords on master parameter 52 | documented ([service manual](https://www.polynominal.com/oberheim-matrix-6/)) |
| F7 | **SysEx opcode 07 is a trap**: the dispatch accepts 00–07, but slot 07 of its jump table overlaps code and holds 0x8102, in the middle of the voice-update routine, so the program jumps there; what follows is undefined; don't send it | code (dispatch, slot, landing); inferred (effect) |
| F8 | **An undocumented second SysEx path, `F0 10 02 0D 01` or `02`**, with the Xpander and Matrix-12 family's product byte, steps the operating-mode state machine one way (01) or the other (02) | code |
| F9 | Tune Request (F6) runs a full autotune; poly pressure, clock, Start and Stop are ignored; opcodes above 07, the Matrix-1000's bank and store messages among them, are dropped | code |
| F10 | The memory-protect switch refuses patch and split dumps but not master data (opcode 03), which lives in RAM0, the chip the switch never cuts | code |
| F11 | MIDI is parsed in the timer interrupt from a ring the ACIA's FIRQ fills; a 134-byte patch is stored as 86 bytes in two pieces, 80 in RAM1 and 6 in RAM2 | code |
| F12 | No remote panel over MIDI: the display is write-only, no message returns it and none presses a key. A key held at power-on (bit 3 of panel row 0x1F81), with a second (bit 7), diverts the startup into a diagnostic path; which buttons, and what the path does, are open | code |

### Matrix-6R and Matrix-1000 compared

See the [Matrix-1000's table](https://wiki.jamtronix.com/matrix-1000/index.md#matrix-1000-and-matrix-6r-compared).

## Sources

[sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
