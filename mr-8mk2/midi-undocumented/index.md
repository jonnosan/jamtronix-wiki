# Fostex MR-8mkII / MR-8HD: undocumented MIDI

## Summary

The MR-8mkII/HD is a sync master, like the original MR-8, and shares that unit's MIDI code (the firmware is the
original MR-8's, ported to ARM — see [boot-and-firmware.md](boot-and-firmware.md#lineage)). This page records what
was confirmed on the ARM image and what is not yet traced.

What is **confirmed**:

- The **MIDI Machine Control (MMC) builder is byte-for-byte the same** as the original MR-8's. `FUN_6002c542(cmd)`
  writes `F0 7F 7F 06 <cmd> F7` into a buffer and sends six bytes, with the same enable → build → send → disable
  shape. The command byte is a parameter.

What is **not yet traced** (the app is largely Thumb, and the first disassembly was ARM-mode, so callers and the
rest of the MIDI code did not resolve — a Thumb-aware re-analysis is the next step):

- the MMC command values actually sent (on the original MR-8 these are STOP `01` and PLAY `02`, and the same is
  expected here);
- whether MTC quarter-frame, MTC Full, Song Position Pointer and transport bytes are emitted (expected, as on the
  original MR-8, which sends all of these and no MIDI clock);
- whether the MR-8HD, with its extra I/O, *receives* anything (the original MR-8 has no MIDI IN).

## Messages

| ID | Message | When / notes | Function | Tag |
|---|---|---|---|---|
| U1 | MIDI Machine Control `F0 7F 7F 06 <cmd> F7` | builder confirmed identical to the original MR-8's; the command byte is a parameter, values not yet traced (STOP/PLAY expected) | `FUN_6002c542` | code |

## How it was found

Read from the v1.05 image in Ghidra (ARM, base `0x60000000`) and by hand from the Thumb. A scan for clustered MIDI
status-byte immediates found the Universal-SysEx construction `F0 … 7F … F7` at the MMC builder; the surrounding
Thumb stores (`F0`, `7F`, `7F`, `06`, the command byte, `F7`, length 6) match the original MR-8's builder exactly.
No `F0 7F 7F` template exists in the image's data — the messages are built in code, as on the original MR-8.

## Open questions

| ID | Question |
|---|---|
| Q1 | A Thumb-aware re-analysis to resolve the MMC caller command values and the rest of the transmit set |
| Q2 | Whether the mkII/HD receives any MIDI (the original MR-8 does not) |
