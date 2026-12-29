# Roland D-110: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the D-110 describes. 1.06 was read here
(the receive path, code); the other rows are from the 1.10 code map published by
[yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md). Nothing was tried on
a unit here.

## Summary

In the 1.06 receive code, nothing beyond Roland's documented exclusive set was found except the `F0 00` path (U1),
which is there in 1.06 as in 1.10 (code).

The SysEx address map is a ten-entry table in the program, and it includes an LCD text area at `20 00 00` like the
MT-32's display message. SysEx with the non-Roland ID `00` is not dropped but stored for a serial debug monitor.
Neither is in the D-110's documents.

## Messages

### Address map (1.10)

The parser at `42C5` takes `41 dev 16 cmd`; the table at `470C` (MSBs) and `4718` (size, RAM base) gives:

| ID | MSB | RAM | Size | Device number checked | Likely contents | Tag |
|---|---|---|---|---|---|---|
| A1 | `00` | `E000` + 16 × part | 16 per part | the part's receive channel | patch temporary area, per part | reported |
| A2 | `01` | `E090` | 340 | the rhythm part's channel | rhythm setup, 85 keys × 4 | reported |
| A3 | `02` | `E1E4` + 246 × part | 246 per part | the part's channel | timbre temporary area, per part | reported |
| A4 | `03` | `E000` | 484 | unit number | `00` and `01` as one block | reported |
| A5 | `04` | `E1E4` | 1968 | unit number | all eight timbre temporaries | reported |
| A6 | `05` | `E994` | 1024 | unit number | patch memory, 128 × 8 | reported |
| A7 | `06` | `C000` | 8 KB | unit number | timbre memory, first half | reported |
| A8 | `08` | bank window, RAM page `11` | 16 KB | unit number | timbre memory, rest | reported |
| A9 | `10` | `ED94` | 33 | unit number | system area; bytes 1–3 set the reverb latches | reported |
| A10 | `20` | `F6AC` | 129 | unit number | LCD text area, as on the MT-32 | reported |

"Likely contents" follows the MT-32 family's documented map; the ranges and sizes are read from the table (reported).
Parts 1–8 answer on their own channels for `00` and `02`, so a message there reaches whichever part listens on that
device number.

### Other IDs and messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 00 …` | not dropped: stored in its own ring (`FF00`–`FFFF` in 1.10) read by the serial debug monitor; purpose unconfirmed | reported; code (1.06: the receive interrupt sends the bytes after `F0 00` to their own ring) |
| U2 | any other maker ID | ignored | reported; code (1.06) |
| U3 | buffer overflow | an over-long SysEx queues `F0 00 F7`; a full queue gives the "Exclusive Buffer Overflow" error | reported |
| U4 | active-sensing timeout | after about 30 ticks with no `FE` the unit acts as if it got a reset (`FF`) | reported |
| U5 | `FC` Stop | queued; clock, Start and Continue are ignored | reported |

## How it was found

By [yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md), tracing 1.10 from
the serial interrupt (`1DAC`) to the parser with its own MCS-96 disassembler, checked against MAME's. Our read of
1.06 in Ghidra followed the serial interrupt (vector `0x200C` → `0x1DAE`) to the ID check and the two rings, and the
exclusive parser's state machine (`0x40D6`, `0x413A`): it compares the command byte with RQ1 (`11`), DT1 (`12`) and
the handshake commands WSD (`40`), RQD (`41`), DAT (`42`), ACK (`43`), EOD (`45`), ERR (`4E`) and RJC (`4F`), all in
the documented list ([midi-documented.md](https://wiki.jamtronix.com/d-110/midi-documented/index.md)). Nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether a DT1 to `20 00 00` puts text on the D-110's LCD, as on the MT-32 |
| Q2 | What the debug monitor accepts through `F0 00` |
| Q3 | Whether the D-110 answers a Universal Identity Request (nothing in the parser suggests it) |
| Q4 | Whether 1.01 and 1.06 have the same address table |
