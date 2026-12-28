# Roland D-110: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

Roland, D-110 owner's manual (1988): data transfer, system settings, the Roland exclusive frame and the D-110's
implementation tables ([roland.com](https://static.roland.com/assets/media/pdf/D-110_OM.pdf)); Roland's D-110 service
notes, June 1988, for the version changes ([soundprogramming.net](https://soundprogramming.net/synthesizers/roland/roland-d-110/)).
Details in [sources.md](https://wiki.jamtronix.com/d-110/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Frame | `F0 41 dev 16 cmd …  F7`: Roland's ID `41`, the device ID, model ID `16` (the LA family's), a command byte | documented |
| N2 | Device ID | the Exclusive Unit Number set on the System page; sender and receiver must match | documented |
| N3 | Address | three bytes, most significant first; sizes are three bytes too | documented |
| N4 | Checksum | the low seven bits of address, size or data plus the checksum make zero | documented |
| N5 | Length | one data-set message carries at most 256 data bytes; longer data is sent in pieces | documented |
| N6 | Parts | parts 1–8 and the rhythm part each have their own receive channel; a control channel takes patch changes | documented |

## Messages

### Roland exclusive commands

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `11` RQ1 | one-way request: address and size; answered with DT1 | Roland exclusive | documented |
| X2 | `12` DT1 | one-way data set: address and data | Roland exclusive | documented |
| X3 | `40` WSD | handshake: want to send, address and size | Roland exclusive | documented |
| X4 | `41` RQD | handshake: request data | Roland exclusive | documented |
| X5 | `42` DAT | handshake: data set | Roland exclusive | documented |
| X6 | `43` ACK | handshake: acknowledge | Roland exclusive | documented |
| X7 | `45` EOD | handshake: end of data | Roland exclusive | documented |
| X8 | `4E` ERR | handshake: communication error | Roland exclusive | documented |
| X9 | `4F` RJC | handshake: reject, which ends the exchange | Roland exclusive | documented |

### Panel functions that send SysEx

| ID | Function | What it moves | Tag |
|---|---|---|---|
| T1 | Dump One Way | Sound (tones and timbres), Rhythm Setup or All, to another D-110, without a reply | documented |
| T2 | Dump Handshake | the same, with the receiver acknowledging each block | documented |
| T3 | ENTER in an edit page | sends the value being edited as one DT1, for recording in a sequencer | documented |
| T4 | Receiving | DT1 and handshake data are loaded when the unit numbers match; Memory Protect, on at power-up, blocks writes to the patch, timbre and tone memories | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, off | per part, on its channel; notes outside 12–108 fold back an octave | implementation | documented |
| C2 | Program change | on a part's channel, selects its timbre; on the control channel, a patch | implementation | documented |
| C3 | Control change | modulation, volume, pan, expression, hold, data entry with RPN | implementation | documented |
| C4 | Pitch bend | per part, with the timbre's bender range | implementation | documented |
| C5 | Overflow Assign | notes a part cannot play are sent on to MIDI OUT for a second unit; with two parts on one channel the notes are also echoed | System page | documented |
| C6 | Real time | active sensing is followed; the D-110 has no sequencer and ignores clock | implementation | documented; clock ignored reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |

## Where the unit differs from the documents

| ID | Difference | Tag |
|---|---|---|
| W1 | Before 1.06, handshake dumps could lock the unit, the last 64 bytes of patch memory were not sent, rhythm keys above 88 could not be read or written, and an EOD got no ACK | documented (service notes) |
| W2 | 1.10's control-change table handles 1, 6, 7, 10, 11, 64, 98–101, 121, 123 and 124–127; everything else is ignored | reported ([yuyoi/D110-rosetta-OS-v11](https://github.com/yuyoi/D110-rosetta-OS-v11/blob/main/IC19_MAP.md)) |
