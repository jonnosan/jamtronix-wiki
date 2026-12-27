# Roland S-550 and S-330: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** No program image was read and no unit tried. The documented SysEx already reaches the whole memory,
wave data included ([midi-documented.md](https://wiki.jamtronix.com/s-550/midi-documented/index.md)), so most of what a remote tool would want is in
Roland's own map. No public source reports a message beyond it, and no remote-panel (key press or screen read)
message is known [reported: none found in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s50.cpp),
[llamamusic.com](https://llamamusic.com/s50s550/sinfo.html) or the tools in [sources.md](https://wiki.jamtronix.com/s-550/sources/index.md)].

## Messages

None found.

## How it was found

Not studied. Where to look first:

| ID | What | Why | Tag |
|---|---|---|---|
| L1 | the MIDI receive routine in the system program on the disk | the OS is loaded from disk, so the MIDI handler is in the `.out` image, not the boot ROM | inferred |
| L2 | addresses outside the documented blocks | the map leaves gaps between blocks and ends at `7F 7F 7F 7F`; the units ignore an unknown address by the documents, but whether the program checks every range is not known | inferred |
| L3 | [moebiusrising/s550sysexdump](https://github.com/moebiusrising/s550sysexdump) | a dump tool for these units: its requests show which blocks work in practice | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does a DT1 to the wave-bank addresses write sample data while the unit plays, and how fast? |
| Q2 | Is there any message that presses a key, moves the mouse or reads the screen? |
| Q3 | Do the S-550's CD-5 and HD5-IF systems add SysEx the 1.x documents do not show? |
