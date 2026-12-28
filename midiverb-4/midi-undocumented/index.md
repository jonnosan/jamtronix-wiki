# Alesis MidiVerb 4: undocumented MIDI

## Summary

From the 1.04 program ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)): Alesis published the whole SysEx surface the code handles. What the
documents leave out is small: the Identity Reply's bytes, the mode messages the receiver takes, the thru's clock filter,
and the meaning of the 16 parameters inside a program for each configuration. There is no firmware, memory,
screen or key message, so no remote panel and no MIDI update.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | parameters 1–16 of a program data block | their order and ranges per configuration; a third-party editor maps them ([ovelhaaa/midiverb4editor](https://github.com/ovelhaaa/midiverb4editor)) but the mapping was not checked here | reported |
| X2 | system status byte, bit 5 | marked not to be altered; its use not known | documented (the mark); function not known |
| X3 | opcodes `06`–`3F`, `45`–`7F` | no handler: the dispatch takes `00`–`05` through its jump table (`0xBA60`) and the requests through `0xBBB0`, and has no firmware-write, loader, memory, screen or key command; a bad frame shows the SysEx data error | code |
| X4 | Universal Identity Reply | `F0 7E <ch> 06 02 00 00 0E 00 00 11 00 01 00 04 00 F7` from 1.04 (`0xBAF8`): Alesis `00 00 0E`, member `0x0011`, software 1.04; the version bytes match the image | code |
| X5 | Mode messages `79`, `7C`, `7D` | taken by the receiver: reset all controllers, Omni off, Omni on | code |
| X6 | Modulation routing | how modulators X and Y (CC, aftertouch, pitch bend, note) reach each configuration's effect parameters: tables at `0xA8FA` and `0xA9FA` | code |
| X7 | MIDI Thru | the thru of Utility page 3 (documented) is done in software, with a choice of whether clock is passed on | code |

## How it was found

The 1.04 program EPROM image ([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)), disassembled and decompiled in Ghidra's built-in 8051 module
(the [Ghidra quick start](https://wiki.jamtronix.com/midiverb-4/boot-and-firmware/index.md#ghidra-quick-start)). The receiver `0xB5D0` drains the receive FIFO
(SRAM page `0x21`), filters by channel (Omni overrides), keeps running status in internal RAM `0x63`–`0x64`, and splits
voice messages by status; system messages and SysEx go to `0xB89D`. Alesis's
[SysEx format 1.03](https://www.alesis.com/rscdn/982/documents/m4syx103.doc) and
[reference manual](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf), and the source of
[ovelhaaa/midiverb4editor](https://github.com/ovelhaaa/midiverb4editor), a Web MIDI editor that uses the same header,
opcodes `02`, `03` and `04`, and the 5384-byte bank, were read beside it. Nothing was sent to a unit.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| P1 | No message reads the screen or presses a key: the LCD is written only by the display driver, the panel bits only by the port scanner. A script can select programs, modulate, send clock and read or write every stored record, but can't navigate | code |
| P2 | The Identity Request is the way to tell a unit's software version without the panel | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the 1.03 build's Identity Reply and dispatch look like, and which versions are in the field |
| Q2 | How the request handlers' payloads (`0xBC41` for `40`, `0xBCD8` for `42`) line up byte for byte with Alesis's system info and edit-buffer records |
| Q3 | Whether the Lezlie, pitch and pan configurations take any modulator |
