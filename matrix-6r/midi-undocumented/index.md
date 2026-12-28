# Oberheim Matrix-6R: undocumented MIDI

Everything the firmware accepts or sends that Oberheim's documents leave out. No firmware was read here; nothing was
tried on a unit.

## Summary

Not yet studied. The one undocumented control path reported is not MIDI: the front-panel REMOTE connector, which the
stock program reads as extra panel switches ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm), reported; see
[boot-and-firmware.md](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#B1)). What others found about MIDI is how the program processes it.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | MIDI parameter changes with SysEx enable master set to 2 or 3 | Tauntek 2.14/2.15 only: modulation amounts taken as signed; 2 treats 64–127 as negative, 3 offsets so 0 is the most negative | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| U2 | MIDI parameter values out of range | ignored on 2.14/2.15, unchecked on Oberheim's builds | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |

## How it was found

| ID | Finding | Tag |
|---|---|---|
| H1 | The 6 and 6R program keeps a per-voice update stack of code pointers; a change that alters its length rebuilds all six, 60–90 ms, and the MIDI buffer is emptied before voices update again | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| H2 | Front-panel and REMOTE edits go through the same slow code as MIDI | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| H3 | [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) receives MIDI on the ACIA's FIRQ and boots 2.11 and 2.13; one of its keys is noted as unblocking the unit; the voice board and cassette are not emulated | reported |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the 6R answers opcodes the Matrix-1000 documents (0A–0E, the Identity Request) |
| Q2 | Whether opcode 04 has more types on the 6R than on the Matrix-1000 |
| Q3 | What the REMOTE connector's 32 bits are, key by key |
