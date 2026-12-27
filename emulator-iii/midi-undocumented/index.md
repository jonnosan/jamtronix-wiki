# Emulator III: undocumented MIDI

## Summary

None found. No firmware was read, and no one else's report of an undocumented message was found. The most promising
lead is the EIIIX remote librarian: if it controls every function over MIDI, the EIIIX has a SysEx command set
wider than a preset editor's, but no description of it was found.

## Messages

None found.

| ID | Item | What is known | Tag |
|---|---|---|---|
| U1 | EIIIX remote librarian | a Mac program, sold with or after software 2.1, that controls all EIIIX functions over MIDI and can set up the SCSI chain | reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |
| U2 | Serial loop-back test | the hidden diagnostics test MIDI and RS-422 by loop-back ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#boot-sequence)); nothing about MIDI commands | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |

## How it was found

Desk research only.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SysEx the EIIIX librarian sends, and whether the EIII answers any of it |
| Q2 | Whether the EIII takes the MIDI Sample Dump Standard |
| Q3 | What MAME's debug-board serial port is for: a debugger on the factory board, or only a test fixture ([hardware.md](https://wiki.jamtronix.com/emulator-iii/hardware/index.md#chips)) |
