# KP3+: undocumented MIDI

Everything the firmware accepts that no maker's document for this device describes. All of it is **read from the
code**; nothing on this path was sent to a unit.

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

## Messages

**Service sub-commands** (after `F0 42 21 … 7F`):

| ID | Sub | Payload | Function | Tag |
|---|---|---|---|---|
| U1 | `0x59` | variable | sub-dispatcher: on its first 16-bit word, a DSP-mailbox write of a 3- or 4-word message (via `0x2776`) | code |
| U2 | `0x70` | 6 bytes | DSP reset-and-handshake: pulse a line, wait on a ready flag, then act (`0x002FD8`) | code |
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
dispatch targeting the DSP. What each item and value *mean* as a named effect parameter is **inferred**, not read.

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

**Hazard.** `0x71` and the `0x59` mailbox writers put data into a second processor's memory from outside the box
with no channel check; a wrong address is not a wrong parameter. Nothing here has been sent to a unit.

## Open questions

- What each `0x72` item and value *is* as an effect parameter (the records they reach are not yet interpreted).
- How the SD card attaches (it is on none of the external memory areas, so probably a serial interface).
- On-unit confirmation of the whole service path — untried by design, given the hazard.
