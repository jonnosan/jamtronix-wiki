# Yamaha TX81Z: undocumented MIDI

Everything the firmware accepts or sends that no Yamaha document read here describes. The 1.6 image was read for this
folder; nothing was tried on a unit. U1 to U5 are other people's readings of the 1.6 ROM.

## Summary

Nothing beyond Yamaha's documented set was found in the 1.6 code: its SysEx dispatcher (`0xCB3F`–`0xD18B`) checks
manufacturer `43`, then bulk dumps in formats `03` (VCED), `04` (VMEM) and `7E` (the `LM  8976` formats: ACED, PCED,
PMEM and the micro-tuning and system sets), parameter changes in groups `10`, `12` and `13`, and dump requests
(code). Those three groups are the documented ones (system, effect and PCED in `10`, VCED in `12`, ACED and the
remote switch in `13`; [P1](https://wiki.jamtronix.com/tx81z/midi-documented/index.md#P1)), which agrees with U1 and U4 (inferred). The unit has an LCD and a
scanned key matrix, and the documented remote switch presses the keys, but no message in the code reads the screen
back (code).

Yamaha documents almost everything, the remote panel included. What others report beyond the documents is small and
mostly corrective: which group byte the 1.6 code takes for each parameter family, and in what order it numbers the
operators. A firmware writer gets more from the documented remote switch than from anything hidden: with it a script
can step through every page, though it can't see where it is.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 43 1n 10 pp dd F7`, `pp` 0–109 | 1.6 takes performance (PCED) parameter changes in group byte `10`, beside system (`7B`) and effect (`7C`) changes; Yamaha's table prints `13`. Group `11` is ignored | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md), from the 1.6 code) |
| U2 | VCED and ACED parameter numbers | the code numbers the operators in the order OP4, OP2, OP3, OP1 (13 and 5 parameters each), where the printed table runs OP4, OP3, OP2, OP1 | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md)) |
| U3 | VCED parameter 93 | operator on/off: bit 3 OP1, bit 2 OP2, bit 1 OP3, bit 0 OP4 | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md)); the parameter documented |
| U4 | group `13` | in 1.6 this group carries ACED (0–22) and the remote switch (`40`–`4B`, 64–75) only, not PCED | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md)) |
| U5 | VMEM size bytes | `20 00` (4,096 in two 7-bit bytes) | reported ([OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z/blob/main/docs/SYSEX.md)); inferred from the documented size |

No peek, poke, test or debug message is reported, and none is in the 1.6 dispatcher (code).

## How it was found

The summary is from a reading of the 1.6 image in Ghidra, starting from the serial interrupt and the dispatcher's test
for manufacturer `43`, checked against [raybellis/TX81Z](https://github.com/raybellis/TX81Z)'s disassembly, which
reassembles to the same image. U1 to U5 are not ours: [OpenAM-TX81Z](https://github.com/alanmarcero/OpenAM-TX81Z), an emulator that runs the 1.6 ROM, documents
these from its author's reading of the 1.6 handlers, and [raybellis/TX81Z](https://github.com/raybellis/TX81Z)'s
disassembly is the place to check them. The documents were compared with those readings for this page.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether U1 holds for 1.0 to 1.5, and whether a PCED change sent with `13`, as printed, does anything |
| Q2 | What each handler does with parameter numbers no table lists, inside the three groups |
| Q3 | Whether the remote switch reset (switch 64) runs the full power-on path, power-on keys included |
| Q4 | What the cassette interface's code accepts, and whether a long cassette load can bring in code |
