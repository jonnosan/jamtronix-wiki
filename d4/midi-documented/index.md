# Alesis D4 and DM5: documented MIDI implementation

What Alesis documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI implementation in Alesis's [D4/DM5 Drum Modules Service Manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=23)
V1.00 (dated 3 Apr 1992 for D4 1.04 and 22 Sep 1995 for DM5 1.01, DM5 differences marked), its D4 software history,
and the [DM5 reference manual](https://www.alesis.com/rscdn/1580/documents/alesis_dm5_refmanual.pdf). Details in
[sources.md](https://wiki.jamtronix.com/d4/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 00 00 0E 06 cc qq … F7` on the D4, `F0 00 00 0E 13 cc qq … F7` on the DM5: Alesis, the model byte, a channel byte, the opcode | documented |
| N2 | Channel byte `cc` | the unit sends its own MIDI channel (0–15); a sender may use `7F` to reach any unit; a unit set to Omni takes every SysEx | documented |
| N3 | Opcode `qq` | bit 6 set = a request for the structure named by the low six bits, followed at once by `F7`; bit 6 clear = a dump of that structure | documented |
| N4 | Checksum | most dumps end with one byte before `F7`: the sum of every data byte after the opcode, modulo 128 | documented |
| N5 | Packing | none: one 7-bit value per byte, bit fields as in [file-formats.md](https://wiki.jamtronix.com/d4/file-formats/index.md) | documented |
| N6 | Pacing | when sending more than one drumset, pause at least 250 ms every 256 bytes, or the receive buffer can overflow | documented |
| N7 | SysEx receive timeout | 250 ms from 1.04 on, 80 ms before; an unfinished message after that is dropped | documented |
| N8 | Real-time bytes inside SysEx | ignored from 1.02 on; 1.01 dropped the message with SYSEX DATA ERROR | documented |

## Messages

### SysEx opcodes

| ID | Opcode | Length (bytes, in all) | Function | Tag |
|---|---|---|---|---|
| X1 | `00` | 11 | System Info: the system byte, the MIDI channel, the current drumset (0–20); no checksum. Requesting it (`40`) returns only this message from 1.02 on (1.01 sent the whole memory) | documented |
| X2 | `01` | 343 | the edit buffer's drumset, with checksum | documented |
| X3 | `02` | 33 | the old trigger setup (gains and types), 1.01 only; later versions ignore its types | documented |
| X4 | `03` | 137 | the program change table, with checksum | documented |
| X5 | `04` | 40 | **Display Message**: 32 ASCII characters shown on the LCD for about five seconds, then the previous display returns; no checksum. Broken in 1.01, working from 1.02 | documented |
| X6 | `05` | 69 | the trigger setup from 1.02 on (gain, velocity curve, crosstalk, noise floor, decay for each of 12 triggers), with checksum; the DM5 sends and takes the D4's | documented |
| X7 | `06`–`1F` | — | reserved, unused | documented |
| X8 | `20`–`34` | 343 each | one stored drumset, 0–20: same layout as `01`. **Received, it is stored at once over that slot**; the edit buffer is not touched | documented |
| X9 | `35`–`3F` | — | reserved, unused | documented |
| X10 | `40`–`7F` | 8 | a request for opcode `00`–`3F` | documented |
| X11 | System (All) | 25 messages | the front-panel full dump: program table, trigger setup, edit buffer, the 21 drumsets from 0, then System Info | documented |

### Universal

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 7E cc 06 01 F7` | Identity Request; `cc` is the unit's channel, or `7F` for any; ignored channel when Omni is on | documented |
| U2 | `F0 7E cc 06 02 00 00 0E 06 00 00 00 vv vv rr rr F7` | the reply: family `06 00` (DM5: `13 00`), member `00 00` (given for the D4; the DM5's is not stated), software version and revision as two 7-bit pairs. **Also sent at power-on** | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Note On, `9n kk vv` | plays a note in a 61-note window above the drumset's root note; sent by the trigger inputs, velocity 0 is note off | service manual | documented |
| M2 | Program Change | selects a drumset through the 128-entry program table; enabled on MIDI page 3 | service manual | documented |
| M3 | CC 6, 96, 97 | Data Entry MSB, Increment, Decrement on the NRPN or RPN chosen; CC 38 is ignored; with CONTROLLERS on | service manual | documented |
| M4 | CC 98, 99 | NRPN LSB, MSB (the MSB is always 0); see X12 | service manual | documented |
| M5 | CC 100, 101 | RPN; `00 00` is pitch bend range, up to ±12 semitones | service manual | documented |
| M6 | CC 7 | volume | service manual | documented |
| M7 | Pitch bend | received, with CONTROLLERS on | service manual | documented |
| M8 | CC 121, 122, 124, 125 | reset controllers; local on/off; omni off, on | service manual | documented |
| M9 | Clock, Start/Stop, song position, active sensing | neither sent nor received | DM5 chart | documented |

With both NRPN bytes unsent, Data Entry, Increment and Decrement change whatever the cursor is on. Alesis advises
resending the NRPN LSB before each data message, as the user may move the cursor in between (documented).

### NRPN parameters

The value sent with CC 6 is the wanted setting × 127 ÷ the parameter's maximum (documented).

| ID | NRPN LSB | Parameters | Tag |
|---|---|---|---|
| X12 | `00`–`07` | trigger: select (0–11), velocity curve, note, gain, crosstalk, decay, noise floor; `07` ignored | documented |
| X13 | `08`–`0F` | the preview note: bank, sound, coarse and fine tune, volume, pan, output pair, assign group | documented |
| X14 | `10`–`17` | MIDI: root note, channel, Thru (off, on, overflow), program change on, controllers off (cannot turn them back on), program table source and destination; `17` ignored | documented |
| X15 | `18`–`1F` | note chase, quiet preview-note select, flange rate, footswitch mode, closed and held hat notes; `1E`, `1F` ignored | documented |
| X16 | `20`–`2D` | the drumset's 14 name characters (16–127) | documented |
| X17 | `2E`, `2F` | store destination (0–20); **store the drumset**. On the DM5, setting `2F` acts as the STORE button | documented |
| X18 | `30`–`32` | recall one Alesis (factory) drumset: source, destination; **recall all factory drumsets** (on the DM5, set it and then press STORE or set `2F`) | documented |
| X19 | `33`–`7F` | ignored | documented |

When an NRPN number is set up, the display and cursor move to that parameter as though it had been chosen on the panel,
if it has a display (documented).

## Where the unit differs from the documents

Nothing was tried on a unit. The software history itself records behaviour that changed between D4 versions
(documented): `04` and `40` as in X1 and X5, the trigger dump as in X3 and X6, the timeout and nested real-time bytes
as in N7 and N8.
