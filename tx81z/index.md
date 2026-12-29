# Yamaha TX81Z

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha (Nippon Gakki) |
| I2 | Model(s) covered | the TX81Z FM tone generator, 1U rack. The DX11 keyboard uses the same YM2414 sound chip (reported: [ngeiswei/deicsonze](https://github.com/ngeiswei/deicsonze)) and is not covered here |
| I3 | Firmware studied | **1.6 read** (65,536 bytes; SHA-256 in [sources](https://wiki.jamtronix.com/tx81z/sources/index.md#firmware-builds-read)); versions 1.0 to 1.6 known from Yamaha's service bulletins and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp). Addresses in this folder are for 1.6 |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1987 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp); documented: the service manual is printed in 1987) |
| I8 | Latest official firmware | 1.6, July 1989, a service-only ROM (documented: Yamaha bulletin E-537, [copy at mgregory22.me](https://mgregory22.me/tx81z/files/TX81Z_Service_News.pdf)) |
| I9 | Program storage | One 64 KB 27512-type ROM at IC15, two 32 KB banks (documented); socketed up to 1.4 only; from 1.5 the socket was deleted, and later units have an OTP or mask ROM ([V5](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#V5), [V7](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#V7)); the bank is chosen by CPU port 6 bit 3 (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| I10 | Update path | Swap the ROM at IC15 (documented); Yamaha issued 1.1 to 1.6 as replacement ROMs, with no loader of any kind ([U1](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | HD6303X (6301 family) disassembly, and MAME's `tx81z` driver (reported); Ghidra with the community HC11 module's `HD6301:BE:16` language and our labels ([Ghidra quick start](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#ghidra-quick-start)) (code); [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) runs versions 1.0 to 1.6 with imperfect sound; [raybellis/TX81Z](https://github.com/raybellis/TX81Z) is a disassembly that reassembles with A09; [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z) runs the ROM in a plug-in |
| I12 | Hazards | A SysEx remote switch, number 64, resets the unit (documented); the power-on test program reloads the factory voices over user memory ([K2](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#K2), reported: [mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)); 32-voice and performance dumps overwrite bank I and PF01–24 once memory protect is off (documented) |
| I13 | How a custom build gets in | A new 27C512 at IC15, undone by refitting the old chip (inferred); on 1.5 and later units a socket must be fitted first (documented, [V5](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#V5)); untried |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Yamaha's SysEx format from the owner's and service manuals: eight parameter-change groups, ten bulk formats, dump requests, the **remote switch** that presses any panel key | [midi-documented.md](https://wiki.jamtronix.com/tx81z/midi-documented/index.md) |
| S2 | Undocumented MIDI | 1.6 read: nothing beyond Yamaha's documented set found in the code; others' readings of the group byte for PCED and of the operator order | [midi-undocumented.md](https://wiki.jamtronix.com/tx81z/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from the service manual; memory map and port wiring from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) and [raybellis/TX81Z](https://github.com/raybellis/TX81Z); the battery RAM's layout from [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z) | [hardware.md](https://wiki.jamtronix.com/tx81z/hardware/index.md) |
| S4 | Boot and firmware update | every ROM version and what it fixed, from Yamaha's bulletins; the 1.6 vectors and reset code; the test program and two more power-on keys; a Ghidra quick start and labels | [boot-and-firmware.md](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the battery RAM's blocks and the bulk formats; byte layouts in the documents | [file-formats.md](https://wiki.jamtronix.com/tx81z/file-formats/index.md) |
| S6 | Menu map | the three modes, single and performance, and the Utility functions, from the owner's manual; a script can press every key (remote switch) but cannot read the screen | [menu-map.md](https://wiki.jamtronix.com/tx81z/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Every front-panel key can be pressed over MIDI**: Yamaha documents a remote-switch parameter change, `F0 43 1n 13 pp dd F7`, with switch numbers 64 (reset) to 75 (CURSOR) and `7F` for down, `00` for up. Nothing reads the screen back | documented ([owner's manual](https://usa.yamaha.com/files/download/other_assets/9/316769/TX81ZE.pdf)) |
| F2 | **The program is one socketable 64 KB ROM** read by an HD6303X in two 32 KB banks; seven versions, 1.0 to 1.6, each issued as a replacement ROM, with Yamaha's bulletins saying what each fixed | documented; banks reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp)) |
| F3 | **The whole unit runs in emulation**: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymtx81z.cpp) and [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z) run the original ROM on an HD6303X core with the YM2414 from [ymfm](https://github.com/aaronsgiles/ymfm); [nukeykt/YM2414-LLE](https://github.com/nukeykt/YM2414-LLE) models the chip gate by gate from a die shot | reported |
| F4 | **A disassembly that reassembles exists**: [raybellis/TX81Z](https://github.com/raybellis/TX81Z) splits both banks into code and data for the A09 assembler, so a modified ROM can be built from source and burned to a 27C512 | reported |
| F5 | Power-on keys: both MASTER VOLUME keys show the version and then offer the test program (which reloads the factory data); CURSOR with either MASTER VOLUME key shows another greeting screen (whether it also starts test 1, as the service manual has it, is open); STORE opens an editor for the greeting message | documented (the service manual's test program); reported ([mgregory22.me](https://mgregory22.me/tx81z/programmer/tx81z_notes.html)); code (1.6: the key check and the test gate, [K1](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#K1), [K4](https://wiki.jamtronix.com/tx81z/boot-and-firmware/index.md#K4)) |
| F6 | Memory protect is switched on at every power-on and after every bulk load, so a librarian must switch it off (Utility) before sending banks | documented |
| F7 | No custom firmware for the TX81Z is known, and neither [altstrument](https://altstrument.org/) nor the [awesome firmware list](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) lists one | reported |
| F8 | **The 1.6 code takes Yamaha's documented SysEx and nothing more**: the dispatcher (`0xCB3F`–`0xD18B`, high half) checks manufacturer `43`, then bulk dumps (formats `03` VCED, `04` VMEM, `7E` with the `LM  8976` names), parameter changes in groups `10`, `12` and `13`, and dump requests. Nothing reads the screen back over MIDI | code |
| F9 | **Both halves of the ROM hold code**, and control crosses between them only through one trampoline at the same address in each half, which flips port 6 bit 3 and calls through that half's jump table. The high half is mostly the engine (MIDI, voices, panel); the low half is about half code (the self-test, note start and stop, menu handlers, cassette, preset sending) and half data (the preset banks and the screen strings) | code (1.6); the low half's share from [raybellis/TX81Z](https://github.com/raybellis/TX81Z)'s source (reported) |

## Sources

[sources.md](https://wiki.jamtronix.com/tx81z/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
