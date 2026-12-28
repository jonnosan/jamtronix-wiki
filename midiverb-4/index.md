# Alesis MidiVerb 4

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the MidiVerb 4 (MidiVerb IV) half-rack stereo effects unit. The MicroVerb 4 and NanoVerb are reported to use the same M4 effects chip family ([dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)) and are not covered; the earlier [QuadraVerb](https://wiki.jamtronix.com/quadraverb/index.md) is another design |
| I3 | Firmware studied | none read. Software version 1.03 is the one Alesis's SysEx document was written for (March 1995) |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | by early 1995 (reported: [Sound On Sound review, Feb 1995](https://www.soundonsound.com/reviews/alesis-midiverb-iv)) |
| I8 | Latest official firmware | not found; 1.03 is the newest named in an Alesis document (documented, [SysEx format 1.03](https://www.alesis.com/rscdn/982/documents/m4syx103.doc)) |
| I9 | Program storage | Very probably an external program ROM beside an 8051-type CPU (inferred); part, size and socket not known; the effects run as microcode the CPU loads into the M4 chip ([P2](https://wiki.jamtronix.com/midiverb-4/hardware/index.md#P2)) |
| I10 | Update path | not known: no loader, update message or card is documented, so very probably a chip change (inferred); see [U1](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | 8051 disassembly (inferred, as the CPU is very probably 8051-type); [dtech.lv's M4 pin and instruction notes](https://dtech.lv/techarticles_alesis_m4c.html) for the effects chip (reported); no emulator of the unit or the M4 found; [MAME's midiverb.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/midiverb.cpp) runs the first MIDIverb's 80C31 firmware (reported) |
| I12 | Hazards | PROG + D at power-on erases the 128 user programs (documented); a received user-program dump replaces them at once; opcode `05` stores the edit buffer over a user slot ([K1](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#K1)) |
| I13 | How a custom build gets in | A new program ROM in place of the old one (inferred); whether it is socketed, and its size, are not known; undone by refitting the original (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Alesis's chart, the program change table, two modulators, MIDI clock for the BPM delay, and the full SysEx format 1.03 (six dumps and requests, the identity reply) | [midi-documented.md](https://wiki.jamtronix.com/midiverb-4/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the parameter order inside a program is not published | [midi-undocumented.md](https://wiki.jamtronix.com/midiverb-4/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the M4 effects chip's pins, clocks and microcode from [dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html); the CPU's kind inferred from it; no memory map | [hardware.md](https://wiki.jamtronix.com/midiverb-4/hardware/index.md) |
| S4 | Boot and firmware update | the reinitialise keys and the version display; no update route documented | [boot-and-firmware.md](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the program and system records, from the SysEx document | [file-formats.md](https://wiki.jamtronix.com/midiverb-4/file-formats/index.md) |
| S6 | Menu map | complete at the level of modes and pages, from the reference manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/midiverb-4/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A published SysEx format**: `F0 00 00 0E 11 nn cc … F7`, model byte `11`; six dumps (system info, program table, edit buffer, all 128 user programs, one program, store) and their requests (the dump opcode with bit 6 set). A received dump is loaded without anyone at the panel | documented ([Alesis, SysEx format 1.03](https://www.alesis.com/rscdn/982/documents/m4syx103.doc)) |
| F2 | **It answers a Universal Identity Request** sent to channel `7F`, with its channel, software version and revision: the way Alesis recommends finding a unit | documented |
| F3 | **The effects chip is Alesis's M4** (part 2-27-0031): 64 instructions of 32 bits per sample, two LFOs, an 8-bit SRAM for delay memory, a 24 MHz crystal, and a 12 MHz clock out to the CPU; its CPU-bus side latches addresses and selects the CPU's RAM and the LCD. Later units may carry the M4C | reported ([dtech.lv](https://dtech.lv/techarticles_alesis_m4c.html)); that the CPU is therefore an 8051-type part is inferred |
| F4 | **PROG + D held at power-on** reinitialises the Utility settings and erases the user bank; **PROG + EDIT** shows the software version | documented ([reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf)) |
| F5 | Two MIDI modulators (pitch bend, aftertouch, note, velocity or CC 0–119) drive two parameters fixed by each of the 32 configurations; the BPM delay follows MIDI clock | documented |
| F6 | The program data block is 8 name bytes and 16 parameters, nibble-packed; the system status byte has a bit marked not to be altered | documented |

## Sources

[sources.md](https://wiki.jamtronix.com/midiverb-4/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
