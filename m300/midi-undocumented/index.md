# Lexicon 300 (M300): undocumented MIDI

## Summary

The receiver takes Lexicon's own `F0 06` SysEx and also the universal `F0 7E` (non-real-time) and `F0 7F` (real-time)
messages, which the owner's manual's chart does not list; everything else is dropped (code). `F0 7F` most likely
carries MIDI time code, since the unit reads time code (inferred). Nothing found presses keys or reads the display.
The bytes of each Lexicon command after the header were not traced this pass; they are in Lexicon's "Model 300 MIDI
Implementation Details", not read (a copy is listed at
[ManualMachine](https://manualmachine.com/lexicon/m300/6489905-user-manual), which refused automated reads).

## Messages

| ID | Message | What it does | Tag |
|---|---|---|---|
| U1 | `F0 7E …` | accepted by the manufacturer dispatch as universal non-real-time; which sub-IDs it acts on is not traced | code |
| U2 | `F0 7F …` | accepted as universal real-time; very probably MIDI time code | code; inferred (the use) |

## How it was found

From the 3.00 image: the receiver at `0x170BE` (system bytes through a jump table), the end-of-SysEx check at
`0x1720A` and the manufacturer dispatch at `0x1780C`. See the
[Ghidra quick start](https://wiki.jamtronix.com/m300/boot-and-firmware/index.md#ghidra-quick-start).

## Open questions

| ID | Question |
|---|---|
| Q1 | The bytes after `F0 06`: the product byte and the parameter, dump and request layouts |
| Q2 | Whether any SysEx presses keys or reads the display, as on the [PCM 80](https://wiki.jamtronix.com/pcm80/midi-undocumented/index.md); none was found, but the command handler was not traced |
| Q3 | Whether a dump can be requested over MIDI, or only sent from the panel |
| Q4 | What the COMM port carries on the 300L, and whether the 300's reserved port answers; the `DEBUG>` monitor may use it |
