# Alesis MidiVerb 4: undocumented MIDI

## Summary

None found: no firmware was read. Alesis published the whole SysEx surface it intended; what it left out is the
meaning of the 16 parameters inside a program for each configuration, and what the status byte's protected bit does.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | parameters 1–16 of a program data block | their order and ranges per configuration; a third-party editor maps them ([ovelhaaa/midiverb4editor](https://github.com/ovelhaaa/midiverb4editor)) but the mapping was not checked here | reported |
| X2 | system status byte, bit 5 | marked not to be altered; its use not known | documented (the mark); function not known |
| X3 | opcodes `06`–`3F`, `45`–`7F` | not listed; whether any is handled not known | not known |
| X4 | the identity reply's family and member bytes | not given in Alesis's SysEx document | not known |

## How it was found

From Alesis's [SysEx format 1.03](https://www.alesis.com/rscdn/982/documents/m4syx103.doc) and
[reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf), and the source of
[ovelhaaa/midiverb4editor](https://github.com/ovelhaaa/midiverb4editor), a Web MIDI editor that uses the same header,
opcodes `02`, `03` and `04`, and the 5384-byte bank. No firmware was read and nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the firmware has a request or command beyond the six opcodes, such as a parameter edit or a memory read |
| Q2 | The identity reply's bytes, and which versions after 1.03 exist |
| Q3 | The program ROM's size and address range, and whether a test mode exists at power-on |
| Q4 | Whether the Lezlie, pitch and pan configurations take any modulator |
