# DigiTech TSR-24 and TSR-24S: documented MIDI implementation

What DigiTech documents, restated in our own words. Nothing was tried on a unit.

## Sources

The TSR-24S Owner's Manual for OS V2.00, section 6 (the MIDI menu) and the MIDI implementation chart in the
appendix ([a scan](https://www.tube-tester.com/sites/tsr24/man/TSR-24S-engl.pdf)), and DigiTech's **MIDI System
Exclusive Documentation for MIDI Compatible S-DISC Products**, manual version 1.25 of 14 May 1996
([a copy on tube-tester.com](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf)), which gives the
TSR-24 the extended SysEx set from software 2.0 on: that is the TSR-24S's OS. Details in [sources.md](https://wiki.jamtronix.com/tsr-24s/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | 1–16, ALL CHANNELS (omni) or DISABLED, which ignores all MIDI; remembered; mode 3 | documented |
| N2 | SysEx header | `F0 00 00 10 0n 40`: DOD/DigiTech's ID `00 00 10`, then `n` = the MIDI channel minus one, then the device byte `40` for the TSR-24 (extended SysEx); the next byte is the procedure number | documented (S-DISC SysEx) |
| N3 | Other device bytes | `41` GSP-2101 and `45` Valve FX (extended); `42` TSR-12, `43` RP-10, `44` Legend II (basic: bulk and program dumps only) | documented (S-DISC SysEx) |
| N4 | Data bytes | every 8-bit byte goes as two MIDI bytes: first bit 7 alone, then bits 6–0 | documented (S-DISC SysEx) |
| N5 | RAM addresses | a bank byte (normally `00`) and a 16-bit address, each half split as in N4, high half first; the configuration-address reply (`41`) sends the low half first | documented (S-DISC SysEx) |
| N6 | Program numbers | program change 0–127 reaches programs 1–128 through a receive map; in SysEx a bank byte `00` or `01` and a number `00`–`7F` reach programs 1–256 | documented |
| N7 | Identity | no Universal Identity reply is documented | documented (by its absence) |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change in | selects a program through the Prg Receive Map | MIDI menu, chart | documented |
| M2 | Program change out | SEND PRG on: the unit sends a program change as programs are stepped | MIDI menu | documented |
| M3 | Program change, device mapping | Prg Send Map: one received program change can send separate program changes to up to four other devices, each on its own channel | MIDI menu | documented |
| M4 | Control change in | any controller can be linked to any parameter: up to 10 local links per program and 20 global links that are always active (TSR-24S); channel pressure is treated as one more controller | MIDI menu, chart, S-DISC SysEx | documented; the counts reported ([Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s)) |
| M5 | Control change in, TSR-24 | up to four local links per program and global links without a set limit | — | reported ([Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/digitech-tsr24/10823)) |
| M6 | Control change out | not sent (chart) | chart | documented |
| M7 | Notes, pitch bend, aftertouch, clock, song position | not used; pitch bend is ignored on every S-DISC product | chart, S-DISC SysEx | documented |
| M8 | Display CC's | a MIDI-menu option that shows incoming controller numbers, to help with linking | MIDI menu | documented |

### SysEx dumps

| ID | Dump | How it is sent | Tag |
|---|---|---|---|
| S1 | Bulk dump: the whole memory, 25,856 bytes | MIDI menu, NEXT three times, Access 1; or SysEx `49` (P12) | documented |
| S2 | Program dump: one program, under its own or another program number | MIDI menu, NEXT three times, Access 2, choose source and target, Access 3; or SysEx `01` (P3) | documented |
| S3 | Receiving | the MIDI In accepts SysEx (rear-panel description); the error and status reply (P26) reports a bad or wrong-version dump | documented |
| S4 | MIDI merge | MIDI Out can merge incoming MIDI with the unit's own; a separate MIDI Thru copies the input | documented |

### SysEx procedures (S-DISC SysEx)

All follow the header in N2. "Reply" means the unit answers with the procedure named.

| ID | Procedure | Bytes after the header | Function | Tag |
|---|---|---|---|---|
| P1 | `00` request configuration address | — | reply `41` | documented |
| P2 | `41` configuration address | 4 bytes: a 16-bit RAM address (N5) | where the 56-byte configuration block lies (below this table); DigiTech says it is mainly for its own programming | documented |
| P3 | `01` request one program | bank, number (N6) | reply `42` | documented |
| P4 | `42` one program | bank, number, then the program as N4 pairs, length varying | loads a program; an invalid destination is ignored. Layout in [file-formats.md](https://wiki.jamtronix.com/tsr-24s/file-formats/index.md#formats) | documented |
| P5 | `06` request RAM area | bank, 4 address bytes, count 1–127 | reply `10` with that many bytes of RAM | documented |
| P6 | `10` data response | bank, address, count, data | the RAM read; ignored if sent to a unit | documented |
| P7 | `47` receive RAM area | bank, address, count 1–127, data | **writes RAM**, then reloads the program as P9 does | documented |
| P8 | `48` receive large RAM area | bank, address, a 21-bit count in three 7-bit bytes (low first), data | **writes a large block of RAM**; the bulk dump arrives as one or more of these | documented |
| P9 | `20` reset program | — | reloads the stored program and the fast program cache; unstored edits are lost | documented |
| P10 | `21` reset device | — | reboots as at power-on; unstored edits are lost | documented |
| P11 | `22` reset factory settings | what, then a reserved byte | `00` reloads the factory programs from the EPROM, `01` the factory software defaults, `02` both | documented |
| P12 | `49` request bulk dump | — | reply: one or more `48` | documented |
| P13 | `31` request algorithm | algorithm `00`–`7F` (1–128) | reply `30` | documented |
| P14 | `30` receive algorithm | algorithm, then data as N4 pairs | loads a user algorithm, into the slot asked for or the next free one; DigiTech notes that a reply's algorithm number may not match the request | documented |
| P15 | `50` request module table | — | reply `51` | documented |
| P16 | `51` module table | per module: ID, a short name of up to 6 characters, a long name of up to 20, its CPU blocks and RAM blocks | the effect-module library and each module's cost | documented |
| P17 | `52` request algorithm link table | — | reply `53` for the current algorithm | documented |
| P18 | `53` algorithm link table | algorithm (`7F` = busy, ask again), module count, modules in the first S-DISC, a reserved byte, then per module its ID, inputs, outputs and each input's source module and output | how the current algorithm is wired | documented |
| P19 | `54` key scan code | key code (K1–K14) | **presses a front-panel key** | documented |
| P20 | `55` hold key scan code | key code, time in 0.1 s | **holds a key** for that time; reply `56` | documented |
| P21 | `56` key accepted | the key code, or `00` if it was not valid | sent by the unit | documented |
| P22 | `58` request parameter info | — | reply `59` for the parameter on screen | documented |
| P23 | `59` parameter info | screen kind (`00` parameter, `01` program, `02` algorithm, `03` algorithm edit and other menus), the value shown, its maximum, then the parameter's long name, short name and value text, each ended by `00` | **reads what the screen is showing**, as data rather than the raw display | documented |
| P24 | `63` set parameter value | a value (N4) | sets the parameter on screen, as a linked controller would: the Store LED does not change | documented |
| P25 | `60` return to program screen | — | leaves an algorithm or parameter screen for the program title | documented |
| P26 | `62` request error/status flag | — | reply `61`: a system error group (algorithm edit, link, store, program dump, system dump, algorithm receive, other) and a message number in it, plus two flags for DigiTech's own use; also sent unasked when an error occurs | documented |
| P27 | `17`, `18` request and set a parameter by module and position | — | documented for GSP-2101 3.xx software only, not the TSR-24 | documented |

The configuration block that P2 points to holds the byte counts of the factory and user algorithms, the software
version, and the physical addresses of the factory and user program and algorithm tables and their indexes
(documented). DigiTech's document disagrees with itself on algorithm numbering: P13 counts 1–64 as user and 65–128
as factory, P18 the other way round (documented as a conflict).

### Key scan codes (TSR-24 column)

| ID | Key | Code | Tag |
|---|---|---|---|
| K1 | Program up, Program down | `01`, `02` | documented |
| K2 | Compare | `03` | documented |
| K3 | Store | `04` | documented |
| K4 | Parameter up, down | `05`, `06` | documented |
| K5 | Parameter left, right | `07`, `08` | documented |
| K6 | Access 1–4 | `11`–`14` | documented |
| K7 | Previous, next FX module | `15`, `16` | documented |
| K8 | Reverb, Delay, Chorus, Flange, Pitch, Sample | `21`, `22`, `23`, `24`, `25`, `26` | documented |
| K9 | Mod, Mix, More | `27`, `28`, `29` | documented |
| K10 | EQ | `33` | documented |
| K11 | Add, Delete, Enter | `41`, `42`, `43` | documented |
| K12 | Test, Link, Save | `45`, `46`, `48` | documented |
| K13 | Name, MIDI, Utility | `51`, `52`, `53` | documented; DigiTech's table labels `52` and `53` with both names, so which is which on the TSR-24 is not confirmed |
| K14 | Bypass | `54` | documented |

Which panel keys are "left" and "right" (the manual's PREV and NEXT) and the FX module keys (`<` and `>`) is
inferred from the names.

## Where the unit differs from the documents

Nothing was tried on a unit. The manual's specification page lists 256 factory programs and 20 factory algorithms,
while the unit itself is reported to hold 240 programs in one bank (1–128 user, 129–240 factory) and 24 factory
algorithms, 32 with the PPC-200 (reported: [tube-tester.com](https://www.tube-tester.com/sites/tsr24/tsr24-main.htm),
[Sound On Sound, Oct 1995](https://www.soundonsound.com/reviews/digitech-tsr24s)).
