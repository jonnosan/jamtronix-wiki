# Korg DSM-1: documented MIDI implementation

What Korg documents in the DSM-1 owner's manual, restated in our own words, then how the Version 13 code handles it. No unit was tried.

## Sources

The DSM-1 owner's manual, MIDI Implementation section ([polynominal.com copy](https://www.polynominal.com/Korg-DSM-1/korg-dsm1-manual.pdf)); details in [sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 42 3n 15 ff …  F7`: Korg `42`, format `3n` (n = system common channel − 1), device `15`, function `ff` | documented |
| V2 | Device ID request | `F0 42 4n F7`; the unit answers `F0 42 3n 15 F7` | documented |
| V3 | Channel | the system common channel is set in System mode function 4; program changes on it select combinations | documented |
| V4 | Address and length | 3 bytes, 7 bits each, low bits first: a0–a6, a7–a13, a14–a18; addresses 0–261,885 a bank | documented |
| V5 | PCM word | 12 bits in 2 bytes: bits 0–4 in the first byte (shifted up two), bits 5–11 in the second; 2,048 is zero | documented |
| V6 | Checksum | low 7 bits of the sum of the bytes after the function ID, up to the checksum | documented |
| V7 | Names | 8 bytes of 7-bit ASCII, 20h–7Fh, not `"`, `*` or `?` | documented |

## Messages

### Channel messages (received)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on / off | velocity 1–127 received; release velocity ignored | owner's manual | documented |
| C2 | CC 1, 2 | oscillator and filter modulation | owner's manual | documented |
| C3 | CC 7 | volume | owner's manual | documented |
| C4 | CC 64, 66 | damper, sostenuto | owner's manual | documented |
| C5 | CC 123 and mode messages | all notes off, per timbre | owner's manual | documented |
| C6 | Program change 0–31 | a program per timbre, or a combination on the system channel | owner's manual | documented |
| C7 | Channel pressure, pitch bend | bend LSB ignored | owner's manual | documented |
| C8 | Active sensing | the only real-time message listed; clock, start and stop are not | owner's manual | documented |

### SysEx (function byte after `F0 42 3n 15`)

| ID | Function | Name | Direction | Tag |
|---|---|---|---|---|
| X1 | `12` | Mode request | receive | documented |
| X2 | `42` | Mode data: mode, combination, editing program, modified flags | both | documented |
| X3 | `16` / `45` | Multisound list request / list (per bank: name, length, base address of each) | receive / both | documented |
| X4 | `15` / `44` | Multisound parameter request / dump (up to 16 sounds of 18 bytes each) | receive / both | documented |
| X5 | `14` / `43` | PCM data request / dump (bank, start, end + 1, then 12-bit words) | receive / both | documented |
| X6 | `17` / `46` | Combination or program list request / list of names | receive / send | documented |
| X7 | `10` / `40` | Program parameter request / dump (name and 48 parameters) | receive / both | documented |
| X8 | `41` | Program parameter change: parameter number 0–47 and value | receive | documented |
| X9 | `11` | Program write request: store the edit buffer to a program number | receive | documented |
| X10 | `19` / `49` | Combination parameter request / dump (name, voice mode, type, 4 timbres of 17 bytes) | receive / both | documented |
| X11 | `1A` | Combination write request | receive | documented |
| X12 | `1E 01` | Data processing: move PCM data from one bank address to another | receive | documented |
| X13 | `1E 02` | Data processing: fill a range of PCM memory with one value | receive | documented |
| X14 | `1E 03` | Data processing: reverse a range of PCM data | receive | documented |
| X15 | `21`, `22`, `23`, `24`, `25` | write completed, write error, load completed, load error, processing completed | send | documented |

### Mode data (`42`)

| ID | Byte | Meaning | Tag |
|---|---|---|---|
| D1 | mode | 0 Play, 1 System, 2 Combination, 3 Edit System, 4 Edit Multisound, 5 Program, 6 Sample, 7 Harmonic Synthesis, 8 Edit Sound, 9 Make/Remake Multisound, A Disk Utility, B Remote Edit | documented |
| D2 | received mode | only 0 (Play) and B (Remote Edit) are acted on | documented |
| D3 | combination | 0–31 selects a combination when Play or Remote Edit is set | documented |
| D4 | editing program | 0–31 calls a program to the edit buffer; it must be set before program parameters are edited | documented |
| D5 | modified flags | bit 0 combinations, 1 programs, 2 multisounds, 3 PCM; sent as set, cleared by a 1 when received | documented |

## Where the unit differs from the documents

Nothing measured on a unit. From the Version 13 code (addresses are offsets in the IC45 or IC44 image):

| ID | Item | What the code does | Tag |
|---|---|---|---|
| W1 | Header checks | the resident parser compares a message's bytes with `42` (Korg) and `15`, then a function byte: `01` at IC45 `0x5E0A` and `02` at the next check, `0x5E27`; a third check, at IC45 `0x6B29`, takes `42`, `15` and any non-zero function. Where the documented format byte `3n`, which sits between `42` and `15`, is taken out before these checks was not traced | code; open (the `3n` byte) |
| W2 | Replies | the transmit path writes `F0` (IC45 `0x776B`) and `F7` (`0x165B`); one reply, built at IC45 `0x12CC`–`0x12EC`, sends `42` (`LD A,0x42; CALL 0x1644`), then bytes from RAM at `0xF297` (channel and set-up), `0xDC70`, `0xF2AD` and `0xF298`, then `F7`. Which request it answers was not traced | code |
| W3 | Parameter changes | after a header match the dispatch looks up a table of 18-byte (`0x12`) records at IC45 `0xED31` and a table of 3-byte parameter definitions at IC45 `0x5EB4`, and applies the change | code |
| W4 | Gate | no mode flag guards the header match: the header is accepted in any mode. The full per-function gate and reply matrix was not traced | code (partial) |
| W5 | Channel messages | a running-status parser in the IC45 overlay (`0xECC0`–`0xED28`) splits status from data bytes and keeps the channel (status & `0x0F`) at RAM `0xF297` | code |
| W6 | Remote Edit mode | the main program names it `MIDI REMOTE EDIT` (IC44 `0x18A9`) | code |

The owner's manual's System mode chapter says functions 1–5 can be chosen, but lists six (the sixth is audio trigger) (documented).
