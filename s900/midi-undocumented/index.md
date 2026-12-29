# Akai S900: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. Read off line from the ROM
1.2a image; nothing was tried on a unit.

## Summary

The OS runs a table-driven SysEx state machine. A receive interrupt fills an input ring, a consumer drains it, and
an opcode table of fourteen entries dispatches each frame. Eleven opcodes (`00`–`0a`) are a librarian — dump and
load blocks, program common data, keygroups, the directory and sample headers — and match Akai's documented
functions. Three more, carrying no documented name, are an **arbitrary memory interface**: write memory (poke),
jump to an address (execute) and read memory (peek). They are gated by the SysEx device match alone, with no mode
or service lock, so a computer can read and write the running sampler's memory and run code in it over MIDI. That
is the whole basis of a screen read or remote control; the firmware has no first-class screen-read or key-press
command. The same three service messages are independently documented by
[SuperOS303](https://superos303.com/doc/s900), who keep them unchanged in their replacement OS.

## Messages

The frames the OS accepts and sends, read from the ROM 1.2a image.

### The SysEx state machine

The receive interrupt stores each incoming byte in an input ring; a consumer (`0x1c2f`) drains the ring and feeds
a table-driven state machine whose opcode table (`0x1279`, fourteen entries: opcodes `00`–`0a`, `0c`, `0d`, `0e`)
dispatches each frame. Opcode `0b` has no table entry and does nothing.

Frame: `F0 47 dev op 40 sel 00 <payload> xor F7`, where `dev` is the device/channel match byte and `sel` selects a
block or program where the opcode needs one. Each payload byte travels as two seven-bit halves (low seven bits,
then the top bit; the same encoding as Akai's documented messages, [V4](https://wiki.jamtronix.com/s900/midi-documented/index.md#conventions)), both
directions, under a running exclusive-OR checksum.

| ID | op | Role | Tag |
|---|---|---|---|
| M1 | `00`/`01`/`02`/`03`/`04` | dump request — block, program common, program + keygroups, directory, sample header (replies `07`/`08`/`09`/`0b`/`0a`) | code |
| M2 | `05` / `06` | disable / enable Universal Sample Dump reception (see the gate below) | code |
| M3 | `07`/`08`/`09`/`0a` | write — block, program common, sample data, sample header | code |
| M4 | `0c` | **POKE — arbitrary memory write** | code |
| M5 | `0d` | **CALL — arbitrary execute (jump)** | code |
| M6 | `0e` | **PEEK — arbitrary memory read** | code |

M1 and M3 are the read and write sides of the documented librarian ([midi-documented.md](https://wiki.jamtronix.com/s900/midi-documented/index.md#messages)),
confirmed in the code.

### Arbitrary memory access

Three opcodes carry no documented name and read, write or run anything in memory. Each handler was disassembled in
the ROM 1.2a image; the addresses reach one 64 KB segment (segment 0) of the V30's space.

| ID | op | Name | Payload | Reply | Tag |
|---|---|---|---|---|---|
| U1 | `0e` | PEEK (read) | address, then a count | op `0c`: the address and count, then that many bytes | code (handler `0x27f4`) |
| U2 | `0c` | POKE (write) | a 4-byte address, then a stream of up to `0xffff` data bytes | none | code (handler `0x26e8`) |
| U3 | `0d` | CALL (execute) | a 2-byte address | none; the OS jumps there in segment 0 | code (handler `0x26f8`) |

These three are **ungated**: the only test before a frame reaches its handler is the SysEx device match, and that
match is fixed (below), so poke, execute and peek answer at power-on with no mode set, no service state and no key
held. It is a developers' debug surface left in the shipping OS, in no published Akai chart.
[SuperOS303](https://superos303.com/doc/s900) independently document the same peek, poke and call messages in the
stock OS and remove them in their replacement; our rows are read from the image.

With peek and poke a computer can follow what the unit shows and push panel actions into it: the screen-text buffer
can be read at around `0x7b62`, and a key code can be written to the variable at `0x9194`. That is the basis of a
remote panel, but only through this generic memory interface — the firmware has no dedicated screen-read or
key-inject command (inferred).

### The sample-dump gate and the device match

| ID | Item | Value | Tag |
|---|---|---|---|
| G1 | `F0 7E` sample-dump reception gate (the pre-standard Prophet dump) | a flag at `0x12e6` holds `0xff` at power-on, so the `F0 7E` sample-dump path (parser `0x2108`) is **on**; opcode `06` writes `0xff` to enable it, `05` writes `0` to disable it | code |
| G2 | SysEx device match | the device-match byte at `0x7b8b` holds `0x80` (omni) and no instruction in the image ever writes it, so the match is fixed omni — every unit on the line answers whatever the frame's `dev` byte is | code |
| G3 | Transmit port | the "control by MIDI / RS-232" setting (`0x7b8d`) chooses where replies go; inbound parsing does not read it | code |

On the S900 these messages come in over MIDI. Its RS-232 port is a separate 8251 used only by the boot loader
([boot-and-firmware.md](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#reset-a-serial-program-loader)); at runtime the firmware services the
MIDI receive, so whether RS-232 *input* reaches the parser on a real unit is unconfirmed (output over RS-232 is in
the documented settings). The [S950](https://wiki.jamtronix.com/s950/midi-undocumented/index.md) differs: it shares one serial controller between
MIDI and RS-232, so there the whole set is reachable over either.

## How it was found

The opcode table and each handler were read in a headless disassembler run over the ROM 1.2a image. The frame
format and the two-halves payload encoding match Akai's documented messages, so the librarian opcodes
(`00`–`0a`) line up with the public SysEx chart; the three memory opcodes (`0c`, `0d`, `0e`) are the ones with no
documented name. [SuperOS303](https://superos303.com/doc/s900), who wrote a replacement OS for the unit,
independently describe the same three service messages and the service monitor a fault drops into, which
corroborates the memory interface. Nothing here was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Which other ROM and disk OS versions carry the three memory opcodes (1.2a is read; 1.2c and the disk systems are not) |
| Q2 | Whether RS-232 input reaches the parser on a real S900 at runtime, and whether a remote panel built on peek/poke works in practice |
| Q3 | Whether the [S950](https://wiki.jamtronix.com/s950/midi-undocumented/index.md) answers the identical opcode set (its own folder has the read) |
| Q4 | What the service memory monitor (reached on a CPU fault, [boot-and-firmware.md](https://wiki.jamtronix.com/s900/boot-and-firmware/index.md#debug-monitor-on-cpu-traps)) accepts from the keypad |
