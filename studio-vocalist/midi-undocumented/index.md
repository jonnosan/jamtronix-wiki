# DigiTech Studio Vocalist: undocumented MIDI

## Summary

The SysEx set is in the code but in no document found: DigiTech's maker ID `00 00 10`, a device number, model `24`,
and six command letters. Program dumps go out and bulk dumps come in. There is no command that presses a key or reads
the screen, so no remote panel.

## Messages

| ID | Message | What it does | Tag |
|---|---|---|---|
| U1 | Frame | `F0 00 00 10 dd mm cc ... F7`: `dd` the device number (`10` = any, `11` = off, else must match the unit's), `mm` the model, `cc` the command. The receiver checks the three ID bytes against the unit's own header and drops the message on a mismatch | code |
| U2 | Model `24` | the Studio Vocalist: commands `A` to `F` are handled | code |
| U3 | Models `20`, `21` | the VHM5 and Vocalist II (which is which not settled): recognised, then refused with "dumps not supported" on the screen | code |
| U4 | Other model or command | "Invalid Sysex Header" on the screen; the message is dropped | code |
| U5 | `41` (`A`) | a parameter or edit-buffer operation, chosen by the byte after it | code |
| U6 | `42` (`B`) | program or data dump; the unit sends it from the dump menu (program, song, utility, all programs, all songs) | code |
| U7 | `43` (`C`) | handled; what it does not decoded | code |
| U8 | `44` (`D`), `45` (`E`) | sub-commands chosen by an ASCII byte after them; not decoded | code |
| U9 | `46` (`F`) | bulk dump in: records of `[type] [length] [data]`, the data packed 8 bits into 7 | code |
| U10 | Channel messages | out: the panel's moves as program change, note on and off, control change, song select and start on the set channel ([M2](https://wiki.jamtronix.com/studio-vocalist/midi-documented/index.md#M2)); in: notes, controllers, program change and song select drive parameters | code; documented (the sending) |

## How it was found

A read of the v1.02 image ([B1](https://wiki.jamtronix.com/studio-vocalist/sources/index.md#B1)) in Ghidra: the serial interrupt, the receive ring, the SysEx state
machine and the header template, each checked against the image's bytes. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q3 | The byte layout of each program-dump record, and what commands `A`, `C`, `D` and `E` do |
| Q5 | Which of models `20` and `21` is the VHM5 and which the Vocalist II |
