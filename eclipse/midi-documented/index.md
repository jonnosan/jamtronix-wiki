# Eventide Eclipse: documented MIDI implementation

What Eventide documents, restated in our own words. Nothing was tried on a unit.

## Sources

Eventide's [Eclipse user manual](https://s3.amazonaws.com/com.eventide.downloads/Product+Manuals/EclipseUserManual.pdf)
(manual and software release 4.0.2, May 2018): the back panel, program loading from MIDI, external controllers, MIDI
setup, the serial port and dumps; and Eventide's release notes for [V3.51](https://www.eventideaudio.com/downloads/eclipse-version-3-51-release-notes/)
(with V3.5) and [V4.01](https://www.eventideaudio.com/downloads/eclipse-v4-release-notes/). Details in
[sources.md](https://wiki.jamtronix.com/eclipse/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In on a 7-pin DIN (pins 6 and 7 carry power from the Remote Power In jack to a pedal board, and the board can be sent data on it); MIDI Out and Thru on 5-pin DINs; Thru echoes In whenever the unit is on | documented |
| N2 | Channel | off (all MIDI ignored), 1–16 (a base channel; each external controller's channel is set relative to it) or omni | documented |
| N3 | SysEx device ID | off (SysEx disabled) or 1–127, factory 1; every SysEx message sent or received carries it; two units with the same ID can control each other | documented |
| N4 | SysEx frame | not given in the manual: no header, maker ID or layout; the code's frame is in [U1](https://wiki.jamtronix.com/eclipse/midi-undocumented/index.md#U1) | documented (that it is not given) |
| N5 | Serial port | when enabled, everything sent to MIDI Out also goes out of the RS-232 port, and commands are taken from either; while one port is mid-command the other is ignored | documented |
| N6 | Transmit speed | a setting from 1 to 10 slows SysEx output for slow receivers | documented |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change | loads a program when enabled, on the base channel (or any, in omni), through the current MIDI map | manual, program loading | documented |
| M2 | MIDI maps 1–3 | three tables from program change number to program; factory: map 1 to factory programs 100–199, map 2 to internal 0–99, map 3 to card 500–599; each entry editable | manual | documented |
| M3 | Bank select (CC 0) then program change | random access to all programs 0–999: the bank is the hundreds digit, the program change the rest; the bank is kept until the next bank select | manual | documented |
| M4 | Bank select 101, 102, 103 | return to MIDI map 1, 2 or 3 | manual | documented |
| M5 | Controllers as modulation sources | 16 external controllers, each from a pedal, a footswitch or MIDI: CC 1, 2, 4, 7, 8, 10, 11, 16–23; switch controllers 64–67 and 69; any CC 0–127 (coarse), or a CC 0–31 paired with CC+32 (14-bit); channel pressure; pitch bend; note number; note-on as a trigger; program change as a trigger; MIDI clock tempo (BPM/480); start and stop as triggers | manual, external controllers | documented |
| M6 | Capture | an external controller can learn the first MIDI message received | manual | documented |
| M7 | Dedicated controllers | next program, previous program, effect block A bypass, block B bypass, whole-unit bypass, each from a pedal or a MIDI source; momentary or on/off switching; reversible sense (from 3.51) | manual; 3.51 notes | documented |
| M8 | Notes | played into synth-like programs; mono or poly; pressure per channel or per key; pitch-bend range 0–24 semitones | manual, MIDI setup | documented |
| M9 | MIDI clock in | sets the tempo when the tap source is MIDI clock | manual, tempo | documented |
| M10 | MIDI clock out | sent at the system tempo when enabled | manual, MIDI setup | documented |

### System exclusive

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | Parameter change, sent | with Sequence Out on, every parameter change and program load is sent as SysEx; played back, the messages make the same changes | manual, MIDI setup | documented; bytes not given |
| X2 | Dump: current program | sent from the Dump page; received, it loads the program | manual, dumps | documented; bytes not given |
| X3 | Dump: internal programs | sent from the Dump page; received, it erases internal memory and replaces it | manual, dumps | documented; bytes not given |
| X4 | Dump: system setup | the SETUP and LEVELS values; received, it replaces them | manual, dumps | documented; bytes not given |
| X5 | Remote functions for E-Control | from 3.5, H8000-compatible MIDI remote functions for Eventide's E-Control plug-in | 3.5 notes | documented (that they exist); bytes not given |

## Where the unit differs from the documents

Nothing was tried on a unit. Eventide's notes list MIDI fixes by version: bank select ignored the channel setting when
omni was off (fixed in 4.01); remote bypass controls did not act until changed (fixed in 4.01); main remote bypass did
not work (fixed in 3.51) (documented).
