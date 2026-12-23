# Roland TR-707: documented MIDI implementation

What Roland documents, restated in our own words. Rows say where the code differs. Addresses are for MAME's dump
(see [README.md](https://wiki.jamtronix.com/tr-707/index.md)); nothing here has been tried on a unit.

## Sources

- **TR-707 Owner's Manual**: MIDI operation and note tables p.42-46, the MIDI chart p.50, quick reference p.53, the
  MIDI implementation and bulk-dump handshake p.55-56. The scan of the implementation pages is hard to read.
- **TR-727 Owner's Manual**: chart p.49, implementation p.50-51. The same protocol, and the legible copy.
- **TR-707/727 Service Notes** (1st edition, July 1985): MIDI implementation p.17 (a poor scan).

Details and links in [sources.md](https://wiki.jamtronix.com/tr-707/sources/index.md).

## Conventions

| ID | Item | What the documents say | Tag |
|---|---|---|---|
| C1 | Channel | one channel for send and receive, 1-16, kept through power-off. The factory value, 10, is not in the documents: it is what the memory check sets | documented; factory value code |
| C2 | OMNI | on or off from the panel, and by CC 7C (off) / 7D (on) | documented |
| C3 | Mode gate | notes, Song Select and Song Position act only in Track Play | documented |
| C4 | Tape | all MIDI is ignored while a tape operation runs | documented |
| C5 | SysEx header | `F0 41 <op>`: Roland's maker ID and an operation byte, with **no device or model byte** | documented |
| C6 | Bulk data | each RAM byte sent as two 7-bit bytes, a checksum per block (details from the code in [file-formats.md](https://wiki.jamtronix.com/tr-707/file-formats/index.md)) | documented; details code |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note On, receive | plays a voice; velocity sets the level; notes 35-98, user-assignable map (factory map below) | owner's manual p.42-45, p.55 | documented |
| M2 | Note Off, receive | ignored | chart | documented |
| M3 | Note On, transmit | in transmit-notes mode the pattern goes out as notes from one of two fixed tables (A, B); the internal voices are silent meanwhile | p.44-46 | documented |
| M4 | Note Off, transmit | sent as Note On with velocity 0 | p.55 | documented |
| M5 | Velocity, transmit | stated as 40-124 | chart | documented |
| M6 | CC 7C 00 / 7D 00 | OMNI off / on | p.55 | documented |

### Transmit note tables

Order of the 15 sounds: BD1 SD1 LT MT HT CH RS HCP BD2 SD2 OH CB TAMB CRASH RIDE.

| ID | Table | Notes | Tag |
|---|---|---|---|
| N1 | Setting A | 35 38 41 45 48 42 37 39 36 40 46 56 54 49 51 | documented (owner's manual p.46); the image's tables at `$FFA4` / `$FFB3` match (code) |
| N2 | Setting B | 36 38 40 41 42 47 43 45 37 39 48 44 46 49 50 | as N1 |

### Factory receive map

| ID | Notes | Sound | Tag |
|---|---|---|---|
| R1 | 35 / 36 | BD1 / BD2 | documented; code (table `$FF6C`) |
| R2 | 37 / 39 | rim shot / hand clap | as R1 |
| R3 | 38 / 40 | SD1 / SD2 | as R1 |
| R4 | 41 and 43 / 45 and 47 / 48 and 50 | low / mid / high tom | as R1 |
| R5 | 42 / 44 | closed hat (main keys 12 and 13: the same sound) | as R1 |
| R6 | 46 | open hat | as R1 |
| R7 | 49 / 51 | crash / ride | as R1 |
| R8 | 54 / 56 | tambourine / cowbell | as R1 |
| R9 | 52, 53, 55, 57-98 | nothing | as R1 |

The TR-727 v1.0 uses notes 60-74 for its factory map and transmit Setting A (code).

### System messages

| ID | Message | Function | Tag |
|---|---|---|---|
| Y1 | F8 / FA / FB / FC | sent as master; received only in MIDI sync mode | documented |
| Y2 | FE, FF | marked as sent, with a footnote limiting that to when they arrive in MIDI sync mode | documented |
| Y3 | F2 Song Position | sent and received, stopped, in Track Play | documented |
| Y4 | F3 Song Select | sent and received, stopped, in Track Play; 0-3 = tracks I-IV | documented |

### SysEx: the bulk-dump handshake

An early Roland handshake dump of the pattern and track memory.

| ID | Message | Bytes | Function | Tag |
|---|---|---|---|---|
| X1 | WSF, want to send | `F0 41 50 F7` | the sender offers a dump | documented |
| X2 | RQF, request | `F0 41 51 F7` | asks the unit to dump | documented |
| X3 | DAT, data | `F0 41 52 …` | one block of data | documented |
| X4 | ACK | `F0 41 53 F7` | block received, send the next | documented |
| X5 | CNT | `F0 41 54 F7` | ready to receive | documented |
| X6 | EOF | `F0 41 55 F7` | end of the dump | documented |
| X7 | ERR | `F0 41 71 F7` | checksum error, resend the block | documented |
| X8 | RJC, reject | `F0 41 70 F7` | the request is refused | documented |

## Where the unit differs from the documents

All read from the code; none tried on a unit.

| ID | Point | Documents | Code | Tag |
|---|---|---|---|---|
| D1 | DAT opcode in the receive table | the receive table prints `F0 41 42` (both owner's manuals) | the code compares the DAT opcode with `$52` and accepts no `$42` anywhere: the table is a misprint; the handshake section's `52` is right (`$E50C`) | code |
| D2 | Top transmitted velocity | 40-124 | 2 × the accent code: 40 unaccented, up to 70 weak, up to 112 strong, +6 on a flam's second hit (at most 118). 124 cannot be reached in any of the three builds (`$E1BC-$E200`, tables `$FF1E` / `$FF2E`) | code |
| D3 | Where OMNI and note assignment are set | the manual contradicts itself: Track Write on p.43 and p.45, Track Play on p.44 and in the operation table on p.53 | the MIDI settings page (SHIFT + MIDI CH) opens **only from Track Play, stopped**; the running loop ignores it (`$C2B4-$C2F0`, `$D210-$D2FE`) | code |
| D4 | Re-assigning a note | the old assignment is dropped and the new one made in one step | assigning a note that is already assigned **clears** it; a second press assigns it to the held key (`$D2B6-$D2EA`) | code |
| D5 | CC 7C / 7D with OMNI on | not stated | acted on **only on the basic channel**, even with OMNI on, only in Track Play, and only with value 0; the result is stored in battery RAM (`$ED82-$ED98`, `$EAB6-$EAE6`) | code |
| D6 | Note-on outside Track Play | not received | not parsed; and while not in Track Play the parser discards only one ring byte per 2.8 ms pass, slower than MIDI fills the 32-byte ring (no overflow check), so a dense stream wraps it and stale bytes can be parsed on return to Track Play (`$EA52`, `$EDA6`) | code; consequence inferred |
| D7 | Song Position | per the chart | stopped, Track Play: measure = SPP / 16 + 1 (clamped); the remainder × 6 clocks is walked through the steps, so SPP is honoured **below bar resolution** (it assumes 16 SPP beats per bar) (`$E11A-$E17F`) | code |
| D8 | Song Select 4-127 | not stated | ignored (`$E3EE`, `$E0FB`) | code |
| D9 | F8 out | sent as master | one per 24 ppqn tempo cycle, **not gated by running**: clock goes out while stopped whenever the oscillator runs; not sent in MIDI sync (`$E754`) | code; free-running inferred |
| D10 | Real-time in, MIDI sync | received | F8 FA FB FC acted on; every byte `F8`-`FF` **except FE** is also echoed to MIDI OUT (F9, FD, FF included). Outside MIDI sync all real-time bytes are dropped (`$EDDE-$EDE5`) | code |
| D11 | Bulk dump contents | the pattern and track memory | 15 blocks of 256 bytes, `$2000-$2EFF`; the MIDI channel, OMNI and note map are **not** in it | code |
| D12 | Pitch bend, aftertouch, program change | not received | pitch bend dropped at the interrupt on every channel; the rest skipped to the next status byte | code |
