# Fostex MR-8mkII / MR-8HD: undocumented MIDI

## Summary

The MR-8mkII/HD is a sync master, like the original MR-8, and shares that unit's MIDI code (the firmware is the
original MR-8's, ported to ARM — see [boot-and-firmware.md](https://wiki.jamtronix.com/mr-8mk2/boot-and-firmware/index.md#lineage)). After a Thumb-aware
re-analysis the whole MIDI OUT surface traced cleanly, and it is the **same set as the original MR-8**:

- **transport** (Start, Continue, Stop), **Song Position Pointer**, **MTC quarter-frame**, **24-PPQN MIDI clock**,
  and two **Universal Real-Time SysEx** messages — an **MTC Full Message** and a **MIDI Machine Control** builder.
- The `Midi Sync Out` setting (Off / On / MTC) picks the mode: **On** is a 24-PPQN MIDI-clock master (clock +
  transport + Song Position Pointer); **MTC** is an MTC master (quarter-frame + Full Message).
- **No MIDI receive path was found** — consistent with the original MR-8, which has no MIDI IN. (Not exhaustively
  confirmed for the MR-8HD's extra I/O.)

## Messages

All transmit. Five builders feed one send primitive, `FUN_6002c4e0(buf, len)`; the clock sender uses the same
output buffer directly.

| ID | Message | When / notes | Builder | Tag |
|---|---|---|---|---|
| U1 | Start `0xFA` / Continue `0xFB` / Stop `0xFC` | play from top → `FA`; play from a locate point → Song Position Pointer then `FB`; stop → `FC` | `FUN_6002c500` (single real-time byte) | code |
| U2 | Song Position Pointer `0xF2 lsb msb` | before a Continue, and on locate; 14-bit MIDI-beat from a bar/beat conversion | `FUN_6002c850` | code |
| U3 | MTC quarter-frame `0xF1` ×8 | running timecode while playing (MTC mode); frame-rate bits in the hours nibble | `FUN_6002c594` | code |
| U4 | MIDI Clock `0xF8` | 24 PPQN while playing, when `Midi Sync Out = On`; driven by the sync tick `FUN_6001af6c` (clock branch vs MTC branch) | `FUN_6002c7e4` | code |
| U5 | MTC Full Message `F0 7F 7F 01 01 <hr> <mn> <sc> <fr> F7` | on locate; Universal Real-Time, sub-ID `01 01` | `FUN_6002c8cc` | code |
| U6 | MIDI Machine Control `F0 7F 7F 06 <cmd> F7` | builder present and byte-identical to the original MR-8's, but **no live caller was found** (unlike U1–U5, which have direct callers), so on this build it is reached by a dispatch not seen statically or is unused shared code; the command value is not pinned | `FUN_6002c542` | code |

## How it was found

Read from the v1.05 image in Ghidra (ARM, base `0x60000000`). Because the application is largely Thumb, a first
ARM-mode pass left it undisassembled; a re-import with the Aggressive Instruction Finder and seeded Thumb entry
points disassembled it. The six message builders were then found as the callers of the send primitive (plus the
sync tick for the clock branch), and each was read directly. The messages are built in code — there is no SysEx
template in the image's data.

## Open questions

| ID | Question |
|---|---|
| Q1 | The MMC builder's command value(s), and how it is reached (it has no static caller — U6) |
| Q2 | Whether the MR-8HD receives any MIDI over its extra I/O (the original MR-8 does not) |
