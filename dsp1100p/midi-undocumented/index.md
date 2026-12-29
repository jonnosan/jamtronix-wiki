# Behringer Feedback Destroyer Pro DSP1100P: undocumented MIDI

## Summary

None found; no firmware was read and none is public. Because the MIDI menu is the [DSP1000P's](https://wiki.jamtronix.com/dsp1000p/index.md), the
DSP1000P's undocumented SysEx set is the first thing to try: `F0 00 20 32 dd mm cc F7` with `cc` = `40` identify,
`44` read the level meters, `45` read state flags, `4F` dump the whole unit ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md));
there the model byte `mm` is `07`. The DSP1100P's model byte is not known (inferred). A `4F` dump, if it answers, is
also a way to see the unit's memory without opening it.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 00 20 32` … | very probably the frame of the bulk dump, as on its relatives; the model byte and layout are not known | inferred |

## How it was found

By comparing the manual with the DSP1000P's, whose firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The model byte, and whether `40`, `44`, `45` and `4F` answer |
| Q2 | Whether the DSP1124P's dump loads into a DSP1100P, given the same controller table |
| Q3 | Whether a received dump is checked at all (the DSP1000P's is not) |
