# Oberheim DPX-1: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** No program image was read and no unit tried, and no public source reports a message beyond the
documented set ([midi-documented.md](https://wiki.jamtronix.com/dpx-1/midi-documented/index.md)). Oberheim gives the unit no SysEx of its own, so the sample
dump standard is the only data path, and nothing presses a key or reads the display over MIDI.

## Messages

None found.

## How it was found

Not studied. Where to look first:

| ID | What | Why | Tag |
|---|---|---|---|
| L1 | the MIDI receive routine in the 2.2 EPROMs | the only firmware; a 68000 program, so its SysEx test is easy to find | inferred |
| L2 | whether a SysEx with Oberheim's ID (`10`) is parsed | Oberheim's other products of the time use SysEx; this one is documented without | inferred |
| L3 | how the HDX-20 and the CDS3 CD-ROM talk to it | the CD-ROM drive starts the load itself, as if dumping data; the link may be MIDI-like serial over the DB-9 | inferred |

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the unit answer any SysEx other than the sample dump standard? |
| Q2 | Does it send clock or anything else on MIDI OUT? |
| Q3 | What protocol does the CD-ROM interface use? |
