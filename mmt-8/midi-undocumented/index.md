# Alesis MMT-8: undocumented MIDI

## Summary

None found on the stock software. No firmware was read here. The 1.11 program has been disassembled in full by
[audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8), whose notes name the dump and no other SysEx message (reported). The stock
program has no dump request and no remote control. The custom [SLOP-8](https://github.com/ewanuno/SLOP-8) program
adds a MIDI remote control and [OpenMMT-8](https://github.com/uAdvanced/openmmt-8) adds its own dump; both are listed
below as what a modified unit answers, not as hidden stock behaviour.

## Messages

### Stock software

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none found | | |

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
of the three replacement programs. No firmware was read here.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether 1.11 answers any SysEx besides `F0 00 00 0E 00` (the HR-16's program, with shared code, has eleven [commands](https://wiki.jamtronix.com/hr-16/midi-documented/index.md#conventions)) |
| Q2 | What the MMT-8 sends to a Universal Identity Request (`F0 7E 7F 06 01 F7`); nothing documents one |
| Q3 | Whether song position pointer is sent as well as received ([audiodestrukt/mmt8](https://github.com/audiodestrukt/mmt8) labels a routine for sending it) |
