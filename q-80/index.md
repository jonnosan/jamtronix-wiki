# Kawai Q-80

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Kawai Musical Instruments |
| I2 | Model(s) covered | the Q-80 desktop sequencer. The later Q-80EX (its own update ROM, KP058F, by [Kawai's FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) and Q-80EXE (two MIDI outputs and Standard MIDI Files, by Kawai's description quoted on [Sonic State](https://www.sonicstate.com/synth/kawai_q80exemidi/)) are named where a source covers them |
| I3 | Firmware studied | none read. Kawai's update ROM for the Q80 is part P130B ([Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)); no version numbers found |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1988 (reported: reviewed in [Music Technology, Nov 1988](https://www.muzines.co.uk/articles/kawai-q80/1138)); the US manual is dated 1989 (documented: [owner's manual](https://www.manualslib.com/manual/997918/Kawai-Q-80.html)) |
| I8 | Latest official firmware | not found: Kawai names the update ROM P130B but no version or date (documented: [Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |
| I9 | Program storage | ROM (documented: [Kawai America's ROM upgrade FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z) gives the Q-80's update as a ROM part); held inside the unit, not loaded from disk (reported: [Sound On Sound, Feb 1989](https://www.muzines.co.uk/articles/fighting-hard/4495)); chip type, socket and CPU not known ([V1](https://wiki.jamtronix.com/q-80/boot-and-firmware/index.md#V1)) |
| I10 | Update path | a replacement ROM from Kawai, part P130B (documented); fitting it is a chip swap (inferred); by the [Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z) ([U1](https://wiki.jamtronix.com/q-80/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | not known; the CPU is unidentified, no emulator, disk tool or editor was found; MAME has no driver among its [Kawai drivers](https://github.com/mamedev/mame/tree/master/src/mame/kawai) |
| I12 | Hazards | SELECT held at power-on resets the unit (documented); that it clears songs and data is inferred; disk FORMAT and DUMP DELETE erase without a backup ([K1](https://wiki.jamtronix.com/q-80/menu-map/index.md#K1), [K2](https://wiki.jamtronix.com/q-80/menu-map/index.md#K2)) |
| I13 | How a custom build gets in | not known; a new ROM in place of the program ROM would be the route if it is socketed (inferred); none exists ([U1](https://wiki.jamtronix.com/q-80/boot-and-firmware/index.md#U1)) |

Rows I9 to I13 are the device's firmware starter.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete as Kawai documents it: the MIDI data format (transmitted, received and echoed messages) and the chart; the Q-80 has no SysEx of its own, it records and stores other devices' SysEx | [midi-documented.md](https://wiki.jamtronix.com/q-80/midi-documented/index.md) |
| S2 | Undocumented MIDI | not studied: no firmware read, nothing reported | [midi-undocumented.md](https://wiki.jamtronix.com/q-80/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the sockets and specification from the manual; no chip, CPU or address is known | [hardware.md](https://wiki.jamtronix.com/q-80/hardware/index.md) |
| S4 | Boot and firmware update | update ROM part number and a power-on reset from Kawai; nothing else | [boot-and-firmware.md](https://wiki.jamtronix.com/q-80/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage media and capacities documented; the disk format not decoded | [file-formats.md](https://wiki.jamtronix.com/q-80/file-formats/index.md) |
| S6 | Menu map | pages only: the 16 command menus and the System, Data Dump and Disk functions from the manual; a script can't press keys | [menu-map.md](https://wiki.jamtronix.com/q-80/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Kawai's own update and reset list** names the Q80's update ROM (P130B) and the Q80EX's (KP058F), and gives the same reset for both: hold SELECT while switching on | documented ([Kawai FAQ](https://kawaius.com/faq/how-do-i-upgrade-rom-or-reset-my-kawai-keyboard-models-m-through-z)) |
| F2 | The operating system is held in the unit and does not load from disk; the floppy holds only songs and SysEx files | reported ([Sound On Sound, Feb 1989](https://www.muzines.co.uk/articles/fighting-hard/4495)); documented (owner's manual) |
| F3 | The Q-80 defines no SysEx of its own: it records other devices' SysEx on tracks and keeps up to 64 KB of it in ten data files of 16 tracks and 999 blocks each, sent back and received from the DATA DUMP menu | documented ([owner's manual, pp. 185–192](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=195)) |
| F4 | MIDI sync: it sends clock, Start, Stop, Continue and Song Position as master (also while following tape sync), follows them with CLOCK set to MIDI, and sends and obeys Song Select | documented ([owner's manual, pp. 177–184, 198](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=187)) |
| F5 | 26,000 notes in ten songs of 32 tracks, battery-backed; a 3.5" 2DD disk holds 112 files, 150,000 notes; 96 clocks a beat | documented ([owner's manual, p. 200](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=210)) |

Related: [MC-50](https://wiki.jamtronix.com/mc-50/index.md), [QX5FD](https://wiki.jamtronix.com/qx5fd/index.md) and [MMT-8](https://wiki.jamtronix.com/mmt-8/index.md), other dedicated sequencers of the late 1980s.

## Sources

[sources.md](https://wiki.jamtronix.com/q-80/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
