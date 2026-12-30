# Roland JV-880 and JV-1080: boot and firmware

## Firmware images

Each unit's program is in two parts: a mask ROM inside the CPU, and an external program ROM. Roland's service notes
treat them as a pair.

| ID | Unit | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|---|
| V1 | JV-880 | internal ROM, 32 KB | inside the H8/532 (HD6435328, IC16), Roland R15199810 | one part number known | documented; size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| V2 | JV-880 | program ROM, 256 KB | a mask ROM in a 32-pin socket (IC17); the service part is a programmed 27C020 EPROM, and a blank one is listed too | 1.00, 1.01 | documented; versions reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp), [Nuked-SC55](https://github.com/nukeykt/Nuked-SC55)) |
| V3 | JV-1080 | internal ROM, 64 KB | inside the SH-1 (IC15): mask ROM (HD6437034) or one-time-programmable (HD6477034); not in the dump read here, and it holds the reset and start-up code (inferred: the program ROM's table has no reset address inside itself, [B4](#B4)) | not known | documented; size reported ([88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)) |
| V4 | JV-1080 | program ROM, 1 MB | an 8 Mbit mask ROM (LH53880S, IC20, in a 42-pin socket) **or** two 4 Mbit EPROMs (TMS27C040, IC16 and IC19, in 32-pin sockets); Roland also lists blank TMS27C040s as service parts | 1.02 (NU-10B, 1994/09/12) read here; others not known | documented; version code |
| V5 | both | wave ROMs | soldered mask ROMs; reading them in the emulators needs a descrambling step | one set each | documented; descrambling reported ([giulioz/jv880_juce](https://github.com/giulioz/jv880_juce)) |

The JV-880 service notes say that a program revision may replace both the CPU and IC17, since part of the program is
in the CPU (documented). Roland never published an image of either unit's program. The JV-1080's 1.02 program ROM was read
for this folder from a dump shared by an owner (size and SHA-256 in [sources.md](https://wiki.jamtronix.com/jv-1080/sources/index.md)); the JV-880's 1.01 is read in
[its own folder](https://wiki.jamtronix.com/jv-880/boot-and-firmware/index.md).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | after power-on the outputs are muted for a few seconds by a protection circuit | documented |
| B2 | the unit starts in the mode set by the system's power-up mode (JV-1080) | documented |
| B3 | the JV-1080's memory test reports which part failed: CPU, program ROM, the pairing of the two ("ROM Combination Error"), the RAM, or a wave ROM | documented |
| B4 | JV-1080: the program ROM starts with a table of four-byte big-endian addresses laid out like the SH-1's exception vectors; its entries land on function starts in the image at `0x0A000000` (vector 4 at `0x0A02882E`), some on the CPU's internal RAM at `0x0FFFF000`, but its reset slot does not point into the image, so reset runs from the internal ROM | code; the reset path inferred |
| B5 | JV-1080: the main loop (`0x0A021264`), an event-flag dispatcher that never returns, clears the test-mode flag in battery RAM (`0x0901ED5C`) when it starts | code |

### Power-on keys and hidden modes

| ID | Unit | Keys | What happens | Erases | Tag |
|---|---|---|---|---|---|
| K1 | JV-880 | **EDIT + COMPARE** (TONE SWITCH 3) held at power-on | the test mode: the ROM version and its date, then eleven tests (LCD, memory, RAM card, expansion board, switches, LEDs and encoder, MIDI, sound, effects, memory initialisation, exit), chosen with the DATA dial or CURSOR | only by test 10, which loads the factory presets | documented (service notes) |
| K2 | JV-1080 | power on; **SHIFT + ENTER** for ROM Play; then press the **VALUE** knob while holding two cursor-page buttons (the scan shows them as up and down arrows) | the test mode: the program version at the top right, then six tests (memory, LCD and encoder, switches and LEDs, cards, MIDI, sound), chosen with the number buttons | **yes: internal memory is initialised on entry, and leaving loads the factory data** | documented (service notes); which two buttons inferred; code: in 1.02 the test menu text (from `0x0A04FAB8`) names Memory, LCD, SW, Card, MIDI, SOUND, LED and Initialize pages |
| K3 | JV-1080 | SHIFT + ENTER | ROM Play, the demo songs | no | documented |
| K4 | JV-880 | UTILITY, then ROM Play | the demo songs | no | documented |

The JV-1080's test leaves by `[8/16]` then VALUE; a single test is left by PREVIEW with the same two buttons held, and
only once it shows OK (documented).

In the JV-1080's 1.02 code the test routines sit around `0x0A029000`–`0x0A02AFFF`. The initialise routine
(`0x0A029DE4`) ends with a plain completion message when the flag at `0x0901ED5C` is clear and a test-mode variant when
it is set; the main loop clears the flag at start-up ([B5](#B5)). Where the keys of K2 are read was not found in the
program ROM; it may be in the internal ROM (code; inferred).

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | **Replace the chips.** No loader over MIDI, card or anything else is documented or reported for either unit; Roland's support pages offer no update file | documented (service parts); no loader inferred |
| U2 | A revision may need the CPU as well as the program ROM, since part of the program is in the CPU's mask ROM; on the JV-1080 the test mode checks the pairing | documented |
| U3 | On the JV-1080 the program ROM can be fitted as two EPROMs instead of the mask ROM, so a build of one's own fits as two 27C040s (or one 8 Mbit part in the 42-pin socket) | documented (the two fittings); inferred (for a custom build) |
| U4 | Back up user memory by bulk dump (Utility) or a DATA card first: the test modes and chip changes may lose it | documented |
| U5 | The later JV-1010 does take updates as MIDI files in a power-on update mode; [yonie/jv-1010-mods](https://github.com/yonie/jv-1010-mods) patches that update. The JV-880 and JV-1080 have no counterpart | reported ([altstrument: JV-1010](https://altstrument.org/devices/roland-jv-1010/)); the last clause inferred |

## Ghidra quick start

All rows: code (the JV-1080 1.02 read), unless a row says otherwise.

| ID | Row | What it says |
|---|---|---|
| J1 | Image | the 1.02 program ROM, 1,048,576 bytes (size and SHA-256 in [sources.md](https://wiki.jamtronix.com/jv-1080/sources/index.md)), loaded as one block at `0x0A000000`: file offset X is CPU address `0x0A000000` + X. A load at `0x0` leaves almost nothing as code. The internal 64 KB ROM is not in the dump, so the reset path can't be followed |
| J2 | Language | Ghidra's built-in SuperH, `SuperH:BE:32:SH-1`, raw binary loader, compiler spec default |
| J3 | Memory blocks | add uninitialised blocks for the battery RAM from `0x09000000`, the internal RAM `0x0FFFF000`–`0x0FFFFFFF` and the on-chip registers from `0x05FFFE00` (the SH7034's; documented by Hitachi); the serial ports SCI0 at `0x05FFFEC0` and SCI1 at `0x05FFFEC8` ([ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/jv-1080/ghidra-labels.csv)); which SCI carries MIDI is not pinned |
| J4 | Entry points | the four-byte addresses in the table at `0x0A000000` ([B4](#B4)), e.g. vector 4 at `0x0A02882E`; entries that point to `0x0FFFFxxx` are code copied into the internal RAM, from where in the image is not known |
| J5 | Where to start | main loop `0x0A021264`; SysEx receiver `0x0A0155E8` (sums the bytes and checks the 7-bit total at `F7`); control-change router `0x0A011498`; test-mode initialise `0x0A029DE4`; test menu text from `0x0A04FAB8`; the test-mode flag `0x0901ED5C` |
| J6 | Traps | the control-change router (`0x0A011498`) splits on Hold, Portamento, Sostenuto and Soft and looks like a message dispatcher, but SysEx goes to `0x0A0155E8`. Interrupt entries that point to the internal RAM have no code in the image at that address. The image also names other Roland models (JV-990, JV-80, JD-800, JD-990) in its text; what for is not known |

## Open questions

| ID | Question |
|---|---|
| Q1 | The JV-1080's program versions other than 1.02, their dates, and what each changed |
| Q2 | Which JV-1080 units carry the OTP CPU, and whether its internal ROM differs from the mask part's |
| Q3 | Whether the JV-880's 1.01 needs a different CPU from 1.00 |
| Q4 | What the internal ROM holds in each unit and how it calls into the external ROM; for the JV-1080 its reset path, where the test-mode keys are read and what fills the internal RAM need a read of the CPU's ROM |
| Q5 | What else sets the JV-1080's test-mode flag at `0x0901ED5C`, and which of the eight test pages in the 1.02 text are the service notes' six |
