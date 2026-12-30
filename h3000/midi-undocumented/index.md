# Eventide H3000 family: undocumented MIDI

Everything the firmware accepts or sends that no Eventide document read here describes. The SE 2.16 OS image was read
without placing its pages; nothing was tried on a unit.

## Summary

Eventide's three documented dump requests are not opaque codes. After the leader and the byte `7C`, each carries six
ASCII characters that read as a four-digit hex number and a two-digit checksum: `FE46` + `BC`, `FE42` + `C0` and
`FE44` + `BE`, where the three bytes of each add up to `0x200`, that is `00` in eight bits. The numbers fall in the
upper part of the 6809's address space, where the OS EPROM sits by the memory map of
[Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin). The simplest reading is that command `7C`
calls a routine at the address given, with a checksum, and that the documented dumps are three such calls into the
OS. If so, the same message with another address would run other code in the OS, which is a debugging surface and a
hazard at once. All of this is inferred from the published bytes; the code read so far (below) finds the SysEx test but
not the command handlers, which are reached through a RAM pointer, and nothing was tried. `0xFE42`–`0xFE46` is file
`0x7E42`–`0x7E46`, in the fixed half of the OS EPROM (code: the placement, [J3](https://wiki.jamtronix.com/h3000/boot-and-firmware/index.md#J3)), the place to look ([Q3](#Q3)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 1C 60 dd 00 7C a a a a c c`, the six as ASCII hex digits | call (or jump to) the 6809 address `aaaa`, with `cc` chosen so the address's two bytes and `cc` sum to `00` modulo 256; the documented requests use `FE46`, `FE42`, `FE44` | inferred (from the documented bytes); untried |
| U2 | program dump | its body depends on the algorithm; an owner's analysis drops the first 18 bytes and reads the rest as ASCII-coded hex | reported ([Eventide forum](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/)) |
| U3 | parameter NRPN numbers per algorithm | tabulated by owners in a spreadsheet and used by [saulclap/eventide-h3000-editor](https://github.com/saulclap/eventide-h3000-editor) (bank select by NRPN `2005`) | reported ([saulclap/eventide-h3000-editor](https://github.com/saulclap/eventide-h3000-editor)) |

That the dumps travel as ASCII hex is consistent with U1: the format carries every byte as two printable characters
(inferred).

## From the 2.16 code

All rows: code (SE 2.16 OS EPROM; run-time addresses, or file offsets where marked), unless a row says otherwise.

| ID | What | Detail |
|---|---|---|
| C1 | SysEx test | compares bytes with `F0` (`0x8634`), Eventide's `1C` (`0x865E`) and the H3000 model byte `60` (`0x8669`), the documented leader ([V2](https://wiki.jamtronix.com/h3000/midi-documented/index.md#V2)); `7F` (`0x8658`) leads to a universal-SysEx path (`0x871C`); each step puts the handler for the next byte in a RAM pointer at `0x608B`; further `F0` and `1C` compares at `0xCB56`, `0xF710` and `0xF7D8` |
| C2 | Header it sends | `F0 1C` at file `0x907D` (paged), the start of the documented leader `F0 1C 60 dd 00` |
| C3 | Dumps and bank select | screen text for sending presets, the current program and the map table, and for bank select by SysEx or by NRPN: the documented dumps (D2–D4) and bank select (P2); the command parser (`0x8672`) reads its data a byte at a time through `0xA761`, which sets RAM `0x600C` to `A0` around a call to `0xFAAB` (code; by the map `A0` is the NVRAM page, [A1](https://wiki.jamtronix.com/h3000/hardware/index.md#A1): inferred), and the command handlers are reached through the RAM pointer, so their command bytes can't be listed statically |
| C4 | Remote panel | no screen read or key press over MIDI found; the command handlers behind the RAM pointer are not read |

## How it was found

The checksum pattern was found in the bytes printed in Eventide's manual (Appendix E): `0xFE + 0x46 + 0xBC`,
`0xFE + 0x42 + 0xC0` and `0xFE + 0x44 + 0xBE` each make `0x200`. That `0xFE42`–`0xFE46` is OS EPROM is from the
6809 memory map in [Tranilaudio/H3500_plugin](https://github.com/Tranilaudio/H3500_plugin)'s board emulation
(`0x8400`–`0xFFFF`). The dump layout is from an owners' thread on the
[Eventide forum](https://www.eventideaudio.com/forums/topic/h3000-system-exclusive-format/).

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether code `7C` really jumps to any address, and what the 6809's registers hold when it does: a call to a routine that returns, or a jump |
| Q2 | Which other command bytes than `7C` the Eventide SysEx handler takes (a memory write or read would make a remote panel or a loader) |
| Q3 | What is at `0xFE42`, `0xFE44` and `0xFE46` in OS 2.16 and 2.17: a jump table that stays put across versions, or routines that move |
| Q4 | Whether a received dump can carry code, since it is written into NVRAM and the DSP program RAM is filled from the effect EPROMs |
