# Yamaha TX16W: undocumented MIDI

## Summary

Yamaha OS 2.06 was read off line for its load address, entry point, MIDI receive routines and I/O addresses ([Ghidra quick start](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#ghidra-quick-start)); the layout of the TX16W's own SysEx is not given in this folder, and no one has published it. What is known beyond the manual is
what the replacement OS does, and that its MIDI and RS-422 ports are plain 6850-type UARTs that a program on a floppy can drive as it likes.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | Yamaha OS: panel switches, parameter changes, bulk data | the manual says they exist (see [midi-documented.md](https://wiki.jamtronix.com/tx16w/midi-documented/index.md#system-exclusive)); the bytes are not published anywhere found | documented (existence); format unknown |
| U2 | Typhoon: Sample Dump Standard | sends a sample when asked from the panel, and goes into receive mode by itself when a computer sends one | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |
| U3 | Typhoon: any other SysEx | none handled | reported ([Typhoon FAQ](http://www.pierregander.com/typhoon/typhoon1.html)) |
| U4 | RS-422 (EXT. PORT) | the manual reserved it for later software. The hardware takes rates from 19.2 to 153.6 kbaud as Yamaha's OS sets them, and higher clocks are selectable | documented; reported ([Enoksson and Lidström](https://web.archive.org/web/2025/http://www.dompselaar.org/Yamaha/TX16W/MP/tx/tx16w.tec), [Sound On Sound](https://www.soundonsound.com/reviews/typhoon-os-yamaha-tx16w)) |

Typhoon also uses the RS-422 port to talk to a Macintosh's serial port (reported: [Typhoon FAQ, part 2](http://www.pierregander.com/typhoon/typhoon2.html)).

## How it was found

From the documents and pages linked in each row. Nothing was sent to a unit; what was read of the 2.06 code is in [boot-and-firmware.md](https://wiki.jamtronix.com/tx16w/boot-and-firmware/index.md#ghidra-quick-start).

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of Yamaha's panel-switch SysEx (U1). If it works like later Yamaha samplers (see [A3000 to A5000](https://wiki.jamtronix.com/a5000/midi-documented/index.md#switch-remote)), a script could press every key; whether the display can be read is unknown |
| Q2 | Whether the bulk dumps carry the `LM8953` name that starts the wave files (see [file-formats.md](https://wiki.jamtronix.com/tx16w/file-formats/index.md#wave-files)), as later Yamaha dumps carry `LM  0474` and the like (inferred) |
| Q3 | Whether any Yamaha OS version answers an Identity Request (the chart predates it) |
