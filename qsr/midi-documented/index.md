# Alesis QSR: documented MIDI implementation

What Alesis documents, restated in our own words. Nothing was tried on a unit.

## Sources

Alesis, QSR reference manual: connections, Global mode, MIDI transfer and storage, the MIDI implementation chart (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)). The manual names but does not
contain Alesis's QS SysEx specification; the specification itself (3 February 1997, in an archive of Alesis documents:
[Alesis QS SysEx specification](https://github.com/jzemeocala/Alesis-Archive-Project/blob/HEAD/synthzoneftp-dump/QS8/Alesis-QS678R.txt)) is read here, and the opcodes below follow it, as
[jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control) does. Details in [sources.md](https://wiki.jamtronix.com/qsr/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Frame | `F0 00 00 0E 0E op …  F7`: Alesis's ID `00 00 0E`, the QS family byte `0E`, an opcode | documented; the 1.02 code's templates agree (code) |
| N2 | Device number | none in the frame | reported |
| N3 | Data | seven data bytes travel as eight MIDI bytes (laid out in the specification's table); a program is 350 bytes sent as 400, a Flash block of 1024 bytes as 1171; only the Flash write (`12`) carries a checksum | documented |
| N4 | Port | MIDI or the SERIAL PORT, chosen on Global page 11; not both at once | documented |
| N5 | Identity | answers a Universal Device Inquiry (`F0 7E 7F 06 01 F7`) with `F0 7E 7F 06 02 00 00 0E`, family `0E 00`, member low byte first (QSR `06 00`; QS6 `03`, QS8 `04`, QS7 `05`) and four ASCII version digits; the 1.02 code holds the reply's first ten bytes at `0xE473` and fills in the rest | documented; code |

## Messages

### QS SysEx

| ID | Opcode | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `00`, `01` | user program dump; request one by number | QS spec | documented |
| X2 | `02`, `03` | edit-buffer program dump; request | QS spec | documented |
| X3 | `04`, `05` | mix dump in the format before 2.00; request | QS spec | documented |
| X4 | `06`, `07` | user effects dump; request | QS spec | documented |
| X5 | `08`, `09` | edit-buffer effects dump; request | QS spec | documented |
| X6 | `0A`, `0B` | global data dump; request | QS spec | documented |
| X7 | `0C` | request all user data | QS spec | documented |
| X8 | `0D` | mode select: `00` Program, `01` Mix | QS spec | documented |
| X9 | `0E`, `0F` | mix dump in the 2.00 format; request | QS spec | documented |
| X10 | `10` | direct parameter edit: mode, function, sound, page and value packed in four bytes | QS spec | documented |
| X11 | `11` | erase a 128 KB sector of a Flash card (0–63) | QS spec | documented |
| X12 | `12` | write a 1024-byte block into a Flash card sector | QS spec | documented |
| X15 | `13` | request one 1024-byte block of a Flash card sector: the unit answers with a `12`, or a `15` if there is no card | QS spec | documented |
| X13 | `14`, `15` | acknowledge or refuse a Flash operation, with a reason: no Flash card, write-protected, erase failed, checksum, block not erased | QS spec | documented |
| X14 | GM on | the Universal General MIDI message turns GM mode on and selects Mix 00 of Preset bank 4 | Global page 3 | documented |

### Panel functions that send SysEx

| ID | Function | What it moves | Tag |
|---|---|---|---|
| T1 | Store page: send all to MIDI | every user program and mix | documented |
| T2 | Store pages: send a program, send a mix | one, to a chosen number | documented |
| T3 | Sound Bridge (computer) | samples and programs to a Flash card in the QSR, over MIDI or the serial port | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, off | 0–127, with velocity | chart | documented |
| C2 | Control change | 0–120 recognised; four assignable controllers A–D and two pedals by Global pages 4–9 | chart, Global | documented |
| C3 | Program change | received and sent by choice (Global page 10); bank select by CC 0 and CC 32 | chart, Global | documented; CC 32 value reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
| C4 | Pitch bend, aftertouch | received | chart | documented |
| C5 | Clock, song position | neither sent nor received | chart | documented |
| C6 | Local off, reset | taken as all notes off | chart | documented |

## Where the unit differs from the documents

| ID | Difference | Tag |
|---|---|---|
| W1 | Only the user bank's programs and mixes can be dumped by request; preset banks give no reply | reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
