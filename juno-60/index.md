# Roland Juno-60

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland |
| I2 | Model(s) covered | the Juno-60 (JU-60), a six-voice analogue polysynth with 56 patches and DCB; the earlier Juno-6 shares its assigner program but has no patch memory (documented: service notes, the shared program; reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_Juno-60), the Juno-6; [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp), its image) |
| I3 | Firmware studied | the `-238` assigner (IC56), 2 KB, from a public firmware collection where it is labelled Juno-6; it is the image MAME's juno6 set names. Read for the DCB set-up and receive check only; the panel CPU's `-028` program is not public. Addresses here are in that image |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1982 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_Juno-60)); service notes dated 10 Apr 1983 (documented) |
| I8 | Latest official firmware | assigner µPD8049C-380 (documented: service notes); no date found |
| I9 | Program storage | Mask ROM in two NEC µPD8049C MCUs, 2 KB each (documented, inferred); assigner IC56, panel IC14; see [V1](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#V1) |
| I10 | Update path | None but a chip swap: Roland's `-238` to `-380` assigner change (documented); see [U1](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#U1) |
| I11 | Tools to start with | Ghidra's 8048 language or MAME's MCS-48 disassembler (inferred); [MAME's juno6](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp) maps the CPU board, no sound (reported); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | The RAM test at power-on erases all 56 patches (documented); a tape LOAD overwrites all of them; see [K3](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#K3) |
| I13 | How a custom build gets in | A replacement CPU in a socket where IC56 was, as the [Tubbutec Juno-66](https://tubbutec.de/juno-66/) does (reported); undone by refitting the 8049; see [U2](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md#U2) |
| I14 | Presets | 56 user patches in 7 banks of 8, factory-filled (documented) |
| I15 | Processor | two NEC µPD8049C (MCS-48), with two 8253 counters for the DCOs; analogue voices with IR3109 VCFs and BA662 VCAs (documented: service notes) |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none: no MIDI; the DCB key code is documented in full in the service notes | [midi-documented.md](https://wiki.jamtronix.com/juno-60/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: no MIDI; the assigner's DCB code matches the service notes | [midi-undocumented.md](https://wiki.jamtronix.com/juno-60/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chips, the RAM and latch selection and the voice circuit from the service notes; no address table | [hardware.md](https://wiki.jamtronix.com/juno-60/hardware/index.md) |
| S4 | Boot and firmware update | the CPU parts, the one known dump, three documented test modes, the Juno-66 replacement | [boot-and-firmware.md](https://wiki.jamtronix.com/juno-60/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the patch RAM and the tape modulation; the tape framing not decoded | [file-formats.md](https://wiki.jamtronix.com/juno-60/file-formats/index.md) |
| S6 | Menu map | complete for the stock unit (memory, tape and test states), from the manuals; no script can press keys | [menu-map.md](https://wiki.jamtronix.com/juno-60/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Two mask-ROM 8049s run the unit**: IC56 on the CPU board assigns keys and loads the two 8253 counters that clock the DCOs; IC14 on panel board B reads the knobs (by successive approximation in software), keeps the patches in 1 KB of battery RAM and runs the tape interface | documented ([service notes](https://archive.org/details/roland_JUNO-60_SERVICE_NOTES)) |
| F2 | **Three service test modes**: KEY TRANSPOSE held at power-on (unison, rotary and non-rotary assignment on the ARPEGGIO MODE switch); a bare plug in PATCH SHIFT (display `11`, test banks 8 and 9); and with the plug, CHORUS OFF + II at power-on, a RAM test that erases every patch | documented ([service notes](https://archive.org/details/roland_JUNO-60_SERVICE_NOTES)) |
| F3 | **DCB**: an 8251A at 31,250 bit/s, 8 data bits, odd parity, 2 stop bits; blocks of identifier, data, end mark `FF`; the Juno-60 sends and takes only key codes (`FE`, six channels, bit 7 the gate) and ignores the patch code `FD` | documented ([service notes](https://archive.org/details/roland_JUNO-60_SERVICE_NOTES)) |
| F4 | **The assigner's `-238` image is in [MAME's juno6 set](https://github.com/mamedev/mame/blob/master/src/mame/roland/juno6.cpp)** (2,048 bytes); no image of the panel CPU `-028` or of the `-380` was found | reported |
| F5 | The one assigner program serves the Juno-6 and Juno-60, reading the model from a port pin at reset | documented ([service notes](https://archive.org/details/roland_JUNO-60_SERVICE_NOTES)) |
| F6 | **Tape**: about 340 bit/s, a 0 four cycles at 1.36 kHz and a 1 seven at 2.38 kHz; the whole memory in about 50 s | documented |
| F7 | MIDI only from outside: Roland's MD-8 box, the [Kenton Pro-DCB](https://kentonuk.com/product/pro-dcb-mk3/), the internal [Miditec MK-60](https://archive.org/details/Miditec_MK-60_Roland_Juno-60_MIDI_Retrofit_1989), or the [Tubbutec Juno-66](https://tubbutec.de/juno-66/) CPU replacement, which ends the DCB | documented (MD-8); reported (the rest) |

## Sources

[sources.md](https://wiki.jamtronix.com/juno-60/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
