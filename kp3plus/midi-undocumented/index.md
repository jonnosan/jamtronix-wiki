# KP3+: undocumented MIDI

Everything the firmware accepts that no maker's document for this device describes. All of it is **read from the
code**; of these messages only `0x59` was sent to a unit (26 December 2026).

## Summary

Alongside the documented header `F0 42 3g 00 01 1A` (channel-matched), the receive parser accepts three header
shapes the maker never documents, the most interesting of which is **channel-independent**:

```
F0 42 3g 00 01 1A <fn> … F7     documented
F0 42 3g 72       <fn> … F7     short form, still channel-matched
F0 42 21 00 01 1A 7F <sub> … F7 channel-independent
F0 42 21 72       7F <sub> … F7 short form and channel-independent
```

The `0x21` third byte takes a **separate handler** (`0x122D6`) that never checks the MIDI channel — the shape of a
service/editor path, not an ordinary musical one. It requires a `0x7F` lead byte, then one of **five sub-commands**.
Together they are a **DSP access channel tunnelled over MIDI**: they load and reset a second processor and set its
parameters. **The whole path is write-only over MIDI** — none of its handlers reaches a MIDI-out path — so it can
drive the DSP but cannot read anything back out over MIDI.

All of this page is the stock firmware. With [kpand0ra](https://kpand0ra.jamtronix.com), our own addition, a unit also answers SysEx that reads its memory ([AF4](https://wiki.jamtronix.com/kp3plus/boot-and-firmware/index.md#an-unofficial-firmware-kpand0ra)).

## Messages

**Service sub-commands** (after `F0 42 21 … 7F`):

| ID | Sub | Payload | Function | Tag |
|---|---|---|---|---|
| U1 | `0x59` | variable | **writes DSP memory**: a form word, a DSP word address, then the value; form `0x0201` writes 16 bits, `0x0401` 32 bits (via `0x2776`). No address is refused | code; `0x0201` measured 26 Dec 2026 |
| U2 | `0x70` | 6 bytes + stream | **resets the DSP and starts a program of the sender's**: a 21-bit load address, a 21-bit entry address, then the program, 7 bytes in 8, until `F7` (`0x2FD8`). No length or sum is checked | code |
| U3 | `0x71` | 3 bytes + stream | set a 21-bit address, then stream data to it with autoincrement — the writes land at external `0x200000`+ | code |
| U4 | `0x72` | 6 bytes | the effect-parameter editor, below (`0x00C774`) | code |
| U5 | `0x73` | 8 bytes | copy the payload into four parallel RAM tables, indexed by its first byte (`0x00C964`) | code |

**The `0x72` parameter editor.** The 6-byte payload is `GROUP ITEM VALUE DATA_MSB DATA_LSB <unused>`; the two data
bytes combine to a 14-bit value `(DATA_MSB << 7) | DATA_LSB`.

| ID | Field | Role | Tag |
|---|---|---|---|
| E1 | GROUP (byte 0) | one of five dispatch paths at `0x00C774` (groups 0–4 are the parameter path; 5–9, ≥0x0A and 0x0F branch elsewhere) | code |
| E2 | ITEM (byte 1) | a parameter category: non-zero and below 0x28, sized by a per-item exclusive-maximum table at `0x27C94`; 33 of the 40 slots are live (1–30, 35, 37, 39) | code |
| E3 | VALUE (byte 2) | the sub-parameter, bounded by that item's maximum; it indexes a per-item pointer table at `0x27B14` whose entries (in `0x031904`+) point in turn to a per-value routine (near `0x12882`) | code |
| E4 | DATA (bytes 3–4) | the 14-bit value written: each routine masks it, stores it in a RAM shadow and posts a mailbox message to the DSP | code |

So `0x72` is the single-parameter write the documented protocol lacks: a bounded `group → item → value → routine`
dispatch targeting the DSP. The items are the [effect types](https://wiki.jamtronix.com/kp3plus/dsp/index.md#effect-types) and the groups 0–4
the five effect slots. Groups `0x0A`–`0x0E` edit a slot itself: parameter 0 **changes its effect type on the spot**, 1, 3 and 5 its sources, 2, 4 and 6
their gains (`0xC8A4`). [code]

**`0x73` rewrites a row of the [controller matrix](https://wiki.jamtronix.com/kp3plus/dsp/index.md#pad-and-knobs)**: row, controller, group, an unused byte, parameter, low, high. [code]

**The DSP host port.** `0x71` and the `0x59` mailbox writers drive a small window of 16-bit register pairs at
external `0x200000`–`0x200006` as address / data (with autoincrement) / control, with a reset line and a ready
flag — the signature of a host-port interface to the TMS320VC5501 DSP (see [hardware.md](https://wiki.jamtronix.com/kp3plus/hardware/index.md)). The
firmware *can* read that window back internally (`0x20000A`), but no code on the `0x21` service path transmits, so
the read-back is not exposed over MIDI.

**What the factory test program sends.** With the [test program](https://wiki.jamtronix.com/kp3plus/menu-map/index.md#the-factory-test-program) running, the unit reports on its serial MIDI port (the MIDI OUT
socket, inferred), with a third header, `F0 42 22 00 01 1A`. The messages are sent from `0xE20A`–`0xE2A4`:

| ID | Message | When | Tag |
|---|---|---|---|
| R1 | `F0 42 22 00 01 1A 6E nn F7` | one of tests 0–7 starts (those that check the unit by itself); `nn` = the test plus 1 | code |
| R2 | `F0 42 22 00 01 1A 6F nn F7` | one of tests 8 and up starts (those that need a person); `nn` = the test less 7 | code |
| R3 | `F0 42 22 00 01 1A 6D ss F7` | a step inside the test | code |
| R4 | `F0 42 22 00 01 1A 6C ss rr F7` | a step's result | code |

The code also holds a receive routine for this header (`0xE0E2`), but nothing found in this version calls it, so the tests
can't be started over MIDI as far as the code shows.

## How it was found

Read from the 1.04 image with Ghidra (the H8S processor module) and confirmed against the raw disassembly. The
receive state machine is at `0x0400A`; it installs the `0x122D6` handler directly for the `0x21` header. That the
path is **write-only** is a call-graph result: from the five sub-handlers and every routine they reach, none calls
any of the firmware's three MIDI-out enqueue routines (`0x3EEA`, `0x3F42`, `0x3F70`).

**Hazards.** [code; what follows from them is inferred]

All rows: code (what can happen is inferred from it), unless a row says otherwise.

| ID | Message | What can happen |
|---|---|---|
| Z1 | `0x59`, `0x71` | no address is checked, so a wrong one overwrites the running DSP program |
| Z2 | `0x70`, `0x71` cut short | the stream stays open: the next `F0 42 21` message, whatever it is, goes on into DSP memory. Only a power cycle is a safe way on |
| Z3 | `0x72` with a type of `0x40` or up for slot 0 | most of them load over the kernel's code |
| Z4 | `0x73` with a row above 15 | writes H8S RAM past the matrix |

## Open questions

- What each effect type's parameters do, one by one.
- How the SD card attaches (it is on none of the external memory areas, so probably a serial interface).
- On-unit confirmation of `0x70` to `0x73`.
