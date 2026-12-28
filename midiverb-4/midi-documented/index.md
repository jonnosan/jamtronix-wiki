# Alesis MidiVerb 4: documented MIDI implementation

What Alesis documents, restated in our own words, with what the 1.04 program's code shows of the same messages
([R1](https://wiki.jamtronix.com/midiverb-4/sources/index.md#R1)). Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Alesis, MidiVerb 4 reference manual (PDF of Jan 1997), chapter 6 and the chart ([alesis.com](https://www.alesis.com/rscdn/982/documents/midiverb_iv_refmanual.pdf)) | channel, program changes and the table, modulators, clock, SysEx from the panel |
| R2 | Alesis, MidiVerb 4 System Exclusive Format, software version 1.03, 17 March 1995 ([alesis.com](https://www.alesis.com/rscdn/982/documents/m4syx103.doc)) | every SysEx message |

Details in [sources.md](https://wiki.jamtronix.com/midiverb-4/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 00 00 0E 11 nn cc …data… F7`: Alesis's maker ID, model `11`, channel, opcode | documented (R2) |
| N2 | Channel byte | the unit's MIDI channel, 0–15; in omni (channel 00 on the panel) it accepts any and sends on channel 1 | documented (R2) |
| N3 | Requests | a request opcode is the dump opcode with bit 6 set (`40`–`44`); only the single-program request carries a byte, the user program 0–127 | documented (R2) |
| N4 | Packing | 8-bit values are sent as two bytes, high nibble first, each `0000dddd` | documented (R2) |
| N5 | Bank select | CC 0 value 0 then a program change picks the Preset bank; 1–127 the User bank | documented (R1) |

## Messages

### Channel and system messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Program change 0–127 | with PChg on: the same number in the current bank; with tbL: through the program change table to any of 256 programs; Off ignores them | R1 | documented |
| D2 | Pitch bend, channel aftertouch, note number, velocity, CC 0–119 | modulator X and modulator Y sources, each with an amount −99 to +99, set globally on Utility page 4 | R1 | documented |
| D3 | Clock | the BPM mono delay follows it when its tempo is set to external; it holds the last tempo when clock stops | R1 | documented |
| D4 | Thru | Utility page 3 turns the MIDI OUT/THRU jack into a thru | R1 | documented |
| D5 | Chart | channel 1–16, mode 3; note 0–127 recognised; program change 0–99 on the chart, 0–127 in the text; SysEx sent and received; clock transmitted and recognised; no song position, start or stop | R1 | documented |

### SysEx

| ID | Opcode (dump / request) | Function | Size | Source | Tag |
|---|---|---|---|---|---|
| A1 | `00` / `40` | system info: input and output volumes (stereo, channel 1, channel 2), modulator X and Y source and amplitude, footswitch mode, system status byte | 22 bytes | R2 | documented |
| A2 | `01` / `41` | program change table: 128 entries nibble-packed into 256 bytes; 0–127 preset programs, 128–255 user programs | 264 bytes | R2 | documented |
| A3 | `02` / `42` | edit buffer: one program data block | 50 bytes | R2 | documented |
| A4 | `03` / `43` | all user programs: 128 program data blocks | 5384 bytes | R2 | documented |
| A5 | `04` / `44 pp` | one user program: its number 0–127, then a program data block | 51 bytes | R2 | documented |
| A6 | `05` (no request) | store program: writes the edit buffer into user program pp | 9 bytes | R2 | documented |
| A7 | Universal Identity Request, channel `7F` | the unit replies with a Universal identity message carrying its own channel, software version and revision | — | R2 | documented |

Modulator sources in A1: 0 pitch bend, 1 aftertouch, 2 note number, 3 velocity, 4–123 controllers 0–119; amplitude in
offset binary, 0–98 for −99 to −1, 99 for zero, 100–198 for +1 to +99, nibble-packed. Footswitch modes: advance, bypass,
control. Status byte: bit 0 thru, 1 omni, 2 bypassed, 3 cascade, 4 comparing, 5 not to be altered, 6 edited (R2,
documented).

The panel's Send MIDI Sysex "All" sends four messages: system info, program table, edit buffer and all user programs
(R2, documented). A dump sent back is loaded at once; the display reports it receiving, or a SysEx data error (R1,
documented).

## Where the unit differs from the documents

Nothing was tried on a unit. The chart limits program change to 0–99 while the text uses 0–127 (documented, both).
The 1.04 code takes the documented messages as follows:

| ID | Message | In the code | Tag |
|---|---|---|---|
| E1 | Channel messages | the receiver `0xB5D0` drains the receive FIFO, filters by the unit's channel (Omni takes all) and keeps running status; program change goes through `0xB7A4`, note, controller, aftertouch and pitch bend feed the two modulators | code |
| E2 | Clock (D3) | timed against Timer 0 to give the BPM of the tempo-synced delays (system messages, `0xB89D`) | code |
| E3 | SysEx header (N1) | `F0 00 00 0E 11`, then the channel, checked against the unit's | code |
| E4 | Requests (N3) | through the dispatch `0xBBB0`, with handlers `0xBC41` (`40`), `0xBCAB` (`41`) and `0xBCD8` (`42`); `0xBBB0` also takes the single-program request `44`. The `41` handler sends the 128 bytes at SRAM `0x2300`–`0x237F` nibble-split, the program change table of A2 | code |
| E5 | Dumps and store (`00`–`05`) | through the jump table at `0xBA60` | code |
| E6 | Identity Request (A7) | answered by `0xBAF8`; the reply's bytes are in [X4](https://wiki.jamtronix.com/midiverb-4/midi-undocumented/index.md#X4) | code |
| E7 | Errors | a frame the dispatch can't take shows the SysEx data error, as R1 says | code |
