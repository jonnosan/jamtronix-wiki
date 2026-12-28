# Alesis MidiVerb 4

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the MidiVerb 4 (MidiVerb IV) half-rack stereo effects unit. The MicroVerb 4 and NanoVerb are reported to use the same M4 effects chip family ([dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) and are not covered; the earlier [QuadraVerb](https://wiki.jamtronix.com/quadraverb/index.md) is another design |
| I3 | Firmware studied | **1.04 read** (the 64 KB program EPROM: reset and init, the MIDI receiver, the SysEx dispatch, the Identity Reply, the power-on tests, the memory map) [code]; a 1.03 image is held in the same archive and was not read. 1.03 is the version Alesis's SysEx document was written for (March 1995). Program addresses in this folder are of 1.04 |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | by early 1995 (reported: [Sound On Sound review, Feb 1995](https://www.soundonsound.com/reviews/alesis-midiverb-iv)) |
| I8 | Latest official firmware | not found in an Alesis document: 1.03 is the newest one names (documented, [SysEx format 1.03](https://www.alesis.com/rscdn/982/documents/m4syx103.doc)); a 1.04 build exists and reports itself as 1.04 in its Identity Reply (code, [R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)) |
| I9 | Program storage | One 64 KB external program EPROM (27C512 class) read by an 8031/8032-class CPU (code; the part class inferred); a 16-bit additive checksum in its last two bytes, `0xFFFE`–`0xFFFF`, checked by the power-on ROM test (code); see [V1](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#V1) |
| I10 | Update path | EPROM swap only (code); the SysEx dispatch has no firmware-write, loader or memory command, and no other MIDI route writes the program; see [U1](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra's built-in 8051, `8051:BE:16:default` (code); the image loaded flat at `0x0000` disassembles and decompiles cleanly (code); the [Ghidra quick start](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/midiverb-4/ghidra-labels.csv); [dtech.lv's M4 pin and instruction notes](https://dtech.lv/techarticles_alesis_m4c.html) for the effects chip (reported); no emulator of the unit or the M4 found; [MAME's midiverb.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/midiverb.cpp) runs the first MIDIverb's 80C31 firmware (reported) |
| I12 | Hazards | PROG + D at power-on erases the 128 user programs (documented); a received user-program dump replaces them at once; opcode `05` stores the edit buffer over a user slot ([K1](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#K1)); the power-on test menu's DSP RAM test writes every address of the effects chip, and its MIDI test needs an Out-to-In loopback cable ([T7](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#T7)) (code) |
| I13 | How a custom build gets in | A programmed 27C512-class EPROM in place of the program EPROM (inferred); the image has no wrapper or signature, only the additive checksum at `0xFFFE`–`0xFFFF` to keep right (code, [W3](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#W3)); whether the EPROM is socketed is not known; undone by refitting the original (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Alesis's chart, the program change table, two modulators, MIDI clock for the BPM delay, and the full SysEx format 1.03 (six dumps and requests, the identity reply); the 1.04 code's receiver and SysEx dispatch take the same messages | [midi-documented.md](https://wiki.jamtronix.com/midiverb-4/midi-documented/index.md) |
| S2 | Undocumented MIDI | from the 1.04 code: the Identity Reply's bytes, the mode messages received, no command beyond the documented opcodes (no firmware, memory, screen or key message); the parameter order inside a program is still not published | [midi-undocumented.md](https://wiki.jamtronix.com/midiverb-4/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the memory map from the 1.04 code: 64 KB program EPROM, 8 KB SRAM at `0x2000`, the LCD at `0x8000`, the effects chip's window at `0x9000`, the panel on the CPU's ports; the M4 effects chip's pins, clocks and microcode from [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html) | [hardware.md](https://wiki.jamtronix.com/midiverb-4/hardware/index.md) |
| S4 | Boot and firmware update | the reinitialise keys, the version display, the reset path, the ROM checksum and a **power-on test menu** of seven tests (its two keys not pinned), the Ghidra quick start; no update route but an EPROM swap | [boot-and-firmware.md](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the program and system records, from the SysEx document | [file-formats.md](https://wiki.jamtronix.com/midiverb-4/file-formats/index.md) |
| S6 | Menu map | complete at the level of modes and pages, from the reference manual, with the test menu from the code; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/midiverb-4/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A published SysEx format**: `F0 00 00 0E 11 nn cc … F7`, model byte `11`; six dumps (system info, program table, edit buffer, all 128 user programs, one program, store) and their requests (the dump opcode with bit 6 set). A received dump is loaded without anyone at the panel | documented ([Alesis, SysEx format 1.03](https://www.alesis.com/rscdn/982/documents/m4syx103.doc)) |
| F2 | **It answers a Universal Identity Request** sent to channel `7F`, with its channel, software version and revision: the way Alesis recommends finding a unit | documented |
| F3 | **The effects chip is Alesis's M4** (part 2-27-0031): 64 instructions of 32 bits per sample, two LFOs, an 8-bit SRAM for delay memory, a 24 MHz crystal, and a 12 MHz clock out to the CPU; its CPU-bus side latches addresses and selects the CPU's RAM and the LCD. Later units may carry the M4C | reported ([dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) |
| F4 | **PROG + D held at power-on** reinitialises the Utility settings and erases the user bank; **PROG + EDIT** shows the software version | documented ([reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf)) |
| F5 | Two MIDI modulators (pitch bend, aftertouch, note, velocity or CC 0–119) drive two parameters fixed by each of the 32 configurations; the BPM delay follows MIDI clock | documented |
| F6 | The program data block is 8 name bytes and 16 parameters, nibble-packed; the system status byte has a bit marked not to be altered | documented |
| F7 | **The CPU is an 8031/8032-class part** (a ROMless 8051) running a flat 64 KB program EPROM; MIDI uses its on-chip UART, not an external ACIA; reset jumps to `0x0124`, the UART interrupt at `0x0023` is MIDI in and out | code; the part class inferred from the code |
| F8 | **The Identity Reply** of 1.04 is `F0 7E <ch> 06 02 00 00 0E 00 00 11 00 01 00 04 00 F7`: Alesis `00 00 0E`, member `0x0011`, software 1.04, matching the image ([X4](https://wiki.jamtronix.com/midiverb-4/midi-undocumented/index.md#X4)) | code |
| F9 | **No command beyond the documented ones**: the SysEx dispatch takes the dumps and store (`00`–`05`) through a jump table at `0xBA60` and the requests (bit 6 set) through `0xBBB0`; there is no firmware-write, loader, memory-read, screen or key message | code |
| F10 | **A power-on test menu**: two buttons held at switch-on lead to an automatic test suite or an interactive menu of seven tests (ROM, RAM, LED, LCD, switches and encoder, MIDI loopback, DSP RAM); which two buttons is not pinned ([K2](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#K2)) | code |
| F11 | **No remote panel**: the LCD is written only by the display driver and the key bits only by the port scanner, so no message reads the screen or presses a key; the unit is controllable (program change, modulation) and its stored state readable (dumps) | code |
| F12 | **The memory map**: 8 KB SRAM at `0x2000`–`0x3FFF` (MIDI FIFOs, program and edit RAM), the LCD at `0x8000`/`0x8001`, the effects chip through `0x9000`–`0x900E`; the panel is not memory-mapped but scanned on ports P1 and P3 ([M6](https://wiki.jamtronix.com/midiverb-4/hardware/index.md#M6)–[M8](https://wiki.jamtronix.com/midiverb-4/hardware/index.md#M8)) | code |

## Sources

[sources.md](https://wiki.jamtronix.com/midiverb-4/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
