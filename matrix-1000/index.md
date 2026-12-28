# Oberheim Matrix-1000

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim (a division of ECC Development Corporation) |
| I2 | Model(s) covered | the Matrix-1000, a 1U six-voice analogue module with 1000 patches and almost no panel editing. Its sound engine and program come from the [Matrix-6 and 6R](https://wiki.jamtronix.com/matrix-6r/index.md), whose editing it leaves out (documented) |
| I3 | Firmware studied | none read. Oberheim's 1.03 and 1.11 and the third-party 1.13, 1.14, 1.16 and 1.20 named by others ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)); addresses here are others' readings of 1.11 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1987 (reported: [ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)); owner's manual second edition July 1988 (documented) |
| I8 | Latest official firmware | 1.11 is the last Oberheim build by others' accounts (reported: [ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [untergeek](https://www.untergeek.de/howto/oberheim-matrix-1000/)); no date found |
| I9 | Program storage | 32 KB 27C256 EPROM in a socket, beside a 64 KB patch EPROM (reported); see [V1](https://wiki.jamtronix.com/matrix-1000/boot-and-firmware/index.md#V1); the CPU is soldered in ([untergeek](https://www.untergeek.de/2014/09/matrix-1000-brain-surgery/), reported) |
| I10 | Update path | EPROM swap only (reported); no loader or MIDI update exists in the stock program ([ugufru](https://github.com/ugufru/oberheim-matrix-1000), reported); see [U1](https://wiki.jamtronix.com/matrix-1000/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | 6809 disassembly, and [MTRX-1K](https://github.com/gprmusicproject/mtrx-1k), which runs the original 1.20 program (reported); [gligli/m1k-emu](https://github.com/gligli/m1k-emu) is a silent debugging emulator, [ugufru's Ghidra scripts](https://github.com/ugufru/oberheim-matrix-1000) seed a 1.11 analysis (reported) |
| I12 | Hazards | Patch dumps are stored at once unless Memory Protect is on (documented); ENTER held at power-on resets the globals ([K1](https://wiki.jamtronix.com/matrix-1000/boot-and-firmware/index.md#K1)); early units need ECO 1207 to run any firmware after 1.03 ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm), reported) |
| I13 | How a custom build gets in | A programmed 27C256 in place of the system EPROM, undone by refitting the old chip (reported); how [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm) 1.20 and GliGli's 1.16 are installed; see [U2](https://wiki.jamtronix.com/matrix-1000/boot-and-firmware/index.md#U2) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for Oberheim's owner's manual: notes, controllers, NRPN and RPN editing, the bank change by controller, and nine SysEx opcodes with the patch and global layouts, an Identity Reply | [midi-documented.md](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md) |
| S2 | Undocumented MIDI | not yet studied first hand: others' readings of the parser, the 50 Hz update stack, and what the custom firmwares change | [midi-undocumented.md](https://wiki.jamtronix.com/matrix-1000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from others' code readings and emulators: 6809 at 2 MHz, four DCO timer chips, a system timer, ACIA, the DAC and CV multiplexers, banked patch EPROM and RAM | [hardware.md](https://wiki.jamtronix.com/matrix-1000/hardware/index.md) |
| S4 | Boot and firmware update | EPROM versions and lineages, the reset key, test mode and calibration, ECO 1207, the reset and IRQ vectors | [boot-and-firmware.md](https://wiki.jamtronix.com/matrix-1000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 134-byte patch and 172-byte global layouts from the manual; the patch EPROM's 80-byte record by others | [file-formats.md](https://wiki.jamtronix.com/matrix-1000/file-formats/index.md) |
| S6 | Menu map | all six modes and the extended functions, from the manual; a script can select modes only through MIDI, not keys | [menu-map.md](https://wiki.jamtronix.com/matrix-1000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Every patch parameter can be set over MIDI** without a panel: SysEx opcode 06 sets one parameter, 0B one matrix bus, 0D loads the edit buffer and 0E stores it; NRPNs reach the same parameter numbers | documented ([owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)) |
| F2 | The Matrix-1000 answers a **Universal Identity Request** with Oberheim's ID 10, family 06, member 02 and the version as four ASCII characters | documented ([owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)) |
| F3 | The CPU is a 6809 at 2 MHz, not an 8031; the program is a socketed 32 KB EPROM at 8000–FFFF, the factory patches a 64 KB EPROM seen through an 8 KB window at 2000 | reported ([ugufru/oberheim-matrix-1000](https://github.com/ugufru/oberheim-matrix-1000), [gprmusicproject/mtrx-1k](https://github.com/gprmusicproject/mtrx-1k)) |
| F4 | **A working emulation runs the original program**: [MTRX-1K](https://github.com/gprmusicproject/mtrx-1k) runs firmware 1.20 on an emulated 6809 board with six CEM3396 models; [gligli/m1k-emu](https://github.com/gligli/m1k-emu) runs it silently for debugging. [Retromulator](https://github.com/reales/retromulator)'s Matrix-1000 core, which MTRX-1K forked, is a clean-room controller that needs no firmware | reported |
| F5 | **Two custom firmware lineages** exist: GliGli's 1.16 (faster parameter handling, NRPN fix, unison detune on CC 94) and Tauntek's 1.20 (much faster MIDI parameter updates, values shown on the display, GliGli's detune); both are 27C256 images in place of Oberheim's | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| F6 | The slow response to parameter changes comes from the program's per-voice "update stack" of code pointers, rebuilt (60–90 ms for six voices) whenever a change can alter its length | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| F7 | The **reassign-rob keyboard mode does not work in any version** examined; one byte fixes it | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| F8 | ENTER held at power-on reinitialises the global settings and keeps the patches; Extended Function 7 holds factory tests and the auto-calibration | documented ([owner's manual](https://medias.audiofanzine.com/files/oberheim-matrix-1000-om-2nd-edition-uk-ocr-472950.pdf)) |

### Matrix-1000 and Matrix-6R compared

| ID | Item | Matrix-1000 | [Matrix-6R](https://wiki.jamtronix.com/matrix-6r/index.md) | Tag |
|---|---|---|---|---|
| X1 | Panel | 3-digit LED, keypad, Select and Bank Lock | 16-character display, full editing panel | documented |
| X2 | Patches | 1000: 200 in RAM, 800 in a patch EPROM | 100 patches, 50 splits | documented |
| X3 | Program | one 27C256 at 8000 | one 27256 at 8000 | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp), [ugufru](https://github.com/ugufru/oberheim-matrix-1000)) |
| X4 | Remote editing | opcodes 06, 0B, 0D, 0E and NRPN | opcodes 05 and 06 (2.13 software) | documented (Matrix-1000 manual); reported ([CMU summary](https://www.cs.cmu.edu/~eli/music/m6-sysex.html)) |
| X5 | Emulation | runs in [MTRX-1K](https://github.com/gprmusicproject/mtrx-1k) | MAME driver, not working | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/matrix-1000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
