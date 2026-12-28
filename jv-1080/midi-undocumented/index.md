# Roland JV-880 and JV-1080: undocumented MIDI

Everything the firmware accepts or sends that no Roland document read here describes. No image was read for this
folder and nothing was tried on a unit.

## Summary

None found or reported. Roland's address map already reaches every parameter and memory, and neither unit has a
documented or reported message that presses a key, reads the screen or touches memory outside the map. Two emulators
that run the original programs make this the easiest place to look next:
[Nuked-SC55](https://github.com/nukeykt/Nuked-SC55) for the JV-880 and
[88emuPlayer](https://github.com/dsp56300/gearmulator/blob/main/doc/readme/88emuPlayer.md) for the JV-1080, both open
source, where a SysEx handler can be traced instruction by instruction.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | | — |

## How it was found

Not searched in code. Roland's manuals, the service notes and the emulators' documentation were read; none names a
message beyond the address map.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the DT1 handler does with addresses outside the published map: ignored, or written through to RAM |
| Q2 | Whether the JV-880's test mode (EDIT + COMPARE) or the JV-1080's answers anything over MIDI in its MIDI test |
| Q3 | Whether either sends an identity reply to the universal inquiry (`F0 7E 7F 06 01 F7`); the documents list none |
| Q4 | Whether the JV-1080's GM mode accepts the GS reset or other GS messages beyond scale tune |
