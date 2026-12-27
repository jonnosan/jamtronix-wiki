# KP3+: documented MIDI implementation

What the maker documents, restated in our own words. The last section records where the firmware was found to
differ from or complete the documents.

## Sources

Korg's KP3+ owner's manual and the separate KP3+ MIDI implementation document (both linked in [sources.md](https://wiki.jamtronix.com/kp3plus/sources/index.md)).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | SysEx header | `F0 42 3g 00 01 1A` — `42` Korg, `3g` the format ID with *g* = the global MIDI channel, `00 01 1A` the KP3+ model ID, then a one-byte function code, data, `F7` | documented |
| C2 | Packing | data is sent 7 bytes into 8: the first byte of each group carries the seven high bits of the next seven data bytes, least-significant first | documented |
| C3 | Channels | one global MIDI channel (1–16), set in the panel's MESSAGE menu | documented |

## Messages

**Function codes** (the one byte after the header):

| ID | Code | Direction | Function | Tag |
|---|---|---|---|---|
| F1 | `0E` | received | Global Data Dump Request | documented |
| F2 | `1C` | received | 1 Program Memory Data Dump Request | documented |
| F3 | `1E` | received | Sample Data Dump Request | documented |
| F4 | `27` | both | Sample Receive Ready (handshake) | documented |
| F5 | `4C` | both | 1 Program Memory Data Dump | documented |
| F6 | `4E` | both | Sample Header Data Dump | documented |
| F7 | `4F` | both | Sample Data Dump | documented |
| F8 | `51` | both | Global Data Dump | documented |
| F9 | `21` | transmitted | Write Completed | documented |
| F10 | `22` | transmitted | Write Error | documented |
| F11 | `28` | transmitted | Irregular Mode Error | documented |
| F12 | `29` | transmitted | Irregular Condition Error | documented |

Eight codes are recognised on receive (`0E 1C 1E 27 4C 4E 4F 51`); nine are transmitted (`21 22 28 29 27 4C 4E 4F 51`).
The whole surface is request-a-dump / send-a-dump plus status replies — there is **no documented parameter-change
message**. Samples move in both directions (`1E` request → `4E` header + `4F` data, with `27` as the handshake);
the dump payload layouts are in [file-formats.md](https://wiki.jamtronix.com/kp3plus/file-formats/index.md).

**Control Change and notes** (normal mode; sent and received, editable in the panel's MESSAGE menu):

| ID | Control | Message | Tag |
|---|---|---|---|
| M1 | Touch pad X / Y | CC 12 / CC 13 | documented |
| M2 | Touch pad on/off | CC 92 | documented |
| M3 | LEVEL slider (gate time) | CC 93 | documented |
| M4 | FX DEPTH knob | CC 94 | documented |
| M5 | HOLD button | CC 95 | documented |
| M6 | Sample bank A / B / C / D | note 36 / 37 / 38 / 39 | documented |
| M7 | PROGRAM/BPM knob | program change + bank select; and MIDI clock when the clock source is Internal | documented |

**External Control mode** (a panel mode that turns the unit into a controller) reassigns these: pad X/Y to CC 70/71,
the half-axis and diagonal to CC 72–76, the eight MEMORY buttons to CC 49–56, with the pad on/off, knob, slider and
HOLD as above. [documented]

**Device Inquiry**: the unit answers the universal `F0 7E <dev> 06 01 F7` with a reply carrying manufacturer `42`,
family bytes `1A 01` (matching the `00 01 1A` model ID) and a revision field; `dev` is the global channel less one. [documented; the responder is at `0x3EEA` in the code]

A unit on channel 16 answered `F0 7E 0F 06 02 42 1A 01 00 00 00 02 00 01 F7` [measured 15 Dec 2026]. The same
unit gives `00 04 00 01` at the end since its update from firmware 1.02 to 1.04 [measured 26 Dec 2026], so the revision field is the firmware version, minor number first [inferred].

## Where the unit differs from the documents

| ID | Finding | Tag |
|---|---|---|
| W1 | The incoming function code is looked up in a validation table that holds **exactly the eight documented receive codes**, high-bit-terminated; nothing else is accepted on the documented header. So the documented receive path is complete, not merely all we happened to try. (`0x41DA` dispatch, table at `0x41FA`.) | code |
| W2 | The dump sizes match the document's predictions, confirmed on a unit: the Global dump returns 301 wire bytes (7 header + 293 packed + `F7`; the 293 unpack to 256), each Program Memory dump 812 bytes, and a Sample Header dump 19 wire bytes (16 unpacked). | measured 15 Dec 2026 |
| W3 | With no samples loaded, a Sample Header dump reports no sample and the `27` handshake then yields no `4F` — the documented empty-bank behaviour. | measured 15 Dec 2026 |
| W4 | A pad position sent as CC 12 or 13 is rounded down on the way: 64 arrives as 63 and 65 as 64, while 0 and 127 arrive as they are. To place the pad exactly, read back what arrived or send one more. | measured 27 Dec 2026 |
| W5 | A Program Change loads the program only. Recalling one of the eight memories on the panel also restores its FX DEPTH, HOLD and held pad position (`0x7446` against `0x76D8`). | code |
| W6 | While a program memory dump goes out, and for about 600 ticks after it (taken as 0.6 s), the main loop does a shorter round that leaves out the panel and the pad (`0x2406`–`0x2446`). Eight requests in a row were all answered, about 0.35 s each. | code; measured 27 Dec 2026 (the answers) |
