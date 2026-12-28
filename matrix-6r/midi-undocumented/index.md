# Oberheim Matrix-6R: undocumented MIDI

Everything the firmware accepts or sends that Oberheim's documents leave out. The 6R's OS 2.13 was read
([sources.md](https://wiki.jamtronix.com/matrix-6r/sources/index.md#firmware-builds-read)); nothing was tried on a unit. How 2.13 handles the documented messages
is in [midi-documented.md](https://wiki.jamtronix.com/matrix-6r/midi-documented/index.md#where-the-unit-differs-from-the-documents).

## Summary

The 2.13 program has one SysEx path the published Matrix-6 specification leaves out, `F0 10 02 0D`, which carries the
Xpander and Matrix-12 family's product byte and steps the operating-mode state machine. Its opcode dispatch has a flaw: opcode 07
passes the range check but has no handler, so the program jumps into the middle of the voice-update routine. Tune Request runs a
full autotune, and the rear memory-protect switch guards patches and splits but not the master data, which sits in RAM0, the chip the switch never cuts. There is no remote
panel over MIDI: nothing returns the display and nothing presses a key. The one undocumented control path that can
press keys is not MIDI: the front-panel REMOTE connector, which the stock program reads as extra panel switches
([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm), reported; see [boot-and-firmware.md](https://wiki.jamtronix.com/matrix-6r/boot-and-firmware/index.md#B1)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | MIDI parameter changes with SysEx enable master set to 2 or 3 | Tauntek 2.14/2.15 only: modulation amounts taken as signed; 2 treats 64–127 as negative, 3 offsets so 0 is the most negative | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| U2 | MIDI parameter values out of range | ignored on 2.14/2.15, unchecked on Oberheim's builds | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| U3 | `F0 10 02 0D 01 F7`, `F0 10 02 0D 02 F7` | a second SysEx path with product byte 02 (the Xpander and Matrix-12 family's), taken when the receive-SysEx flag (0x348E) and a state flag (0x3A1E) allow it. Both values call the routine at 0xD417, 01 with A=0 and 02 with A=1, which steps the operating-mode state machine one way or the other; which modes that reaches on a unit is open | code |
| U4 | `F0 10 06 07 … F7` | **not a command; don't send.** The dispatch doubles the opcode and accepts results up to 0E, so 07 passes; but its slot in the jump table at 0xC7AE, the word at 0xC7BC, overlaps code and reads 0x8102, so the program jumps into the middle of the voice-update routine with the wrong register state. What happens then is undefined | code (bounds check, slot word, landing); inferred (effect) |
| U5 | `F0 10 06 00 … F7` | accepted and does nothing | code |
| U6 | `F6` (Tune Request) | runs a full autotune of the six CEM3396 voices, from the wire | code |
| U8 | `F0 10 06 03 …` | master data is written even with the memory-protect switch on; patches (01) and splits (02) are refused. This matches the hardware: master data lives at 0x347F in RAM0, which the switch never cuts | code |

## Remote panel

| ID | Prize | Result | Tag |
|---|---|---|---|
| P1 | Screen read | absent: the display is write-only and no message returns it. The mode and column LED latches at 0x1038 and 0x1039 are write-only (code); the main display is a 16-character VFD fed serially through the VIA, which the reset code sets up with PCR 0xA1, CB2 shifting out (reported, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp)); the routine that feeds the VFD was not traced | code; reported (VFD) |
| P2 | Key inject | absent over MIDI: no command writes a key code; opcode 06 passes two bytes to the current mode's input handler, which is mode control, not a panel | code |

## How it was found

| ID | Finding | Tag |
|---|---|---|
| H1 | The 6 and 6R program keeps a per-voice update stack of code pointers; a change that alters its length rebuilds all six, 60–90 ms, and the MIDI buffer is emptied before voices update again | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| H2 | Front-panel and REMOTE edits go through the same slow code as MIDI | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| H3 | [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/oberheim/matrix6.cpp) receives MIDI on the ACIA's FIRQ and boots 2.11 and 2.13; one of its keys is noted as unblocking the unit; the voice board and cassette are not emulated | reported |
| H4 | The 6R's 2.13 image was disassembled as 6809 code. The system-message table at 0xC740 sends F0 to the SysEx engine at 0xC786, which checks the 10 06 header and the SysEx flag, then dispatches through the table at 0xC7AE; the channel-message table is at 0xC568 | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the 6R answers the Universal Identity Request; opcodes above 07, the Matrix-1000's 0A–0E among them, are dropped (code) |
| Q2 | What `F0 10 02 0D 01` and `02` change on a unit |
| Q3 | What opcode 07 does on a unit: a crash, a reset or something else |
| Q4 | What the REMOTE connector's 32 bits are, key by key |
