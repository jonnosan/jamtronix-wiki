# Roland SH-101: undocumented MIDI

The SH-101 has no MIDI port, so nothing here is a MIDI message. This page holds what the program does at its other
inputs beyond Roland's documents.

## Summary

No MIDI. From the commented disassembly [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)
(reported): the program checks for its test mode by one exact button pattern at reset, and the GATE/TRIG switch also
sets the keyboard's note priority. MIDI exists only with a replacement CPU such as [Tubbutec's SH-1oh1](https://tubbutec.de/sh-1oh1/).

## Messages

None: no MIDI. Behaviour at the other inputs:

| ID | Input | What the program does | Tag |
|---|---|---|---|
| X1 | Buttons at reset | only LOAD and KEY TRANSPOSE together, and no other button, start the test mode ([K2](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md#K2)) | reported ([joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |
| X2 | GATE/TRIG switch | at LFO the keyboard plays the lowest held note; at GATE or GATE+TRIG the last one | reported ([joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |
| X3 | T1 (LFO or external clock) | a low-to-high edge makes a new random value and steps the arpeggiator or sequencer | documented (service notes); reported (the pin: [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |

## How it was found

Not by us: documents only. Rows X1 and X2 are the disassembly's comments, not checked on a unit or against the image.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any other button pattern at reset is tested by the program |
| Q2 | How a sequencer step is encoded in RAM (rests, ties) |
