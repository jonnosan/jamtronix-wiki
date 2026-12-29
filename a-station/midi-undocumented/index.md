# A-Station: undocumented MIDI

What OS 2.1.02 does on MIDI beyond the user guide. Read from the code; **what is tagged *code* only has not been tried on a
unit.** Addresses are for OS 2.1.02.

## Summary

| ID | Find | Tag |
|---|---|---|
| X1 | **NRPN 104–107**: edit one field of a packed parameter | code |
| X2 | **CC 90 = Distortion Level** (the manual: no CC); CC 113 and NRPN 24–26 reach "reserved" program bytes | code |
| X3 | NRPN 34–37 and 39 store global bytes the manual marks "future" | code |
| X4 | SysEx product **`41`** accepted as well as `40` | code |
| X5 | No hidden SysEx: only types `00`–`03` and `40`–`43`; no identity reply | code |
| X6 | **A panel combination sends the factory OS out of MIDI OUT** as an update file | code |
| X7 | **The globals dump sends the stored globals, not the live ones**, and the globals are stored only on leaving the mode: an NRPN to a global works at once but doesn't show in a dump | code |
| X8 | **The panel transmits exactly what the unit receives**: each edit goes out as its CC or NRPN (including CC 90, CC 113, NRPN 24–26), only when the value changes; packed parameters as the whole byte | code |
| X9 | **Local Control off: edits and program selections are sent but not applied** | code |
| X10 | Globals edited on the panel go out as CC 122 (Local Control) and NRPN 32–47, even with Local Control off; power-up bank, power-up program and memory protect never go out | code |

## Messages

### One map for every CC and NRPN

Every CC that isn't special-cased, and NRPN 0–47, goes through one 176-byte table at 0xA4AE: CC *n* → entry *n*,
NRPN *n* → entry 128 + *n*; each entry is a byte offset into the sound (program bytes 0–127, at 0xA280) or the
globals (global byte = offset − 0xA6). It agrees with the manual except [code]:

All rows: code (OS 2.1.02); the last column documented (manual v1.1), unless a row says otherwise.

| ID | Message | Sets | Manual (v1.1) |
|---|---|---|---|
| M1 | **CC 90** | program byte 97, **Distortion Level** | not listed: the manual says distortion level has no CC |
| M2 | CC 113 | program byte 71 | "future" (byte 71 reserved) |
| M3 | NRPN 24, 25 | program bytes 124, 126 | reserved |
| M4 | NRPN 26 | program byte 127: packed parameter 11 (oscillator, source, PW and LFO selectors) | reserved; packed 11 has no listed CC or NRPN |
| M5 | NRPN 34–37, 39 | global bytes 6–9, 11 | "future"; nothing reads them directly, so probably stored and unused |

Special-cased CCs, outside the map: 1 mod, 2 breath, 7 volume, 32 bank (1–4), 64 sustain/arp latch, 98 + 6 NRPN,
120 all sound off, 123–125 and 127 all notes off (value 0 only), 126 all notes off (any value). CC 0, CC 99, CC 38 and
CC 121 do nothing [code].

### NRPN 104–107: packed-field edits

The packed CCs (65, 67, 70, 71, 78, 79, 89) set several bit-fields at once. NRPN 104–107 set **one field** and leave
the rest of the byte alone; the value carries the field number and the setting [code]:

All rows: code (OS 2.1.02), unless a row says otherwise.

| ID | NRPN | Field width | Value | Fields |
|---|---|---|---|---|
| P1 | 104 | 1 bit | field × 2 + bit | 22 |
| P2 | 105 | 2 bits | field × 4 + value | 17 |
| P3 | 106 | 3 bits | field × 8 + value | 3 |
| P4 | 107 | 4 bits | field × 16 + value | 2 |

The fields are the manual's packed parameters 1–11 (program bytes 0, 5, 6, 78, 79, 80, 88, 121–123, 127) plus a
3-bit field (bits 0–2) and a 4-bit field (bits 3–6) in **program byte 126**, which the manual calls reserved. What
bytes 126, 124 and 71 do in the sound engine is not traced: the engine gets program bytes through bulk copies.

### SysEx

| ID | Item | Detail | Tag |
|---|---|---|---|
| S1 | Products | `40` (A-Station) or **`41`**, very probably the K-Station's ID | code; inferred |
| S2 | Channel | `7F` or the Rx channel | code |
| S3 | Types | `00`–`03` (sound, program, pair, global; 128 or 256 bytes) and `40`–`43` (their requests). `41`/`42` need bank 1–4 and program < 100; `42` an even program | code |
| S4 | OS update types | `7D`/`7E`/`7F` are not handled by the running OS's parser: the same image's boot code takes them, at power-on with MODE SELECT held ([boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), K1) | code |
| S5 | One stored program | request `41` honours the **bank byte it carries**, not the selected bank: `F0 00 20 29 01 40 7F 41 01 11 02 bb pp F7` returns type `01` with that bank and program | measured 26 Dec 2026 (on [our patched OS](https://wiki.jamtronix.com/a-station/os-3.0.05/index.md), whose dump code is 2.1.02's) |

### Sending the factory OS (X6)

**In MIDI TX CH mode (MODE SELECT until the Tx channel LED is lit), hold number buttons 4 and 6 together, without 5**:
the OS sends the factory image (flash 0x200000) out of MIDI OUT as a complete update file in the format of
[boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md), U1–U3 [code: 0x3432 tracks buttons 4–6 in that mode only and calls
the sender at 0x10DC]. It only sends; nothing is written. A recording of it is that unit's factory OS, and its
version bytes say which OS it is.

Done on one unit (24 Dec 2026, measured): as soon as 4 and 6 were held the display counted the percentage sent, 1 up
to `00` (100), and the 98 messages arrived in 16 s; every sum checks, and the version bytes `08 06` make it OS 1.0.06.
A copy of that recording is on the [Internet Archive: novation-a-station-os-1.0.06](https://archive.org/details/novation-a-station-os-1.0.06) ([sources.md](https://wiki.jamtronix.com/a-station/sources/index.md), R4).

The mode numbers in the code: 0 Program, 1 MIDI Rx channel, 2 MIDI Tx channel, 3 Utility, 4 Save; MODE SELECT
steps down and wraps from 0 to 4 [code]. Panel keys reach the OS as ASCII codes: `0`–`9` the number buttons, `S`
MODE SELECT, `P` +, `N` −, `D` DEMO [code].

### Live and stored globals (X7)

| ID | Item | Detail | Tag |
|---|---|---|---|
| G1 | NRPN 0–47 | CC 98 (number) then CC 6 (value) writes the live value at once; the only gate is the channel | code |
| G2 | Storing | the globals are written to flash (0x21FF00) **only when MODE SELECT leaves the Rx, Tx or Utility mode**, or when a global dump (type `03`) is received with memory protect off | code |
| G3 | The globals dump | type `03` (and request `43`) sends the 256-byte **page in flash**, not the live values | code |
| G4 | So | an NRPN to a global (e.g. 40, master tuning) takes effect but a dump shows the old value until the mode is left with MODE SELECT. This fits the measured D8 in [midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md) | code; inferred (that D8 is this) |

## What it transmits (X8–X10)

Every writer of the MIDI-out queue (a 256-byte ring at 0xAB50, filled by 0xF28, emptied by the SCI0 transmit
interrupt at 0xF6C, which sends a waiting clock byte first) was listed. All channel messages use the **Tx
channel** (global byte 5) [code].

| ID | Sent | When | Tag |
|---|---|---|---|
| T1 | **A CC or NRPN per panel edit** (knob, or a value changed in a keypad menu); an NRPN as CC 98 = number then CC 6 = value (CC 99 never sent) | only when the value differs from the last one sent for that parameter; that memory is cleared whenever a program is loaded, so the first touch of each control after a program change always sends (0x4A54) | code |
| T2 | **CC 32 = bank (1–4), then the program change** | a program selected on the panel (keypad or ±) | code; measured 26 Dec 2026 (the + key) |
| T3 | Arpeggiator notes | per the arp's note destination ([midi-documented.md](https://wiki.jamtronix.com/a-station/midi-documented/index.md), D17) | code |
| T4 | Clock (F8) | Clock Source `IS` or `ES` only (D18) | code |
| T5 | SysEx dumps | on a request (`40`–`43`) or from the UTILITY keys (D15). Each data byte is sent as it is, masked to 7 bits (no 8-to-7 packing); the header is a template in the image, so the SysEx channel is always `7F` and the version bytes are the image's | code |
| T6 | The factory OS | the Tx-mode combination (X6) | code |

Nothing else is ever sent: no pitch bend or pressure, no Start/Stop/Continue/SPP, no Active Sensing, and nothing
received is passed on [code].

**How an edit becomes a message.** Two tables in the image, 186 entries each, one per edit-buffer offset (program
bytes 0–127, then 38 bytes of packed-parameter fields kept unpacked for the menus, then the 20 globals) [code]:

All rows: code (OS 2.1.02), unless a row says otherwise.

| ID | Table | Detail |
|---|---|---|
| E1 | 0xA33A, the message | below 0x80 = CC *n*; 0x80 and up = NRPN (*n* − 0x80). For program bytes it is **exactly the inverse of the receive map** at 0xA4AE (checked entry by entry), so every edit goes out on the message that sets it |
| E2 | 0xA3F4, the kind | 0 = a plain program byte: applied only if Local Control is on, then sent. 1–11 = a field of packed parameter *n*: the field is packed back into its byte and **the whole byte** goes out on that byte's message. 0x7F = a global: always applied and sent. 0xFE / 0xFF = never sent (power-up bank and program, memory protect, and four menu-only fields) |

Recording the panel into a sequencer therefore captures every move as a message the unit takes back; a packed
parameter replays as its whole byte, so a recorded change to one field also re-sends the others in that byte
[code; inferred (replay)].

## How it was found

Novation's OS 2.1.02 update file was decoded into its 43,008-byte program image (see
[boot-and-firmware.md](https://wiki.jamtronix.com/a-station/boot-and-firmware/index.md)), then disassembled with GNU binutils built for `h8300-elf` and decompiled in Ghidra with an H8/300H processor
module. The receive path was followed from the serial interrupt to the parser's tables (one 6-byte entry per status: handler,
data bytes, flags), and the CC/NRPN map read off its table. The documented CC column was then checked on the unit
(68 CCs each set exactly the program byte the manual says), which is good evidence the map was read right.

The transmit side was found from the other end: every write to the serial transmit register, then every caller of
the queue's put routine. Much of the panel code is reached only through jump tables and handler records, which
Ghidra's auto-analysis doesn't follow; seeding it with every call target from the binutils listing and every code
pointer in the table area recovered about 5 KB of it, including the edit-to-MIDI path.

## Open questions

| ID | Question |
|---|---|
| Q1 | `IS` clock on a unit (knob turns and a panel program change are measured: turning the filter cutoff knob sent CC 105 on the Tx channel, 342 messages in about 5 s, 24 Dec 2026) |
| Q2 | Whether program bytes 71, 124 and 126, which no code was seen to read, change the sound on a unit |
| Q3 | Whether product `41` is the K-Station |
| Q4 | What is still tagged *code* only, on a unit (NRPN 104–107, CC 90 and X7 first) |
| Q5 | Whether one tick of the internal clock is one F8 (24 per beat) |
