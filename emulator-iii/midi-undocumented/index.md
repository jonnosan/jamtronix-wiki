# Emulator III: undocumented MIDI

## Summary

None found. No one else's report of an undocumented message was found. E-mu's 1988 chart promised EIII SysEx for
October 1988 and its 1992 EIIIX chart still says none, yet a 1994 review ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) has the EIIIX librarian controlling every
function over MIDI: that command set, if it exists, is undocumented and undescribed.

## Messages

None found.

| ID | Item | What is known | Tag |
|---|---|---|---|
| U1 | EIIIX remote librarian | a Mac program, sold with or after software 2.1, that controls all EIIIX functions over MIDI and can set up the SCSI chain | reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) |
| U2 | Serial loop-back test | the hidden diagnostics test MIDI and RS-422 by loop-back ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#boot-sequence)); nothing about MIDI commands | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| U3 | Boot-ROM monitor | E-mu's Debug/Extender board gives dbmon on a terminal (memory, registers, tests) after an NMI; a service tool inside the card cage, not a MIDI channel ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iii/boot-and-firmware/index.md#a-monitor-in-the-boot-rom)) | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |

## How it was found

Desk research only: E-mu's EIII technical manual and EIIIX reference manual, reviews.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SysEx the EIIIX librarian sends, and whether the EIII answers any of it |
| Q2 | Whether the EIII takes the MIDI Sample Dump Standard (the EIIIX does, by its manual) |
