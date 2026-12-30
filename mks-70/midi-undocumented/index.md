# Roland MKS-70: undocumented MIDI

Everything the firmware accepts or sends that Roland's documents leave out. Roland's ROM A 1.08 was read for this folder;
nothing was tried on a unit.

## Summary

Roland's 1.08 checks the documented SysEx header and takes the documented operation codes `34`–`37`, and also a second
class, `4n`, that the MKS-70 manual doesn't list ([R3](#R3)); it can also hand the machine to a signed cartridge, at reset
or from the MIDI interrupt ([R4](#R4)). No screen read or key press over MIDI was found in it. The larger new MIDI surface
belongs to Vecoven's firmware, documented by Vecoven rather than Roland, and to an experimental patch of it.

### From the 1.08 code

All rows: code (our reading of ROM A 1.08), unless a row says otherwise.

| ID | Item | What the code does |
|---|---|---|
| R1 | SysEx header | the parser at `0xAE00` (receive state 7) checks each byte against a counter: `41`, then saves the operation code, then compares the control channel stored at `0x7F2D`, then `24`; any mismatch resets it. This is the documented header ([N2](https://wiki.jamtronix.com/mks-70/midi-documented/index.md#N2)) |
| R2 | Operation codes `3n` | `34`–`37` accepted (the documented PGR, APR, IPR and BLD, [X1](https://wiki.jamtronix.com/mks-70/midi-documented/index.md#X1)–[X7](https://wiki.jamtronix.com/mks-70/midi-documented/index.md#X7)), with the level byte checked |
| R3 | Operation codes `4n` | a second class, dispatched through a table at `0xB06B` and setting request flags at `0xA3`; the MKS-70 manual doesn't list it. Its values match Roland's handshake codes as later Roland units document them (`40` WSF, `41` RQF, `42` DAT, `43` ACK, `45` EOF, `4E` ERR, `4F` RJC; see the [D-110](https://wiki.jamtronix.com/d-110/midi-documented/index.md)) (inferred). Which values the table takes is not pinned ([Q3](#Q3)) |
| R4 | Cartridge hook | at reset (`0xC000`) and in the serial interrupt (`0xACB1`) the code reads cartridge byte `0x3FFF`; if it is `A5` it jumps into the cartridge, to `0x2000` from reset or `0x2018` from the interrupt. The bytes at reset are `B6 3F FF 81 A5 26 03 7E 20 00`. Not mentioned on these pages ([Vecoven](https://www.vecoven.com/superjx/superjx.html), [Colin Fraser](http://www.colinfraser.com/jx10/jx.htm), [llamamusic](https://llamamusic.com/super-jx/ROMs.html), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp), checked 30 Dec 2026) |
| R5 | Remote panel | no message that returns the screen (the display has its own undumped controller, the µPD7538A) and no key-press message were found; APR and IPR set every parameter |

## Messages

### Vecoven firmware

| ID | Message | Function | Tag |
|---|---|---|---|
| V1 | IPR to tone A or B | `F0 41 36 0n 24 20 0g pp vv F7` edits one tone even in split or dual (3.02); per-message direction set by SYSEX IPR, each MIDI setting OFF, RECV, SEND or ON | reported ([release notes](https://www.vecoven.com/superjx/superjx/release.html), [Vecoven](https://www.vecoven.com/superjx/superjx.html)) |
| V2 | Tone CCs and NRPNs | every tone parameter of A, B or both by CC (an MSB/LSB pair per parameter) | reported ([Vecoven's CC document](https://www.vecoven.com/superjx/downloads/files/SuperJX_NRPN.pdf), [4.x document](https://www.vecoven.com/superjx/downloads/files/Sysex_IPR_MidiCC_V4.pdf)) |
| V3 | 4.x tone messages | `F0 41 39 00 24 20 0g pp vv F7`, g 1 upper/A, 2 lower/B, including the PWM parameters | reported ([4.x document](https://www.vecoven.com/superjx/downloads/files/Sysex_IPR_MidiCC_V4.pdf)) |
| V4 | Bulk load | detected by itself, no menu; needs SysEx ON or RECV and memory unprotected; a whole dump in 4–5 seconds | reported ([Vecoven FAQ](https://www.vecoven.com/superjx/superjx/faq.html)) |
| V5 | Edits from the panel or PG-800 | sent as SysEx, so they can be recorded | reported ([Vecoven](https://www.vecoven.com/superjx/superjx.html)) |
| V6 | Firmware SysEx | taken by the bootloader (power-on with B held) only | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |

### Display echo patch

| ID | Message | Function | Tag |
|---|---|---|---|
| D1 | `F0 7D 4D 4B 53 01 cc 01 <32 characters> <11 attribute bytes> F7` | sent by [houtson/mks-70_control](https://github.com/houtson/mks-70_control)'s patch of Vecoven 3.24 when the screen changes, with SysEx SEND on; 52 bytes; 7D is the non-commercial ID | reported; experimental |

## How it was found

| ID | Finding | Tag |
|---|---|---|
| H1 | Vecoven disassembled both programs with an emulator of his own (breakpoints, tracing, scripting); he found the 8031 code well written, the assigner code not, and rewrote the assigner | reported ([Vecoven, history](https://www.vecoven.com/superjx/superjx/history.html)) |
| H2 | In Vecoven 3.24 (flash), the display buffers are at 1200–127F, the MIDI send queue's enqueue at DEC7 and its interrupt at D735, a display tick at 7 ms from the timer compare; E340 onwards is erased before the version at FF30 | reported ([houtson/mks-70_control](https://github.com/houtson/mks-70_control)) |
| H3 | Roland's 1.08 was read for this folder in Ghidra: the vectors, the serial interrupt `0xACB1`, the receive state table at `0xADE6` and the SysEx parser `0xAE00`; the hook's bytes were checked in the image | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | What the `4n` handlers do with each value, and whether the 1.08 answers a request ([R3](#R3)) |
| Q2 | The protocol between the assigner and the sound boards, which [giulioz/mks-zombie](https://github.com/giulioz/mks-zombie) drives |
| Q3 | Which `4n` values the table at `0xB06B` accepts (our read gives `40`–`43` as its first entries; the whole range is not pinned) |
| Q4 | What a cartridge must hold at `0x2000` and `0x2018` for the [R4](#R4) hook, and whether Roland used it (a factory test cartridge, perhaps) |
