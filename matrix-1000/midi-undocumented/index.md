# Oberheim Matrix-1000: undocumented MIDI

Everything the firmware accepts or sends that Oberheim's documents leave out. No firmware was read here: every row is
someone else's reading of the code or an emulator, and nothing was tried on a unit.

## Summary

Nothing undocumented that changes memory or presses keys is reported. What others found is how the program handles
MIDI, why it is slow, and what the custom builds add: CC 94 unison detune (GliGli's 1.16, kept in Tauntek's 1.20) and
display feedback of received values (1.20).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | CC 94, 0–127 | unison detune: 0 none, small values a slow drift; active in every keyboard mode. **GliGli 1.16 and Tauntek 1.20 only** | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| U2 | NRPN and SysEx parameter edits | on 1.20 the value received is shown on the LED display until the next normal update | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| U3 | Polyphonic aftertouch (An) | not ignored: it feeds the pressure source, under a mode flag | reported ([ugufru, MIDI handling](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/midi-handling.md)) |
| U4 | Real-time bytes F8–FF | taken inline by the byte fetcher, never breaking a running-status message | reported ([ugufru, MIDI handling](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/midi-handling.md)) |

## How it was found

Others' work, summarised:

| ID | Finding | Where | Tag |
|---|---|---|---|
| H1 | Two layers: the ACIA's FIRQ at 84B4 only moves bytes between a receive ring at 7593–7792 and a send ring at 7793–7992; the parser at C42B runs from the tick and suspends mid-message when the ring is empty (it keeps its own stack) | 1.11 | reported ([ugufru, MIDI handling](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/midi-handling.md)) |
| H2 | Status bytes are dispatched by type through a table at C4AC | 1.11 | reported ([ugufru, MIDI handling](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/midi-handling.md)) |
| H3 | Each voice runs a precomputed list of code pointers (the update stack), refreshed about 50–80 times a second; a parameter that can add or remove modulation code makes the program rebuild all six lists, 10–15 ms each, and the parser drains the whole ring before voices update again | Oberheim builds | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| H4 | 1.16 applies only the last of a burst of such changes, after the burst; 1.20 rebuilds a list from the changed section on, so a sweep is followed | 1.16, 1.20 | reported ([Tauntek](http://www.tauntek.com/Matrix6Firmware.htm)) |
| H5 | 1.20 was made by disassembling with DASMx, fixing tables until Hermann Seib's 6809 assembler rebuilt the EPROM byte for byte, then adding each change under conditional assembly; Tauntek keeps the source private | 1.20 | reported ([Tauntek code notes](http://www.tauntek.com/codeinfo.txt)) |
| H6 | The reassign-rob bug is the byte pattern `81 02 22 02` at 5003 (1.03), 536B (1.11, 1.13, 1.16) and 5369 (1.20), offsets in the EPROM; the second byte should be 03 | listed builds | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the stock program answers any SysEx opcode beyond those documented (05, 08, 09 are not listed for the Matrix-1000) |
| Q2 | Whether opcode 02 (a Matrix-6 split) is parsed or ignored on receipt |
| Q3 | Whether 1.20 adds SysEx of its own |
