# Roland SH-101: documented MIDI implementation

**None: the SH-101 has no MIDI.** It predates MIDI (1982). This file restates instead what Roland documents of its
outside connections: CV/GATE in and out, the external clock input and the hold pedal.

## Sources

The SH-101 owner's manual (connections, sequencer, arpeggio, specifications) and the SH-101 service notes of 1 Nov 1982
(the CPU program and the jack levels). Details in [sources.md](https://wiki.jamtronix.com/sh-101/sources/index.md). Facts are paraphrased, not quoted.

## Conventions

None: no MIDI, so no header bytes, IDs or checksums. The conventions of the analogue interface instead:

All rows: documented (owner's manual, specifications), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| C1 | Pitch CV | 1 V per octave on both CV jacks |
| C2 | CV OUT range | about 0.415 V to 5 V |
| C3 | CV IN range | 0 to 7 V |
| C4 | GATE OUT | 0 V off, 10 V on (into 100 kΩ) |
| C5 | GATE IN, EXT CLK IN | act at +2.5 V or more |
| C6 | Clock | one note (arpeggio or sequencer step) per pulse at EXT CLK IN |

## Messages

None: no MIDI. What takes their place:

All rows: documented (owner's manual), unless a row says otherwise.

| ID | Signal | What it does |
|---|---|---|
| M1 | CV OUT, GATE OUT | carry the keyboard, arpeggiator and sequencer, with the octave transpose and arpeggio applied |
| M2 | CV IN, GATE IN | play the voice from outside; a plug cuts the internal CV and gate. Key transpose, portamento and bender still act |
| M3 | EXT CLK IN | a plug cuts the internal clock: arpeggio and sequencer step on the outside pulses, and LFO/CLK RATE sets only the LFO |
| M4 | HOLD | a DP-2 pedal works as the HOLD button while it is pressed; pressed and released during sequencer play, it stops the sequence |

## Where the unit differs from the documents

No unit examined. The program's own view of these inputs, from [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)
(reported): the hold pedal is read on the 80C49's T0 input and the clock (LFO or EXT CLK) on T1.
