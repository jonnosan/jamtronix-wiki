# Akai S950: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. All three ROMs (1.0a, 1.2a,
1.2b) were read off line and the SysEx parser disassembled from the image; no unit was tried. The same port also
carries a program loader at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#reset-a-program-loader-on-the-midi-port)).

## Summary

Under Akai's own header the OS runs a table-driven SysEx handler with fourteen opcodes (`00`–`0a`, `0c`, `0d`,
`0e`). Eleven (`00`–`0a`) are a librarian with a reception gate — request and send memory blocks, program data, the
directory and sample headers, and switch sample-dump reception on or off — and match the published S900 data
format ([midi-documented.md](https://wiki.jamtronix.com/s950/midi-documented/index.md#sysex)). The other three are an **arbitrary memory interface**:
write (poke), execute (call) and read (peek) any location in the first 64 KB segment. They carry no mode, edit-lock
or password gate; only the header's device/channel field is matched, and that field (below) matches any device.

The three memory opcodes are the same three — peek, poke and call — that
[SuperOS303](https://superos303.com/doc/s900) report in the S900's stock OS; our read finds them in the S950 ROM as
well. Because the S950's single 6850 ACIA is shared between the MIDI port and the RS-232 port (no separate i8251;
reported [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp)), the whole surface — the memory
interface included — is reachable over **RS-232 as well as MIDI**. That is, in principle, enough for a complete
remote panel: peek the screen-text buffer (around `0x7b62`) to read the display, poke the key-code variable
(`0x9194`) to inject a key. Untried on a unit.

## Frame

`F0 47 dev op 40 sel 00 <payload> <xor> F7`: `dev` is the device/channel field (see the device-match note),
`op` the opcode, `sel` the block, program or sample selector. Each payload byte travels as two 7-bit halves (the
low seven bits, then the top bit) with a running exclusive-OR checksum, in both directions — the S900 data format's
convention ([midi-documented.md](https://wiki.jamtronix.com/s950/midi-documented/index.md#sysex)).

## Messages

### Librarian: requests and their replies

| ID | op | Request | Reply op | Tag |
|---|---|---|---|---|
| U1 | `00` | a memory block | `07` + the block | code |
| U2 | `01` | program common data | `08` | code |
| U3 | `02` | a program and its keygroups | `09` | code |
| U4 | `03` | the directory | `0b` | code |
| U5 | `04` | a sample header | `0a` | code |

### Librarian: writes

| ID | op | Writes | Reply | Tag |
|---|---|---|---|---|
| U6 | `07` | a memory block | none | code |
| U7 | `08` | program common data | none | code |
| U8 | `09` | sample data | none | code |
| U9 | `0a` | a sample header | none | code |

### Arbitrary memory interface (undocumented)

| ID | op | Name | Payload | Reply | Tag |
|---|---|---|---|---|---|
| U10 | `0c` | POKE | a 4-byte address, then a stream of up to `0xffff` data bytes written to segment-0 `[address]` | none | code (handler at `0x9306` in the 1.0a image) |
| U11 | `0d` | CALL | a 2-byte address | none: it jumps to the address in segment 0 | code (`0x930c`) |
| U12 | `0e` | PEEK | an address and a byte count | the bytes, returned as a reply with op `0c` | code |

### Sample Dump Standard and its reception gate

| ID | op / header | Name | Effect | Tag |
|---|---|---|---|---|
| U13 | `06` / `05` | enable / disable sample-dump reception | sets the reception flag: `06` to `0xFF` (on), `05` to `0` (off) | code |
| U14 | `F0 7E` | MIDI Sample Dump Standard | accepted only while the reception flag is set; replies ACK / NAK / CANCEL | code |

## Device match and the reception gate

| ID | Fact | Tag |
|---|---|---|
| U15 | The sample-dump reception flag (U13/U14) holds `0xFF` — reception **enabled** — from power-on; reset copies the ROM verbatim into RAM and the init clear starts above the flag, so it keeps its ROM value. `05` clears it, `06` sets it again | code |
| U16 | The SysEx device/channel field is matched against a byte that holds `0x80` (omni) and that no instruction anywhere writes, so the device match is fixed omni: the handler answers on any device number | code |

## How it was found

The three ROM images were disassembled off line with a headless disassembler run (x86 real mode). The receive path
was followed from the NMI handler that fills the input ring (`0x0F61` in 1.0a,
[boot-and-firmware.md](https://wiki.jamtronix.com/s950/boot-and-firmware/index.md#debug-monitor-on-cpu-traps)) through the opcode table to each handler,
and the memory opcodes read byte for byte. They are the peek, poke and call that
[SuperOS303](https://superos303.com/doc/s900) describe for the S900's stock OS. Cross-checked across all three S950
builds; nothing was sent to a unit. See also the [S900 page](https://wiki.jamtronix.com/s900/midi-undocumented/index.md), whose parser is the
same design.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether RS-232 *input* reaches the runtime parser on real hardware, and over which port the memory interface is most practical — a hardware probe |
| Q2 | The segment the 2- and 4-byte addresses resolve against (the first 64 KB is assumed) |
| Q3 | The `sel` and header-byte ranges each librarian opcode accepts, and how the S950 numbers samples above 31 |
| Q4 | How the pre-standard, double-speed sample dump is negotiated, and at what rate the port runs then |
