# Behringer Modulizer Pro DSP1224P: undocumented MIDI

## Summary

**The DSP1000P's undocumented SysEx set**, read from the code, with the DSP1224P's own model byte `04`:
`F0 00 20 32 dd 04 cc … F7`, with `cc` = `40` identify, `44` read the output meters, `45` read the state flags,
`4F` dump the whole unit ([DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md), model `07`; [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md),
`10`). The low four bits of `dd` are the MIDI channel less one. Nothing reads the panel or presses a key, so there is
no remote panel. The send routine at `0x18CA` puts `00 20 32` after every `F0` itself. None of this was tried on a
unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 00 20 32 dd 04 40 F7` | identify: the reply ends `04 00 01 01` | code |
| X2 | `F0 00 20 32 dd 04 44 F7` | the output meters: the DSP's left and right meter values (coefficients `0xFB`, `0xFA`) | code |
| X3 | `F0 00 20 32 dd 04 45 F7` | the state flags | code |
| X4 | `F0 00 20 32 dd 04 4F F7` | request a whole-unit dump: the 1 KB EEPROM sent as 146 blocks, 7 bytes packed into 8, then ASCII `AllOK` and `F7` | code |
| X5 | the dump of X4, received | loaded back over every preset and setting, as on the DSP1000P | code; inferred (no check, by the DSP1000P) |
| X6 | CC 63 | the controller range check lets 63 through, one past CC 62, and the jump table then runs the Effect handler: a harmless off-by-one, not a feature | code |

## How it was found

By reading the image: the serial interrupt at `0x175F`, the SysEx dispatch at `0x1501`–`0x15D1` and the controller
dispatch at `0x13F8` ([Ghidra quick start](https://wiki.jamtronix.com/dsp1224p/boot-and-firmware/index.md#ghidra-quick-start)).

## Open questions

| ID | Question |
|---|---|
| Q1 | The identify reply's other bytes, and the state flags bit by bit, on a unit |
| Q2 | What the MODULIZER editor sends of this set |
