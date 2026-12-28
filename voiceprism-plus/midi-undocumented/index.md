# TC-Helicon VoicePrism Plus: undocumented MIDI

## Summary

From the three firmware images ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)–[R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4)). The solid finds are inside the unit: the
VoiceCraft card's **whole command protocol on its HDI08 host port** (parameter write and read, status, and commands
that patch, read and run the card's program memory), and the voice engine's mailbox. Neither is reached over MIDI. The
host OS, where the MIDI and SysEx handling lives, runs on a Philips XA and was disassembled with
[MAME's XA disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/xa/xadasm.cpp): its SysEx receiver
is a table-driven state machine whose handlers only set parameters and flags and never build a reply; the one SysEx it
sends is the panel-started dump, with the header `F0 00 00 0B 7C 20 10` under IVL Technologies' maker ID `00 00 0B`.
There is no remote panel: no screen read and no key press over MIDI. Its strings add a packed dump format, the OS
upgrade's code entry and a VoiceCraft upgrade over SysEx. The upload files' layout and the reserved parameter groups
stay unknown.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | the internal `Upload` SysEx file | opens the upload screen on every unit that receives it, without the panel code; for technicians only | documented (TC's upgrade guide); bytes not published |
| X2 | the `ClearFlash` SysEx file | erases the host program flash, with every preset and setting; takes several seconds | documented; bytes not published |
| X3 | the `VPxxx` SysEx file | the host program, sent after the erase; the unit restarts when it ends | documented; bytes not published |
| X5 | Groups 10 and 12–19, and group 7 parameter 0, of the parameter-edit message | marked reserved, not to be used | documented (as reserved); what they do not known |
| X6 | the `02 00 01 05 01 01` and `01 00 00` around the group, voice and parameter bytes | fixed bytes whose meaning TC does not give; very probably a command, a device or address prefix and a value-size field | inferred |
| X7 | Universal Identity Request | not in the chart; the SysEx receiver builds no reply of any kind ([H6](#H6)), so very probably not answered | code (no reply); inferred (not answered); untried |
| X8 | MIDI DUMP payload | the preset and song dumps are grouped and packed (the strings name group sizes and old and new group sizes); songs are held internally in the shape of a standard MIDI file (MThd, MTrk) | code (strings); inferred (the packing) |
| X9 | VoiceCraft upgrade over SysEx | the host takes a card image over SysEx, checks it (VALID VOICECRAFT SOFTWARE) before writing the card, and reports a failure | code (strings) |
| X10 | Dump header `F0 00 00 0B 7C 20 10` | the host's only SysEx transmit template, at `0x3E556`, writes these seven bytes and returns a length of 7: maker ID `00 00 0B` (IVL Technologies'), then `7C`, then `20 10`; what `7C` and `20 10` stand for is not read. The documented parameter edit uses TC-Helicon's `00 01 38` ([N2](https://wiki.jamtronix.com/voiceprism-plus/midi-documented/index.md#N2)) | code (the header); reported (whose ID: [Wireshark's MIDI maker-ID table](https://github.com/wireshark/wireshark/blob/master/epan/dissectors/data-midi-sysex-id.h)) |
| X11 | Dump request | none: the dump is started from the Utility MIDI DUMP page only; the SysEx receiver has no path from a received message to a dump or a reply | code |

## Inside the unit: the VoiceCraft card's host protocol

The card's DSP56362 takes commands from the host CPU over its HDI08 host port: an interrupt at P:`0x20024` fills a
receive ring, and the dispatch at P:`0x2006C` reads each word as a command in the low byte and a 16-bit argument above it,
replying through the transmit register (X:`0xFFFFC7`). TC-Helicon documents none of it. A reset-mode input (Y:`0xFFFFA1`,
bit 3) picks the normal start or an alternate one.

| ID | Command | Action | Tag |
|---|---|---|---|
| V1 | `0x00`–`0x03` | write a parameter (tables in Y memory) | code |
| V2 | `0x04` | read a parameter (through a pointer table) | code |
| V3 | `0x05`, `0x06` | status; a status flag | code |
| V4 | `0x0B` | reply, and **patch program memory** | code |
| V5 | `0x0C` | send register r4 to the host | code |
| V6 | `0x0D`, `0x0E` | reply, and **redirect execution or switch the DSP's context** (through the system stack) | code |
| V7 | `0x0F` | **read a program-memory word** back to the host | code |

V4, V6 and V7 are a debug surface (read, patch, run), reachable from the host CPU only, not directly over MIDI.

## Inside the host: the MIDI and SysEx receivers

Addresses are the XA's, which equal offsets in the host image ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)); `code:` marks a table read from
code space.

| ID | Part | Where and how | Tag |
|---|---|---|---|
| H1 | MIDI receive state machine | at `0x14C88`: bytes from `F8` up go to the real-time routine; a status byte from `80` to `EF` is decoded by its high nibble through a type table at code:`0xFFD6`; `F0` to `F7` index a table at code:`0xFFDD`; `F7` completes a SysEx frame. Its SysEx state is in RAM at `0x125A`, `0x125C` and `0x125E` (status, byte count, buffer) | code |
| H2 | Channel-message dispatch | at `0x14E2C`: the status compared with `80`, `90`, `A0`, `B0`, `C0`, `D0` and `E0` in turn, each to its own handler | code |
| H3 | SysEx byte classifier | at `0x203D0`: switches on the parser state (RAM `0x167`, states 0 to 5), recognises `F0` and `F7`, and puts every other byte in one of six classes by its range (RAM `0x46C`). It is called once for each byte by the SysEx receive routine at `0x2003C` and `0x20116`, which [H1](#H1) feeds: frame first, then this parser. No fixed header is matched: no maker-ID or model check was found, only byte ranges | code |
| H4 | Transition and handler tables | at `0x204B6` the class plus six times the state indexes a six-by-six table of next states at code:`0x4EB14`, and the dispatch goes through a table of seven four-byte pointers at code:`0x4EB38`, little-endian, indexed by the next state: entry 0, for the idle state, is null, and entries 1 to 6 are the six handlers of [H5](#H5) | code |
| H5 | Handlers | `0x2014C`, `0x20154`, `0x201B6`, `0x201E0`, `0x20294`, `0x20384`: they store into parser RAM (`0x15C`, `0x15D`, `0x15E`, `0x160`, `0x164`–`0x166`, the byte accumulators `0x41D`–`0x41F`); for example `0x20154` matches an accumulated sequence and sets flags, `0x201E0` limits a value to `0x5E` or below. The compares with `1F` and `20` inside them are a parameter range test, not a maker-ID check | code |
| H6 | No reply | no `F0` … `F7` message is built anywhere in the receive region (`0x20000`–`0x29000`): the receiver answers nothing, dumps nothing | code |

## How it was found

The VoiceCraft card's image was read in Ghidra's `DSP56300:LE:24:default` module, the voice engine's in the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare)
`ADSP218x:BE:16:default` module ([the Ghidra quick start](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#ghidra-quick-start)). The host OS was
identified as Philips XA code by decoding its most common instructions with
[MAME's XA disassembler](https://github.com/mamedev/mame/blob/master/src/devices/cpu/xa/xadasm.cpp), then disassembled
with it: its far calls carry absolute 20-bit targets that land on routine starts at the same file offsets, so the call
graph can be followed from the MIDI receiver to the SysEx tables and handlers. The dump header was found by looking for
`F0` … `F7` construction outside the receiver. The upload files come from TC's
[VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf)
and the reserved groups from the [VP+ SysEx document](https://web.archive.org/web/20101231170845/http://www.tc-helicon.com/download/manuals/voiceprismplus/Voice_Prism_Plus_Sysex_Manual.pdf).
Nothing was sent to a unit.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| P1 | **No remote panel**: no screen or display read over SysEx (the only SysEx sent is the fixed dump, [X10](#X10)), and no key press (the SysEx handlers write parameter RAM, never the panel scan, [H5](#H5)) | code |
| P2 | The host's strings place a `test2` marker at `0x4F5AF`, just after the upgrade code-entry strings, which may be an unlock or test path; its entry was not looked for. The TESTING text at `0x6DDD0` belongs to the credits screen, not a test mode | code (strings) |
| P3 | To get a dump, start it on the unit's MIDI DUMP page and record MIDI OUT; no message asks for one ([X11](#X11)) | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of the upload files: header, block size, checksum, where each block is written |
| Q2 | Where the loader that survives a flash erase lives (the host processor's own ROM, a protected flash block, or elsewhere) |
| Q3 | What the reserved parameter groups do |
| Q4 | The dump and group-edit message layouts |
| Q6 | The VoiceCraft upgrade's SysEx layout, and the host's check on it |
| Q7 | Which handler sets which documented parameter (traced for three of the six), and what `7C 20 10` in the dump header stand for |
| Q8 | The host's side of the voice engine's mailbox: its command words |
