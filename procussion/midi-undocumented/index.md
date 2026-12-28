# E-mu Procussion: undocumented MIDI

## Summary

None confirmed; no firmware was read. The leads come from the Procussion's family. E-mu's
[SoundEngine MIDI specifications](https://web.archive.org/web/20260716223624/https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt),
for the SoundEngine Music Module (product byte `04`), give a front-panel request (`17`), its reply (`18`), a switch
press (`19`) and a system reset (`23`), and the
[Orbit 9090](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md), a later module of the line, answers them. The Procussion's manual
stops at `0D`. The analogy is loose: in the SoundEngine document `0A`–`0F` are version, configuration and
instrument-list requests and replies, while on the Procussion `0A`–`0D` are configuration and name-list requests and
replies, so the two command tables are not the same. If its firmware kept the same command table under product `06`, a script could press keys and read
the display.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 06 dd 17 F7` | front panel request, as on the SoundEngine; the display and LEDs would come back as `18 …` | inferred (by analogy); not known on this unit |
| U2 | `F0 18 06 dd 19 0s F7` | switch press, as on the SoundEngine | inferred; not known on this unit |
| U3 | `F0 18 06 dd 23 F7` | system reset to the power-on state, as on the SoundEngine | inferred; not known on this unit |

## How it was found

By comparing the Procussion's documented command set with the [Proteus](https://wiki.jamtronix.com/proteus/midi-undocumented/index.md) family's
documents. Nothing was sent to a unit and no image was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the 1.01 firmware accepts `17`, `19` or `23` under product `06`, and what it does with any command past `0D` |
| Q2 | Whether the XR machine's debug serial port (6850 at `0xD00001`, the address from [MAME](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)), which the Proteus/1 XR firmware polls ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)), is read by the Procussion's firmware, and whether the board has a header for it |
| Q3 | The master parameter numbers, which the manual lists but this page does not restate |
