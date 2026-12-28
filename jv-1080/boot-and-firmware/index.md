# Roland JV-880 and JV-1080: boot and firmware

## Firmware images

Each unit's program is in two parts: a mask ROM inside the CPU, and an external program ROM. Roland's service notes
treat them as a pair.

| ID | Unit | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|---|
| V1 | JV-880 | internal ROM, 32 KB | inside the H8/532 (HD6435328, IC16), Roland R15199810 | one part number known | documented; size reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp)) |
| V2 | JV-880 | program ROM, 256 KB | a mask ROM in a 32-pin socket (IC17); the service part is a programmed 27C020 EPROM, and a blank one is listed too | 1.00, 1.01 | documented; versions reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jv80.cpp), [Nuked-SC55](https://github.com/nukeykt/Nuked-SC55)) |
| V3 | JV-1080 | internal ROM, 64 KB | inside the SH-1 (IC15): mask ROM (HD6437034) or one-time-programmable (HD6477034) | not known | documented; size reported ([88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md)) |
| V4 | JV-1080 | program ROM, 1 MB | an 8 Mbit mask ROM (LH53880S, IC20, in a 42-pin socket) **or** two 4 Mbit EPROMs (TMS27C040, IC16 and IC19, in 32-pin sockets); Roland also lists blank TMS27C040s as service parts | not known | documented |
| V5 | both | wave ROMs | soldered mask ROMs; reading them in the emulators needs a descrambling step | one set each | documented; descrambling reported ([giulioz/jv880_juce](https://github.com/giulioz/jv880_juce)) |

The JV-880 service notes say that a program revision may replace both the CPU and IC17, since part of the program is
in the CPU (documented). Roland never published an image of either unit's program.

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | after power-on the outputs are muted for a few seconds by a protection circuit | documented |
| B2 | the unit starts in the mode set by the system's power-up mode (JV-1080) | documented |
| B3 | the JV-1080's memory test reports which part failed: CPU, program ROM, the pairing of the two ("ROM Combination Error"), the RAM, or a wave ROM | documented |

### Power-on keys and hidden modes

| ID | Unit | Keys | What happens | Erases | Tag |
|---|---|---|---|---|---|
| K1 | JV-880 | **EDIT + COMPARE** (TONE SWITCH 3) held at power-on | the test mode: the ROM version and its date, then eleven tests (LCD, memory, RAM card, expansion board, switches, LEDs and encoder, MIDI, sound, effects, memory initialisation, exit), chosen with the DATA dial or CURSOR | only by test 10, which loads the factory presets | documented (service notes) |
| K2 | JV-1080 | power on; **SHIFT + ENTER** for ROM Play; then press the **VALUE** knob while holding two cursor-page buttons (the scan shows them as up and down arrows) | the test mode: the program version at the top right, then six tests (memory, LCD and encoder, switches and LEDs, cards, MIDI, sound), chosen with the number buttons | **yes: internal memory is initialised on entry, and leaving loads the factory data** | documented (service notes); which two buttons inferred |
| K3 | JV-1080 | SHIFT + ENTER | ROM Play, the demo songs | no | documented |
| K4 | JV-880 | UTILITY, then ROM Play | the demo songs | no | documented |

The JV-1080's test leaves by `[8/16]` then VALUE; a single test is left by PREVIEW with the same two buttons held, and
only once it shows OK (documented).

## Firmware update

| ID | Route | Tag |
|---|---|---|
| U1 | **Replace the chips.** No loader over MIDI, card or anything else is documented or reported for either unit; Roland's support pages offer no update file | documented (service parts); no loader inferred |
| U2 | A revision may need the CPU as well as the program ROM, since part of the program is in the CPU's mask ROM; on the JV-1080 the test mode checks the pairing | documented |
| U3 | On the JV-1080 the program ROM can be fitted as two EPROMs instead of the mask ROM, so a build of one's own fits as two 27C040s (or one 8 Mbit part in the 42-pin socket) | documented (the two fittings); inferred (for a custom build) |
| U4 | Back up user memory by bulk dump (Utility) or a DATA card first: the test modes and chip changes may lose it | documented |
| U5 | The later JV-1010 does take updates as MIDI files in a power-on update mode; [yonie/jv-1010-mods](https://github.com/yonie/jv-1010-mods) patches that update. The JV-880 and JV-1080 have no counterpart | reported ([altstrument: JV-1010](https://altstrument.org/devices/roland-jv-1010/)); the last clause inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | The JV-1080's program versions and dates, and what each changed |
| Q2 | Which JV-1080 units carry the OTP CPU, and whether its internal ROM differs from the mask part's |
| Q3 | Whether the JV-880's 1.01 needs a different CPU from 1.00 |
| Q4 | What the internal ROM holds in each unit (boot code, tables, the test mode) and how it calls into the external ROM |
