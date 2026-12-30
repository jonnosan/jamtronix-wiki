# Roland MKS-80: undocumented MIDI

Everything the firmware accepts or sends that Roland's documents leave out.

## Summary

Nothing beyond the reported SysEx set was found in PROM A 5. Its receive code checks the header and the operation
codes byte by byte, and they are exactly the set [MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)
uses ([midi-documented.md](https://wiki.jamtronix.com/mks-80/midi-documented/index.md#sysex)); Roland's MIDI booklet is still not found, so that set stays
reported. A host can set any parameter (APR, IPR) and read the whole memory back by the handshake dump, but nothing
reads the display or presses a key over MIDI (code). The three CPUs talk to each other over a 31.25 kbaud serial line
that is not MIDI (R5).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | MPG-80 data at the programmer connector | the programmer sends its edits as SysEx over a 6-pin DIN cable that also powers it (about 8 V); with the Input Selector on the programmer, MIDI IN is not used | documented (owner's manual); what the messages are not stated |

### From the PROM A 5 code

| ID | What | Detail | Tag |
|---|---|---|---|
| R1 | SysEx header | `F0 41 op ch 20 …`: Roland ID 41 (`0x0F0B`), the unit's channel from the MIDI CH switch setting held in RAM `0x59` (`0x0F2E`), model byte 20 (`0x0F34`) | code |
| R2 | Operation codes | the validator at `0x0F11` subtracts 34 and range-checks, so PGR 34, APR 35 and IPR 36 are accepted; the handshake loop at `0x1962` checks EOF 45 (`0x198E`), ERR 4E (`0x1987`) and RJC 4F (`0x1980`); nothing outside 34–4F | code; the names reported |
| R3 | Handshake body | the text "MKS-80" stands in ROM as the handshake message body (`0x1A60`), as MidiKraft sends it | code |
| R4 | Remote panel | none found: no message reads the display or feeds the panel keys; writes to memory obey the Protect switch ("MEMORY PROTECTED" message) | code |
| R5 | Inter-CPU line | master and slaves set the UART to 31.25 kbaud (timer 1 reload FF at 12 MHz, mode 1); each slave's serial interrupt parses a byte position against about 0x5C and jumps through tables at `0x03BD`/`0x03CF`; it carries voice parameters, by inference | code; the frame layout inferred |

## How it was found

From the owner's manual and the service notes, then a reading of PROM A 5 and PROM B 3 in Ghidra (8051), comparing every SysEx check against the compare instructions in the listing rather than the decompiler's constants ([J6](https://wiki.jamtronix.com/mks-80/boot-and-firmware/index.md#J6)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Roland's MIDI booklet for the MKS-80: the IPR parameter numbers and whether a bulk dump without handshake exists |
| Q2 | The messages the MPG-80 sends, and whether they differ from IPR |
| Q3 | Whether the master CPU accepts anything in test mode over MIDI (no SysEx path into test mode was found in the code) |
| Q4 | The field layout of the inter-CPU frames (R5) |
