# ESI: undocumented MIDI

## Summary

None found. E-mu's chart says SysEx is implemented, but no ESI SysEx document was found, nor any third-party
description of its messages. The one report is a limit: zones can't be programmed by SysEx from a computer editor
(reported: [Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)).

## Messages

None decoded.

| ID | Item | What is known | Tag |
|---|---|---|---|
| X1 | Editor SysEx | zone parameters can't be set by it; that other parameters can is our reading of the remark | reported ([Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)); inferred |
| X2 | Product byte | not found. The ESI derives from the Emulator IIIX; E-mu's ID is `18` on all its products (inferred) | inferred |

## How it was found

From E-mu's manual, reviews and a 2001 tips article. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SysEx header and command set, and whether it is the Emulator IIIX's |
| Q2 | Whether any message presses keys or reads the display, as EOS's remote front panel does on the [E6400](https://wiki.jamtronix.com/e6400/index.md) |
| Q3 | What the diagnostics module holds besides test tones |
