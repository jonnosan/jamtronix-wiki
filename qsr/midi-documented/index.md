# Alesis QSR: documented MIDI implementation

What Alesis documents, restated in our own words. Nothing was tried on a unit.

## Sources

Alesis, QSR reference manual: connections, Global mode, MIDI transfer and storage, the MIDI implementation chart (on
[soundprogramming.net](https://soundprogramming.net/synthesizers/alesis/alesis-qsr/)). The manual names but does not
contain Alesis's QS SysEx specification; the opcodes below are as implemented by
[jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control), which works from that specification
(reported). Details in [sources.md](https://wiki.jamtronix.com/qsr/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Frame | `F0 00 00 0E 0E op …  F7`: Alesis's ID `00 00 0E`, the QS family byte `0E`, an opcode | reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |
| N2 | Device number | none in the frame | reported |
| N3 | Data | packed seven bits to a MIDI byte; a Flash block of 1024 bytes travels as 1171 | reported |
| N4 | Port | MIDI or the SERIAL PORT, chosen on Global page 11; not both at once | documented |
| N5 | Identity | answers a Universal Identity Request: `F0 7E cc 06 02 00 00 0E`, family, member (`06` for the QSR; QS6 `03`, QS8 `04`, QS7 `05`) and four ASCII version digits | reported ([jbryan/claude-qsr-control](https://github.com/jbryan/claude-qsr-control)) |

## Messages

### QS SysEx

| ID | Opcode | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `00`, `01` | user program dump; request one by number | QS spec | reported |
| X2 | `02`, `03` | edit-buffer program dump; request | QS spec | reported |
| X3 | `04`, `05` | mix dump in the format before 2.00; request | QS spec | reported |
| X4 | `06`, `07` | user effects dump; request | QS spec | reported |
| X5 | `08`, `09` | edit-buffer effects dump; request | QS spec | reported |
| X6 | `0A`, `0B` | global data dump; request | QS spec | reported |
| X7 | `0C` | request all user data | QS spec | reported |
| X8 | `0D` | mode select: `00` Program, `01` Mix | QS spec | reported |
| X9 | `0E`, `0F` | mix dump in the 2.00 format; request | QS spec | reported |
| X10 | `10` | direct parameter edit: mode, function, sound, page and value packed in four bytes | QS spec | reported |
| X11 | `11` | erase a 128 KB sector of a Flash card (0–63) | QS spec | reported |
| X12 | `12` | write a 1024-byte block into a Flash card sector | QS spec | reported |
| X13 | `14`, `15` | acknowledge or refuse a Flash operation, with a reason: no Flash card, write-protected, erase failed, checksum, block not erased | QS spec | reported |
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
