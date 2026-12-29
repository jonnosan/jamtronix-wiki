# Alesis HR-16 and HR-16B: undocumented MIDI

## Summary

None found. The SysEx remote control (select, record, step edit, voice change, erase) is not in the owner's manual, but
Alesis documents all eleven commands in the service manual, so they are listed in [midi-documented.md](https://wiki.jamtronix.com/hr-16/midi-documented/index.md).
No other messages are reported. In 1.07's code, read here, the MIDI/UTIL list ends at 14 SONG LOOP, with no SYSEX ENABLE item (code; [F8](https://wiki.jamtronix.com/hr-16/index.md#F8)); whether 1.07 answers commands `01`–`0A` was not traced. The 1.07 program has no way over MIDI to read the screen or press the panel's other buttons (code).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

From Alesis's owner's and service manuals, the MAME driver ([alesis.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)),
which runs the program but does not emulate MIDI in detail, and magazine reviews. The 1.07 image was then read in Ghidra, descrambled ([X1](https://wiki.jamtronix.com/hr-16/boot-and-firmware/index.md#X1)): its screen text and the serial interrupt.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which version added commands `01`–`0A` and SYSEX ENABLE (after 1.07 for SYSEX ENABLE, code); whether 1.07 answers the commands |
| Q2 | Whether the program accepts command bytes above `0A`; the service manual calls `00`–`0A` all the possible commands |
| Q3 | What an HR-16 sends in reply to a Universal Identity Request (`F0 7E 7F 06 01 F7`); nothing documents one |
| Q4 | Whether the [MMT-8](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed)'s other commands match these; its published document describes only the dump |
