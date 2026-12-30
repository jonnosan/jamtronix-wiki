# Alesis MMT-8: undocumented MIDI

## Summary

None in the stock software. Our off-line read of 1.11 finds the receive parser's jump tables answering the documented
channel and system messages and one SysEx, the documented dump (`F0 00 00 0E 00`); any other SysEx, a Universal
Identity Request included, is skipped to its end (code; how it sorts each message is in
[midi-documented.md](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md#W4)). The 1.11 program has also been disassembled in full by
[audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), whose notes name the dump and no other SysEx message (reported). The stock
program has no dump request and no remote control: nothing in the parser presses a key or reads the display (code). The custom [SLOP-8](https://github.com/ewanuno/SLOP-8) program
adds a MIDI remote control and [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) adds its own dump; both are listed
below as what a modified unit answers, not as hidden stock behaviour.

## Messages

### Stock software

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | the parser's tables have no entry beyond the documented messages ([W4](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md#W4), [W5](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md#W5)) | code |

### Custom programs

| ID | Message | Function | Tag |
|---|---|---|---|
| X2 | SLOP-8: program change 0–99 on the control channel (16 by default) | selects that part; while playing, at the end of the current one | reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#remote-control-over-midi)) |
| X3 | SLOP-8: notes 36–43 | tracks 1–8 on or off | reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#remote-control-over-midi)) |
| X4 | SLOP-8: notes 44–51 | PLAY, STOP, RECORD, LOOP, ECHO, previous part, next part, continue | reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#remote-control-over-midi)) |
| X5 | SLOP-8: notes 52–59 | choose record track 1–8 | reported ([SLOP-8 manual](https://github.com/ewanuno/SLOP-8/blob/7b2d16f5cfdf81c4e2e2f4c073dfe0eaaf56643b/SLOP-8_2.09_manual.md#remote-control-over-midi)) |
| X6 | OpenMMT-8: `F0 7D 4F 4D 38 01` … | its own memory dump (non-commercial ID `7D`, then "OM8"); a received one is loaded and the program restarts | reported ([OpenMMT-8](https://github.com/uAdvanced/openmmt-8)) |

## How it was found

From Alesis's owner's and service manuals, the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp)
(which does not emulate MIDI in detail), the notes of [audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8)'s disassembly, three reviews (1987–1988), and the documents
of the three replacement programs; then our own read of the 1.11 image in Ghidra (8051), each MIDI claim checked against the
bytes: the serial interrupt, the parser from `0B26`, its tables at `0B47` and `0DBB`, the dump receiver at `0DE6` and
sender at `748B`, and a search for every place the program loads `F0` or `F7`.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the variables `FF0E` and `FF1A` that gate Start, Continue and Stop hold ([W7](https://wiki.jamtronix.com/mmt-8/midi-documented/index.md#W7)) |
| Q2 | Whether a unit confirms the code: no answer to a Universal Identity Request (`F0 7E 7F 06 01 F7`); nothing documents one |
| Q3 | Whether the earlier versions (1.02–1.10) answer the same messages; only 1.11 was read |
