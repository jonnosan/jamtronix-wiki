# TC-Helicon VoicePrism Plus: undocumented MIDI

## Summary

From the three firmware images ([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)–[R4](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R4)). The solid finds are inside the unit: the
VoiceCraft card's **whole command protocol on its HDI08 host port** (parameter write and read, status, and commands
that patch, read and run the card's program memory), and the voice engine's mailbox. Neither is reached over MIDI. The
host OS, where the MIDI and SysEx handling lives, runs on a Philips XA that Ghidra can't disassemble, so it was read at
the level of its strings only: they show a packed dump format, the OS upgrade's code entry and a VoiceCraft upgrade over
SysEx, but no byte values. The upload files' layout and the reserved parameter groups stay unknown.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | the internal `Upload` SysEx file | opens the upload screen on every unit that receives it, without the panel code; for technicians only | documented (TC's upgrade guide); bytes not published |
| X2 | the `ClearFlash` SysEx file | erases the host program flash, with every preset and setting; takes several seconds | documented; bytes not published |
| X3 | the `VPxxx` SysEx file | the host program, sent after the erase; the unit restarts when it ends | documented; bytes not published |
| X5 | Groups 10 and 12–19, and group 7 parameter 0, of the parameter-edit message | marked reserved, not to be used | documented (as reserved); what they do not known |
| X6 | the `02 00 01 05 01 01` and `01 00 00` around the group, voice and parameter bytes | fixed bytes whose meaning TC does not give; very probably a command, a device or address prefix and a value-size field | inferred |
| X7 | Universal Identity Request | not in the chart; whether the unit answers not known | not known |
| X8 | MIDI DUMP payload | the preset and song dumps are grouped and packed (the strings name group sizes and old and new group sizes); songs are held internally in the shape of a standard MIDI file (MThd, MTrk) | code (strings); inferred (the packing) |
| X9 | VoiceCraft upgrade over SysEx | the host takes a card image over SysEx, checks it (VALID VOICECRAFT SOFTWARE) before writing the card, and reports a failure | code (strings) |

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

## How it was found

The VoiceCraft card's image was read in Ghidra's `DSP56300:LE:24:default` module, the voice engine's in the [Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare)
`ADSP218x:BE:16:default` module ([the Ghidra quick start](https://wiki.jamtronix.com/voiceprism-plus/boot-and-firmware/index.md#ghidra-quick-start)). The host OS was
identified as Philips XA code by decoding its most common instructions with
[MAME's XA disassembler](https://github.com/mamedev/mame/tree/master/src/devices/cpu/xa), and read for its strings; its
code is not yet disassembled. The upload files come from TC's
[VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf)
and the reserved groups from the [VP+ SysEx document](https://web.archive.org/web/20101231170845/http://www.tc-helicon.com/download/manuals/voiceprismplus/Voice_Prism_Plus_Sysex_Manual.pdf).
Nothing was sent to a unit.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| P1 | No screen read or key press was found in the host's strings; whether one exists needs the panel scan and the SysEx code disassembled | code (strings); not known (the code) |
| P2 | The host's strings place a `test2` marker at `0x4F5AF`, just after the upgrade code-entry strings, which may be an unlock or test path; its entry was not looked for. The TESTING text at `0x6DDD0` belongs to the credits screen, not a test mode | code (strings) |

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of the upload files: header, block size, checksum, where each block is written |
| Q2 | Where the loader that survives a flash erase lives (the host processor's own ROM, a protected flash block, or elsewhere) |
| Q3 | What the reserved parameter groups do, and whether a parameter request exists |
| Q4 | The dump and group-edit message layouts |
| Q5 | Whether the panel can be read or pressed over MIDI ([P1](#P1)) |
| Q6 | The VoiceCraft upgrade's SysEx layout, and the host's check on it |
| Q7 | The host's SysEx dispatch and byte values: they need the XA code disassembled |
| Q8 | The host's side of the voice engine's mailbox: its command words |
