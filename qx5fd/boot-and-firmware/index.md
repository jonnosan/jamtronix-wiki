# Yamaha QX5FD: boot and firmware

## Firmware images

| ID | Part | Where it lives | Versions | Tag |
|---|---|---|---|---|
| V1 | Program | a 64 KB mask ROM, Yamaha part XE724B0; its self-test names firmware V1.00 of 8 Jun 1988 | the MIDI implementation chart is version 1.0 of 1 Mar 1988 | code (the ROM); documented (the chart); reported (the part, from the dump's label) |

No image is linked here; Yamaha never published one. MAME has no QX5FD driver to name builds ([MAME's Yamaha folder](https://github.com/mamedev/mame/tree/master/src/mame/yamaha), 28 Dec 2026).

## Boot sequence

| ID | Step | Tag |
|---|---|---|
| B1 | No power-on key combination is described in the manual pages read; the code has one: at reset it reads the panel's key matrix and, on one of three patterns, runs a factory self-test (TEST PROGRAM V1.00, 1988.06.08) instead of the sequencer | documented (none described); code (the self-test) |
| B2 | At power-on every Setup, MIDI 1 and MIDI 2 setting returns to its default (the setup memory chart, p. 59); each disk file saves the setup with its tracks, and Load Setup restores it. The QX5 kept its settings through power-off and had four setup memories; the QX5FD has neither | documented ([QX5FD owner's manual](https://www.polynominal.com/yamaha-qx5fd/assets/files/yamaha-qx5fd-manual.pdf), p. 57–59; [QX5 owner's manual](https://www.polynominal.com/YAMAHA-Qx5/assets/files/yamaha-qx5-manual.pdf)) |
| B3 | Whether the tracks and macros survive power-off is not stated in the pages read; the reset of the settings suggests that nothing is battery-backed | inferred |
| B4 | When a disk is in the drive at Load/Save, the unit reads its directory and shows NO DISK, NO DIRECTORY (unreadable or wrong format) or NO FILE | documented |

## Firmware update

| ID | Step | Tag |
|---|---|---|
| U1 | No update route is documented and no updated version was found. Load/Save reads only song files; no job loads a program | documented (the jobs); the rest not known |
| U2 | Before any work on the unit, save every track and macro to disk or send them as a SysEx dump ([S1](https://wiki.jamtronix.com/qx5fd/midi-documented/index.md#S1)) | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the mask ROM is socketed, and which EPROM would fit in its place |
| Q2 | Which panel keys give the three self-test patterns, and what each variant tests |
| Q3 | Whether there was more than one firmware version |
| Q4 | Whether the sequence memory is battery-backed |
