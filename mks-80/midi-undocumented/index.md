# Roland MKS-80: undocumented MIDI

Everything the firmware accepts or sends that Roland's documents leave out.

## Summary

Not studied. No firmware was read, Roland's MIDI booklet was not found, and no one is reported to have read the
MKS-80's program. The SysEx surface others use is listed in [midi-documented.md](https://wiki.jamtronix.com/mks-80/midi-documented/index.md#sysex), from
[MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | MPG-80 data at the programmer connector | the programmer sends its edits as SysEx over a 6-pin DIN cable that also powers it (about 8 V); with the Input Selector on the programmer, MIDI IN is not used | documented (owner's manual); what the messages are not stated |

## How it was found

From the owner's manual and the service notes only.

## Open questions

| ID | Question |
|---|---|
| Q1 | Roland's MIDI booklet for the MKS-80: the IPR parameter numbers and whether a bulk dump without handshake exists |
| Q2 | The messages the MPG-80 sends, and whether they differ from IPR |
| Q3 | Whether the master CPU accepts anything in test mode over MIDI |
