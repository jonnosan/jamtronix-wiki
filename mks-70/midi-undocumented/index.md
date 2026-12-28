# Roland MKS-70: undocumented MIDI

Everything the firmware accepts or sends that Roland's documents leave out. No firmware was read here; nothing was
tried on a unit.

## Summary

Roland's own program is not reported to accept anything undocumented. The new MIDI surface belongs to Vecoven's
firmware, documented by Vecoven rather than Roland, and to an experimental patch of it.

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

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether Roland's 1.08 answers anything besides the documented PGR, APR, IPR and BLD |
| Q2 | The protocol between the assigner and the sound boards, which [giulioz/mks-zombie](https://github.com/giulioz/mks-zombie) drives |
