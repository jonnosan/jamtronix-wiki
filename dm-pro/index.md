# Alesis DM Pro

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis Studio Electronics |
| I2 | Model(s) covered | the **DM Pro** (1999), a 1U 64-voice drum module with 16 trigger inputs, a Q20-derived effects processor and a PCMCIA card slot for ROM QCards and SRAM or flash cards. Relatives here: the [HR-16](https://wiki.jamtronix.com/hr-16/index.md), [SR-16](https://wiki.jamtronix.com/sr-16/index.md), [SR18](https://wiki.jamtronix.com/sr18/index.md) and [QuadraVerb](https://wiki.jamtronix.com/quadraverb/index.md); its siblings the DM5 and the QS synthesizers (which share the card format) are not covered |
| I3 | Firmware studied | **2.00** (main and trigger EPROMs, both dated 27 Dec 1999), shared publicly ([sources.md](https://wiki.jamtronix.com/dm-pro/sources/index.md#firmware-builds-read)); read for its text, vectors, register block and MIDI and SysEx receive; the panel scan not found. Offsets here are in the main image with each 16-bit word's bytes swapped |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1999: the SysEx specification is dated 25 Jan 1999 and the unit was reviewed June 1999 (documented; reported: [Sound On Sound](https://www.soundonsound.com/reviews/alesis-dm-pro)) |
| I8 | Latest official firmware | 2.00 (27 Dec 1999): its version screen reads "DMPro v2.00" (code), and the images' notes call it the latest (reported); Alesis's own pages name only 1.02 ([product page](https://www.alesis.com/products/view/dm-pro-drum-module), documented); no update file is published |
| I9 | Program storage | Two socketed EPROMs, main and trigger (reported: the images' notes); the main program on a 40-pin 27C4002 (512 KB, 16 bits wide) and the trigger program on a 28-pin 27C512 (64 KB); sizes code; see [V1](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#V1) |
| I10 | Update path | An EPROM swap (inferred, from the sockets: reported); Alesis published no update file or loader ([U1](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | an H8/500 disassembler for the H8/510 (inferred); Ghidra with an H8/500 module on the byte-swapped image, as for the [QSR](https://wiki.jamtronix.com/qsr/index.md); [gearmulator's H8/510 core](https://github.com/dsp56300/gearmulator/tree/main/source/cpu/h8500) (reported); for the card and SysEx side, [JSynthLib's DM Pro driver](https://github.com/jpcaruana/jsynthlib/tree/master/src/main/java/org/jsynthlib/drivers/alesis/dmpro) (reported); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | SysEx can erase and write any 128 KB sector of a flash card with no prompt (documented); see [X9](https://wiki.jamtronix.com/dm-pro/midi-documented/index.md#X9); card load replaces the user bank ([K2](https://wiki.jamtronix.com/dm-pro/menu-map/index.md#K2)) |
| I13 | How a custom build gets in | not known; the documented card protocol carries data, not code ([U2](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md#U2)); a ROM change is the likely route (inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: Alesis's SysEx specification v1.00 (every opcode, the packing, the data layouts), the device inquiry, the chart | [midi-documented.md](https://wiki.jamtronix.com/dm-pro/midi-documented/index.md) |
| S2 | Undocumented MIDI | none: firmware 2.00 receives exactly the documented opcodes, and note chase is `18` | [midi-undocumented.md](https://wiki.jamtronix.com/dm-pro/midi-undocumented/index.md) |
| S3 | Hardware and memory map | I/O and specifications; the card interface; the main chips from the service manual's schematic: an H8/510, an Alesis SG2 voice and effects chip, battery SRAM | [hardware.md](https://wiki.jamtronix.com/dm-pro/hardware/index.md) |
| S4 | Boot and firmware update | a version display, a re-initialise key, **a 9-item test menu in the firmware** (entry not found); no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/dm-pro/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the documented dump layouts; flash and SRAM cards (8 banks on 512 KB; up to 8 MB of samples) | [file-formats.md](https://wiki.jamtronix.com/dm-pro/file-formats/index.md) |
| S6 | Menu map | pages: the three modes and the store functions; a script can edit any parameter by SysEx but not press keys | [menu-map.md](https://wiki.jamtronix.com/dm-pro/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The card slot is reachable over MIDI**: SysEx opcodes `11` erase a 128 KB sector, `12` write a 1 KB block (8-for-7 packed, with a 7-bit sum), `13` read a 1 KB block back, and the unit answers ACK `14` or NACK `15` with an error code; Alesis's Sound Bridge builds flash sound cards this way through the DM Pro | documented ([SysEx specification v1.00](https://www.alesis.com/rscdn/1578/documents/dmprosysex_v10.pdf)) |
| F2 | Opcode `10` edits **any parameter by mode, function, page and drum**, and the unit shows the edit on its display; `18` moves the display as Note Chase does | documented |
| F3 | The cards must be 5 V flash with 64 KB sectors that answer Am29F040 commands; the unit cannot tell a card's size, so a sender that goes past the end can alias onto lower sectors | documented |
| F4 | The DM Pro answers a Universal Device Inquiry: family `19 00`, member `00 00`, then the software version as four ASCII digits | documented |
| F5 | Two version numbers, the main program's and the trigger program's (KIT, then both CURSOR keys held), point to a separate trigger processor with its own program | documented; inferred (the processor) |
| F6 | No custom firmware or emulator is known; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |
| F7 | **A 9-item test menu is in the 2.00 firmware**: TEST EPROM, SRAM, MIDI I/O, FX DRAM, SOUND ROM, SWITCHES, Encdr/LED, Display and AUDIO (Press STORE), with result screens such as EPROM CHECKSUM, PROCESSOR SRAM and EFFECTS DRAM; how it is opened was not found | code |
| F8 | **2.00 (December 1999) is later than the 1.02 Alesis names**; the main EPROM is 16 bits wide, and its words read in the CPU's order only with their two bytes swapped, as the big-endian H8/510 reads it | code; documented (the CPU) |

## Sources

[sources.md](https://wiki.jamtronix.com/dm-pro/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
