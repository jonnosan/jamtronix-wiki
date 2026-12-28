# Roland TR-626 and TR-505: undocumented MIDI

## Summary

None found. Neither program has been dumped or read: both live inside the CPU (one-time PROM or mask ROM), and no
one is reported to have read them out. Everything Roland documents is in [midi-documented.md](https://wiki.jamtronix.com/tr-626/midi-documented/index.md).
The layout of the TR-626's bulk data between addresses `00 20` and `2D 10` is not published, and no one is reported
to have decoded it.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | TR-626 data set, `F0 41 0n 1D 12 aa bb … ss F7` | the addresses and checksum are documented; which byte holds which pattern step, track bar, level or pitch is not | documented (the frame); layout not found |
| U2 | TR-626 request (RQ1, `11`) | not in the TR-626's implementation, though Roland's generic pages in its manual describe it; whether the unit answers one is untried | documented (absence); behaviour unknown |
| U3 | TR-505 SysEx | none documented; whether the unit ignores SysEx cleanly is not stated | documented (absence) |

## How it was found

From Roland's service notes and owner's manuals, and the reports of
[HKA Design](https://hkadesign.org.uk/tr626expansion.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_tr505.cpp)
and [ostrich-7765](https://github.com/Helge666/ostrich-not-emu/tree/main/instruments/ostrich-7765). No firmware was read
and nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The byte layout of the TR-626 bulk data; a dump recorded from a unit's MIDI Out would show it |
| Q2 | Whether a TR-626 stores a data set that arrives outside the `Esc r` page, and whether it answers RQ1 |
| Q3 | Whether the TR-626 has a test mode like the TR-505's (its service notes don't give one) |
| Q4 | Whether units with the first TR-626 CPU (part 15179270) ignore SysEx or fail on it |
