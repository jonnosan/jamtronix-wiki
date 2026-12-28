# Alesis HR-16 and HR-16B: undocumented MIDI

## Summary

None found. The SysEx remote control (select, record, step edit, voice change, erase) is not in the owner's manual, but
Alesis documents all eleven commands in the service manual, so they are listed in [midi-documented.md](https://wiki.jamtronix.com/hr-16/midi-documented/index.md).
No firmware was read, and no other messages are reported.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

From Alesis's owner's and service manuals, the MAME driver ([alesis.cpp](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)),
which runs the program but does not emulate MIDI in detail, and magazine reviews. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which version added commands `01`–`0A` and SYSEX ENABLE; whether 1.0x units answer them |
| Q2 | Whether the program accepts command bytes above `0A`; the service manual calls `00`–`0A` all the possible commands |
| Q3 | What an HR-16 sends in reply to a Universal Identity Request (`F0 7E 7F 06 01 F7`); nothing documents one |
| Q4 | Whether the [MMT-8](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed)'s other commands match these; its published document describes only the dump |
