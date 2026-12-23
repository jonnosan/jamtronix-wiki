# MOTU 828mk3: undocumented MIDI

## Summary

Nothing of our own. **No firmware has been read** and nothing was sent to a unit. The open questions below are
the targets: a test or service mode, any MIDI the unit answers itself, and remote control of the front panel.

## Messages

None found.

## How it was found

Not applicable. The FireWire control protocol (not MIDI) is described by the open-source drivers listed in
[sources.md](https://wiki.jamtronix.com/motu-828mk3/sources/index.md): register reads and writes for clock and optical modes, and a command-DSP message
stream for the mixer.

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the firmware answer any SysEx on MIDI IN (an identity request, a device inquiry)? |
| Q2 | Is there a test or service mode (power-on key combination, the board's USB header)? |
| Q3 | Can the front-panel display be read, or its keys pressed, over FireWire? |
