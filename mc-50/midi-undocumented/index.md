# Roland MC-50 and MC-50mkII: undocumented MIDI

## Summary

None found. Roland documents no SysEx for the MC-50 itself, and the firmware bears that out: neither the MC-50 ROM
(version 0017) nor the mkII's (0060) holds a Roland (`F0 41`) or universal (`F0 7E`) SysEx header anywhere (code), so
no identity reply, dump or remote panel over MIDI is expected (inferred), and nothing found in the code reads the
display or presses keys from MIDI (code; the overlays not all read). No one is reported to have found a message it answers beyond its MIDI implementation. A disk-booted system program (see
[boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#B3)) can have a MIDI command set of its own: Roland's MRB-500 bulk librarian
is one, and is not studied here.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

From Roland's owner's manual and mkII addendum, the MC-50 and mkII service notes on ManualsLib
([MC-50](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html), [mkII](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html)), the
[MAME skeleton driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp), which runs nothing yet, and magazine reviews;
then the two ROM images read off line in Ghidra and by byte search ([boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#R1)).
Nothing was sent to a unit. Pitfall for anyone repeating the search: the floppy controller at I/O `C0` takes command
bytes (`D0`, `F8`, `A8`) that look like MIDI status bytes, so a hunt for MIDI by status-byte constants finds disk code.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Super-MRC answers any SysEx at all; the ROMs hold no SysEx header to send or match (code), so an Identity Request (`F0 7E 7F 06 01 F7`) should get no answer, not yet tried |
| Q2 | Whether the factory test program listens on MIDI IN for a loader; the traced start-up does not (code: it reads only the keys, then runs from ROM or a system disk) |
| Q3 | Whether the MIDI monitor (TRACK MONITOR + MIDI) shows messages the sequencer then ignores, which would map what the code parses |
