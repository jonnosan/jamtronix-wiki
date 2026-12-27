# Roland S-550 and S-330: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Date | Where |
|---|---|---|---|
| R1 | S-550 owner's manual, version 1.1: MIDI implementation and chart | implementation 1 Sep 1987, chart 9 Sep 1987 | [Roland](https://cdn.roland.com/assets/media/pdf/S-550_OM.pdf) |
| R2 | S-330 owner's manual: MIDI implementation and chart, version 1.00 | 12 Jun 1988 | [Roland](https://cdn.roland.com/assets/media/pdf/S-330_OM.pdf) |

Both are scans; the values below were read from them and should be checked against the page before a script depends
on them. Details in [sources.md](https://wiki.jamtronix.com/s-550/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `41` (Roland) | documented |
| N2 | Model ID | `1E`, the same for the S-550 and S-330 | documented (R2 says so) |
| N3 | Device ID | `00`–`0F`, shown on the panel as 1–16, set in MIDI mode | documented |
| N4 | Exclusive switch | SysEx is sent and received only when the System Exclusive switch is on; off, it is ignored | documented |
| N5 | Address and size | 4 bytes each, 7 bits a byte; the lowest bit of the address and of the size must be 0 | documented |
| N6 | Data | each 8-bit value sent as two bytes, high nibble then low nibble (`0000aaaa 0000bbbb`); the number of data bytes must be even | documented |
| N7 | Checksum | address, size (or data) and checksum sum to a multiple of 128 | documented |
| N8 | One message's data | at most 256 bytes; one-way messages at least 20 ms apart | documented |

## Messages

### Channel messages

| ID | Message | Direction | Meaning | Tag |
|---|---|---|---|---|
| C1 | Note on, off | in | notes 12–120; up to eight receive channels, one per part (Multi mode); note-off velocity ignored | documented |
| C2 | CC 1, 7, 64 | in | modulation, volume, hold; each with its own receive switch | documented |
| C3 | RPN 0 (CC 100, 101, 6, 38) | in | bend range; the data-entry LSB is ignored | documented |
| C4 | Program change | in | selects a patch; which patch each number calls is set freely | documented |
| C5 | Channel aftertouch, pitch bend | in | each with its own receive switch | documented |
| C6 | Mode messages (`7B`–`7F`) | in | All notes off only; the unit stays in mode 3 (omni off, poly) | documented |
| C7 | Anything | out | the units send only SysEx; MIDI OUT does not echo notes | documented (the charts) |
| C8 | Clock, song position, start, stop | — | not recognised | documented (the charts) |

### SysEx: one-way

| ID | Message | Meaning | Tag |
|---|---|---|---|
| X1 | `F0 41 dd 1E 11 aa aa aa aa ss ss ss ss cs F7` | Request data (RQ1). Answered with DT1 only when address and size match a block; otherwise nothing. The units never send RQ1 | documented |
| X2 | `F0 41 dd 1E 12 aa aa aa aa <data> cs F7` | Data set (DT1). Stored if the address is valid; sent when the unit answers RQ1, and **also when a tone parameter is edited on the unit itself** | documented |

### SysEx: handshake

| ID | Message | Meaning | Tag |
|---|---|---|---|
| X3 | `F0 41 dd 1E 40 aa aa aa aa ss ss ss ss cs F7` | Want to send (WSD): answered with ACK if valid, RJC if not. Not sent by the units | documented |
| X4 | `F0 41 dd 1E 41 aa aa aa aa ss ss ss ss cs F7` | Request data (RQD): answered with DAT packets, or RJC. Not sent by the units | documented |
| X5 | `F0 41 dd 1E 42 aa aa aa aa <data> cs F7` | Data set (DAT) | documented |
| X6 | `F0 41 dd 1E 43 F7` | Acknowledge (ACK) | documented |
| X7 | `F0 41 dd 1E 45 F7` | End of data (EOD) | documented |
| X8 | `F0 41 dd 1E 4E F7` | Communication error (ERR): sent by the unit on a checksum error; on receiving one it rejects and stops | documented |
| X9 | `F0 41 dd 1E 4F F7` | Rejection (RJC): sent on ERR, on a DAT whose address does not follow the last, or when ENTER is pressed during a transfer | documented |

### Address map

Addresses as the four 7-bit bytes. Read from the scans of R1 and R2; the block order is certain, a value marked with
a question mark is not.

| ID | Address | S-550 | S-330 | Tag |
|---|---|---|---|---|
| A1 | `00 00 00 00` | patch parameters, 32 patches | patch parameters, 16 patches | documented |
| A2 | `00 01 00 00` | function parameters: master tune, voice mode, the eight multi channels and patches, disk label, output mode | the same | documented |
| A3 | `00 02 00 00` | MIDI parameters: receive channels and switches, SysEx switch, device ID, the program-change table | the same | documented |
| A4 | `00 03 00 00` | tone parameters, 64 tones | tone parameters, 32 tones | documented |
| A5 | `01 00 00 00` | wave bank A, 18 segments | wave bank A, 18 segments | documented |
| A6 | `01 20 00 00` | wave bank B | wave bank B | documented |
| A7 | `01 40 00 00`, `01 60 00 00`? | wave banks C and D | — (the S-330 has two banks) | documented; the D address inferred from the spacing |

A tone record holds its name, output, source tone and original/sub-tone flag, sampling rate (30 or 15 kHz), original
key, wave bank, segment start and length, start, end and loop points, loop mode, then LFO, TVF and TVA settings and
an 8-stage envelope for each (documented). The same records sit on the disk, so the field tables in
[s550util's rs12.h](https://github.com/giulioz/s550util/blob/master/rs12.h) serve both
([file-formats.md](https://wiki.jamtronix.com/s-550/file-formats/index.md)).

## Where the unit differs from the documents

Nothing was tried on a unit. The supplemental notes say the S-550 predates the MIDI sample dump standard and does
not implement it (documented: [Roland's supplemental notes](https://cdn.roland.com/assets/media/pdf/S330_550Basics.pdf)),
so samples travel only as raw wave-bank DT1/DAT data. [PCtoS550](http://www.hitsquad.com/smm/programs/PCtoS550/), a
Windows tool no longer offered, turned WAV files into such dumps (reported).
