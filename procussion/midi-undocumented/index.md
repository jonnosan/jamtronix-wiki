# E-mu Procussion: undocumented MIDI

## Summary

None. The 1.01 code was read: its SysEx receiver bounds the command byte below `0E` and has handlers only for
the documented requests and data, so the Proteus family's front-panel and reset messages are not received. Nothing was
sent to a unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 06 dd 17 F7` | the SoundEngine's front panel request: not received (the command bound is `0E`) | code |
| U2 | `F0 18 06 dd 19 0s F7` | the SoundEngine's switch press: not received | code |
| U3 | `F0 18 06 dd 23 F7` | the SoundEngine's system reset: not received | code |

## How it was found

From the 1.01 SysEx receiver: a 14-entry command table behind a bound of `0E`, two of whose entries (`0B`, `0D`) lead to
the reject path; compared with the [Proteus](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md) family's documents. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the 1.01 firmware accepts `17`, `19` or `23` under product `06`, and what it does with any command past `0D` |
| Q2 | Whether the XR machine's debug serial port (6850 at `0xD00001`, the address from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)), which the Proteus/1 XR firmware polls ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)), is read by the Procussion's firmware, and whether the board has a header for it |
| Q3 | The master parameter numbers, which the manual lists but this page does not restate |
