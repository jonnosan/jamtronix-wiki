# Roland MC-50 and MC-50mkII: undocumented MIDI

## Summary

None found. Roland documents no SysEx for the MC-50 itself, no firmware was read, and no one is reported to have
found a message it answers beyond its MIDI implementation. A disk-booted system program (see
[boot-and-firmware.md](https://wiki.jamtronix.com/mc-50/boot-and-firmware/index.md#B3)) can have a MIDI command set of its own: Roland's MRB-500 bulk librarian
is one, and is not studied here.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

## How it was found

From Roland's owner's manual and mkII addendum, the MC-50 and mkII service notes on ManualsLib
([MC-50](https://www.manualslib.com/manual/3491626/Roland-Mc-50.html), [mkII](https://www.manualslib.com/manual/4047596/Roland-Mc-50-Mk-Ii.html)), the
[MAME skeleton driver](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_mc50.cpp), which runs nothing yet, and magazine reviews.
No firmware was read and nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Super-MRC answers any SysEx at all, for example a Universal Identity Request (`F0 7E 7F 06 01 F7`) or a Roland RQ1 with some model ID |
| Q2 | Whether the factory test program, or the ROM's boot code, listens on MIDI IN for a loader, as some samplers of the time do |
| Q3 | Whether the MIDI monitor (TRACK MONITOR + MIDI) shows messages the sequencer then ignores, which would map what the code parses |
