# Oberheim Matrix-1000: undocumented MIDI

Everything the firmware accepts or sends that Oberheim's documents leave out. Oberheim's 1.11 was read off line
([sources.md](https://wiki.jamtronix.com/matrix-1000/sources/index.md#firmware-builds-read)); the rest is others' reading of the code or an emulator. Nothing was
tried on a unit.

## Summary

The 1.11 SysEx engine dispatches sixteen opcodes through a jump table. Four of them, among them the documented group
mode, are not acted on, only passed on to MIDI Out; three that the manual leaves out (08, 09, 0F) have handlers, whose purposes are inferred. Tune
Request is not handled, and no message reads the display or presses a key, so there is no remote panel. Others' work
covers how the program handles MIDI, why it is slow, and what the custom builds add: CC 94 unison detune (GliGli's
1.16, kept in Tauntek's 1.20) and display feedback of received values (1.20).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | CC 94, 0–127 | unison detune: 0 none, small values a slow drift; active in every keyboard mode. **GliGli 1.16 and Tauntek 1.20 only** | reported ([GliGli](https://gliglisynth.blogspot.com/2014/11/matrix-1000-rom-only-upgrade-v116.html), [Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| U2 | NRPN and SysEx parameter edits | on 1.20 the value received is shown on the LED display until the next normal update | reported ([Tauntek](http://www.tauntek.com/Matrix1000Firmware.htm)) |
| U3 | Polyphonic aftertouch (An) | not ignored: it feeds the pressure source, under a mode flag | reported ([ugufru, MIDI handling](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/midi-handling.md)) |
| U4 | Real-time bytes F8–FF | taken inline by the byte fetcher, never breaking a running-status message | reported ([ugufru, MIDI handling](https://github.com/ugufru/oberheim-matrix-1000/blob/main/docs/firmware/midi-handling.md)) |
| U5 | `F0 10 06 08 … F7` | enters an edit state (sets the edit flag at `0x752D`) | code; the purpose inferred |
| U6 | `F0 10 06 09 … F7` | leaves that edit state | code; the purpose inferred |
| U7 | `F0 10 06 0F … F7` | forces a change of operating mode | code; the purpose inferred |
| U8 | `F6` Tune Request | **not handled**: the parser has no case for it, so it does not start the auto-tune as on the [Matrix-6R](https://wiki.jamtronix.com/matrix-6r/index.md) | code |

### Opcode table

Frame `F0 10 06 op … F7`. In 1.11 the engine at `0xC87D` checks the two ID bytes, doubles the opcode, rejects anything
above 0F and jumps through the table at `0xC9E6` [code]. "Not acted on" means the routine at `0xC9C9`, which reads the rest of
the message and, when the thru flags at `0x74A5` and `0x752D` are set, sends each byte on to MIDI Out; otherwise it only
reads it.

| ID | Opcode | 1.11 handler | Documented as | Tag |
|---|---|---|---|---|
| X1 | 00, 02, 05, 07 | not acted on: passed on to MIDI Out, unchanged | 02 a Matrix-6 split; 07 group mode ([B6](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B6)); 00 and 05 not listed | code |
| X2 | 01 | `0xCA75` | single patch to the current bank ([B1](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B1)) | code |
| X3 | 03 | `0xCAEF` | global parameters ([B3](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B3)) | code |
| X4 | 04 | `0xCB43`, with its own table of five request types at `0xCB57` | request ([B4](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B4)) | code |
| X5 | 06 | `0xCEE6`, with parameter attributes at `0xDE13` | remote parameter edit ([B5](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B5)) | code |
| X6 | 08, 09 | `0xCD75`, `0xCDC6` | not listed ([U5](#U5), [U6](#U6)) | code |
| X7 | 0A | `0xCE03`: bank 0–9, patch base = bank × 100 | bank select ([B7](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B7)) | code |
| X8 | 0B | `0xCF21`: bus 0–9 written as source, signed amount, destination | one matrix bus ([B8](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B8)) | code |
| X9 | 0C | `0xCE8F` | Bank Lock off ([B9](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B9)) | code |
| X10 | 0D | `0xCA04`: 134 bytes into the edit buffer | patch to the edit buffer ([B10](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B10)) | code |
| X11 | 0E | `0xCA32`: three bytes | store the edit buffer ([B11](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B11)) | code |
| X12 | 0F | `0xBDCA` | not listed ([U7](#U7)) | code |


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
| H7 | The Identity Reply is built at `0xC8CE`–`0xC949`: after Oberheim's ID, family and member, the version is a space (`0x20`) and the three bytes at the start of the EPROM, `0x8000`–`0x8002`, so it follows the chip fitted | 1.11 | code |
| H8 | The universal bank select (`F0 7F …`, [B12](https://wiki.jamtronix.com/matrix-1000/midi-documented/index.md#B12)) has its own path at `0xC94F` | 1.11 | code |
| H9 | Our read: the 1.11 EPROM in Ghidra's 6809 at 8000, the SysEx engine followed from the header checks through the jump table to each handler, and every handler checked for a display read or key injection | 1.11 | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What exactly the undocumented opcodes 08, 09 and 0F do: their handlers were found, not traced ([U5](#U5)–[U7](#U7)) |
| Q2 | How the documented group mode was meant to work in 1.11: the code passes message 07 on unchanged and has no group-mode handler elsewhere ([X1](#X1)) |
| Q3 | Whether 1.20 adds SysEx of its own |
