# Ensoniq SQ-R: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the SQ-R describes.

## Summary

Nothing beyond Ensoniq's documented SysEx was found in the 1.02 code. The receive path checks the documented header
byte by byte, takes only message types 0–5, and sets a receive buffer per type; the types and the virtual button press
are Ensoniq's ([N4](https://wiki.jamtronix.com/sq-r/midi-documented/index.md#N4), [T1](https://wiki.jamtronix.com/sq-r/midi-documented/index.md#T1)). What the code adds is where each check is and
how big each buffer is. Whether 1.02 answers a Universal Identity Request is unsettled ([Q3](#Q3)).

## Messages

Ensoniq's maker ID and the SQ family's header are documented ([N4](https://wiki.jamtronix.com/sq-r/midi-documented/index.md#N4)); no message outside them was
found.

## From the 1.02 code

| ID | What | Detail | Tag |
|---|---|---|---|
| C1 | SysEx header checks | the receive state machine `0xC10D4C`, `F0` case: maker `0F`, family `06`, a model byte below 2, device = the base channel (`0xFFFFDE06`), System Excl on (`0xFFFFDE0D`), not already in a message (`0xFFFFE6CB`) | code |
| C2 | Message type | `0xC12288` reads the type and drops anything above 5 (mask `0x3F`) | code |
| C3 | Receive buffers | type `02`: one 408-byte sound at `0xFFFFD37A` (`0xC0EA9C`); type `03`: 16,320 bytes at `0xFFFF938E` (`0xC0EAAE`); type `05`: the edit structure at `0xFFFFE078`; types `00` and `01`: a 20-byte buffer at `0xFFE419` | code |
| C4 | Data | nibble pairs read by `0xC12398`, each byte with a 100-tick timeout (`0xC123FA`), until `F7` | code |
| C5 | Channel B | two routines write channel B's transmit register `0x280017`: a 32-byte ring drained by the interrupt at `0xC1082C`, and the display writer `0xC1076A`. [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) puts the front panel on channel B; where MIDI Out is sent from is not traced | code; MIDI Out open ([Q4](#Q4)) |

## How it was found

The 1.02 image (two EPROMs interleaved, loaded at `0xC00000`) was read in Ghidra, starting from the MIDI receive state
machine, and the type handlers were checked in the raw code with a 68000 disassembler: the four short routines at
`0xC0EA66`–`0xC0EAAE` decompile as empty, but set the buffer start and end in A2 and A1. Ensoniq's specification is
known here through [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed), whose author also tried an SQ-R Plus.

## Open questions

| ID | Question |
|---|---|
| Q2 | Where 1.02 handles the virtual button press (type `00`, command `00`); [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) traces it in the SQ-R/32's 2.03 ([ensqsqed KEY-MAP.md](https://github.com/lentferj/ensqsqed/blob/main/docs/KEY-MAP.md)) |
| Q3 | Whether 1.02 answers a Universal Identity Request: the read finds a reply path (a reply of length `0x1A` sent through trap 13), but [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed) reports no answer from an SQ-R Plus on the bench |
| Q4 | Which DUART channel carries MIDI Out: the code receives MIDI on channel A, and the ring at `0xFFE352` drains to channel B, which [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp) gives to the front panel |
| Q5 | Why type `03` takes 16,320 bytes (40 sounds) in 1.02 when the specification's all-sounds dump is 80 sounds |
