# Roland SH-101

The SH-101 (1982) is a one-oscillator analogue monosynth with a 32-key keyboard, an arpeggiator and a 100-step
sequencer. It has **no MIDI**: CV/GATE in and out, an external clock input and a hold pedal jack are its only control
connections. Everything is run by one Toshiba TMP80C49 microcontroller whose program is in the chip's own mask ROM.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the SH-101 keyboard (documented). The MC-202, built on the same voice, is not covered |
| I3 | Firmware studied | none read here. The program is the TMP80C49P-6-**7301** mask (documented: service notes' parts list); no addresses in this folder are from our own reading |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1982 (documented: the service notes are dated 1 Nov 1982; reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_SH-101)) |
| I8 | Latest official firmware | not found: one mask program, 7301, is named in the service notes (documented) |
| I9 | Program storage | Mask ROM inside the TMP80C49P CPU (IC6), 2 KB; see [V1](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#V1); the part name is documented, its 2 KB ROM is the 8049's (inferred) |
| I10 | Update path | None: a mask ROM, no loader (documented: no update in the manuals; inferred: none possible); see [U1](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra's built-in 8048 processor (inferred: the 80C49 is MCS-48); [MAME's mcs48 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/mcs48), no SH-101 driver (reported); [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled) is a commented disassembly (reported) |
| I12 | Hazards | Static through the jacks can make the CPU overrun (documented: service notes); removing the batteries for over a minute without the adaptor loses the sequence (documented); see [K1](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#K1) |
| I13 | How a custom build gets in | Replace the CPU with a board in a socket, as [Tubbutec's SH-1oh1](https://tubbutec.de/sh-1oh1/) does (reported); the stock CPU is soldered, so a socket is fitted first; undone by refitting the 80C49; see [U2](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#U2) |
| I14 | Presets | none: no patch memory; the panel is the sound. The sequencer holds one sequence of up to 100 steps (documented) |
| I15 | Processor | Toshiba TMP80C49P-6-7301 (MCS-48), 6 MHz ceramic resonator (documented: service notes) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: the SH-101 has no MIDI; its CV/GATE, clock and hold connections are listed instead | [midi-documented.md](https://wiki.jamtronix.com/sh-101/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: no MIDI port; what the program does at its other inputs is noted | [midi-undocumented.md](https://wiki.jamtronix.com/sh-101/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips and voice from the service notes; the CPU's ports and RAM use from [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled) | [hardware.md](https://wiki.jamtronix.com/sh-101/hardware/index.md) |
| S4 | Boot and firmware update | the mask program, the documented test mode, no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the sequence lives in the CPU's battery-backed RAM; no dump route | [file-formats.md](https://wiki.jamtronix.com/sh-101/file-formats/index.md) |
| S6 | Menu map | complete for the panel modes and the test mode, from the manuals; no script can press keys | [menu-map.md](https://wiki.jamtronix.com/sh-101/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A test mode**: hold LOAD and KEY TRANSPOSE while switching on. PLAY, the three arpeggio buttons and LOAD then set fixed key-CV, range and gate levels for adjustment; HOLD, or a power cycle, leaves it ([K2](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#K2)) | documented (service notes) |
| F2 | One CPU does everything: a Toshiba TMP80C49P-6-7301 at 6 MHz scans the keys and buttons, runs the arpeggiator and sequencer, and drives a D/A converter whose output a 4052 routes to CV OUT, the VCO and the random source | documented (service notes); reported (the routing: [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |
| F3 | The program sits in the CPU's mask ROM; an owner's read of the 2 KB internal ROM is public, and [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled) is a commented disassembly of it | reported |
| F4 | The 100-step sequence lives in the 80C49's own RAM, bytes `1B`–`7F`, kept by the batteries; there is no way to dump or load it from outside | reported ([joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)); documented (only the keyboard loads it) |
| F5 | With the envelope's GATE/TRIG switch at LFO the keyboard takes the lowest note; otherwise the last note | reported ([joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |
| F6 | MIDI is added by replacing the CPU: [Tubbutec's SH-1oh1](https://tubbutec.de/sh-1oh1/) plugs into a socket fitted in place of the 80C49 and adds MIDI in and out, a larger sequencer, accent and a second envelope; it takes firmware updates | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/sh-101/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
