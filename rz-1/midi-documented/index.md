# Casio RZ-1: documented MIDI implementation

What Casio documents, restated in our own words. Nothing was tried on a unit; the program was read off line.

## Sources

Casio, RZ-1 owner's manual, chapter 6 (MIDI), the specifications and the MIDI implementation chart on its last page, in a typeset copy of the English manual
([manuals.fdiskc.com](https://manuals.fdiskc.com/flat/Casio%20RZ-1%20owners%20Manualpdf.pdf)). The service manual
([ManualsLib](https://www.manualslib.com/manual/984885/Casio-Rz-1.html)) was not read. Details in [sources.md](https://wiki.jamtronix.com/rz-1/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Mode | mode 3 (omni off, poly), fixed | documented |
| N2 | Channel | one channel, 1–16, for sending and receiving; MIDI CH key, in pattern or song play | documented |
| N3 | Note switch | NOTE ENA or DIS on the same page: with DIS no notes are sent or received | documented |
| N4 | Clock | MIDI CLOCK key: INT or EXT; internal at power-on | documented |
| N5 | SysEx | the MIDI implementation chart marks System Exclusive as sent and recognised, but the manual gives no message, header or format; the chart's remark in that row, GLIDE ON/OFF, fits no RZ-1 function | documented; that the remark was carried over from another chart inferred |

## Messages

### Channel and system messages

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| D1 | Note on | out: notes 36–62; in: 35–64 | out with velocity 48 (mute), 64 (normal) or 112 (accent); in, 1–48 play muted, 49–96 normal, 97–127 accented (three steps) | documented |
| D2 | Note off | out and in | | documented |
| D3 | Clock | out and in | in with CLOCK=EXT | documented |
| D4 | Start/Stop, Continue Start | out and in | | documented |
| D5 | Song select | out and in | | documented |
| D6 | Program change, control change, pitch bend, song position | — | not listed | documented (not listed) |
| D7 | System exclusive | out and in | marked in the chart, not described | documented |

### Note numbers

The owner's manual's table, as printed (its column headings are discussed below):

| ID | Sound | Printed "transmit" | Printed "receive" | Tag |
|---|---|---|---|---|
| T1 | BD | 35, 36 | 36 | documented |
| T2 | RIM | 37 | 37 | documented |
| T3 | SD | 38, 40 | 38 | documented |
| T4 | CLAPS | 39 | 39 | documented |
| T5 | TOM 1, 2, 3 | 41, 43; 45, 47; 48, 50 | 41; 45; 48 | documented |
| T6 | CLOSED HH, OPEN HH | 42, 44; 46 | 42; 46 | documented |
| T7 | CRASH, RIDE, COWBELL | 49; 51; 56 | 49; 51; 56 | documented |
| T8 | SAMPLE 1–4 | 52, 53; 55, 57; 59, 60; 62, 64 | 52; 55; 59; 62 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The summary table gives the transmit range as 36–62 and the receive range as 35–64; the
single notes in the "receive" column of the note table span 36–62, and the pairs in its "transmit" column span 35–64.
So the note table's headings are very probably swapped: the unit would send one note per sound and accept either of
two (inferred).

From our read of the program (code):

| ID | Message | What the program does | Tag |
|---|---|---|---|
| W1 | Clock, Start, Continue, Stop (`F8`, `FA`, `FB`, `FC`) | handled by the MIDI input routine at `6E03`, as D3 and D4 document | code |
| W2 | System exclusive | the same routine frames SysEx from `F0` to `F7`; the byte run `44 01 00`, the start of the reported header and Casio's ID as in its other SysEx ([FZ-10M V1](https://wiki.jamtronix.com/fz-10m/midi-documented/index.md#V1)), appears in the program at `5211` and `70DF`; the dump itself is in [midi-undocumented.md](https://wiki.jamtronix.com/rz-1/midi-undocumented/index.md) | code |
