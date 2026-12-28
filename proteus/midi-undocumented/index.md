# E-mu Proteus: undocumented MIDI

## Summary

None confirmed. No firmware was read for this page. Two leads, both from others' work:

- E-mu's [SoundEngine MIDI specification](https://dosdays.co.uk/media/e-mu/Proteus%20technical.txt) documents a
  front-panel request (`17`), its reply (`18`) and a switch press (`19`) under the Proteus product ID. The
  [Orbit 9090](https://wiki.jamtronix.com/orbit-9090/midi-undocumented/index.md), a later member of the family, answers exactly those (code, in this
  repo). Whether the 1989–92 Proteus firmware has them is not known.
- The XR firmware talks to a serial device at `0xD00000` that no manual mentions (reported:
  [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md); MAME
  calls it a factory debug serial port, [emu68k.cpp](https://github.com/mamedev/mame/blob/master/src/mame/emusys/emu68k.cpp)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 18 04 dd 17 F7` | front panel request: the display text and LEDs come back as `18 …` | documented for the SoundEngine; on the Proteus not known |
| U2 | `F0 18 04 dd 19 0s F7` | switch press | documented for the SoundEngine; on the Proteus not known |
| U3 | `F0 18 04 dd 23 F7` | system reset to the power-on state | documented for the SoundEngine; on the Proteus not known |
| U4 | serial status and data at `0xD00001` / `0xD00003` | a debug UART on the XR's bus; bit 0 receive ready, bit 1 transmit ready | reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)) |

## How it was found

Others' disassembly of XR 2.00 and 2.30 ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md))
and E-mu's documents. Nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Proteus/1, /2 and /3 firmware accepts commands `17`, `19` and `23`, and what it does with an unknown command |
| Q2 | Whether a header for the debug serial port is on the board, and what the firmware sends or accepts on it |
| Q3 | Whether the version reply (`0B`) and configuration reply (`0D`) carry the same fields as on the SoundEngine |
