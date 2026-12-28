# Roland TR-626 and TR-505: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

TR-626: the MIDI implementation (version 1.0, 24 Jul 1987) and chart (23 Jul 1987) in the
[TR-626 service notes, Sep 1987](https://www.polynominal.com/roland-tr626/roland-tr626-service-manual.pdf), pages 15–16;
the MIDI chapter and Roland's generic exclusive-message pages of the
[TR-626 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-626_OM.pdf). TR-505: the implementation and chart
(June 1986) in the [TR-505 service notes](https://www.polynominal.com/roland-tr505/roland-tr505-service-manual.pdf), pages
19–20, and the MIDI chapter of the [TR-505 owner's manual](https://cdn.roland.com/assets/media/pdf/TR-505_OM.pdf). The
scans have no text layer; they were read by OCR and checked against the page images. Details in [sources.md](https://wiki.jamtronix.com/tr-626/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Receive channel | one basic channel, 1–16, kept in memory; omni on or off (mode 1 or mode 3) | documented |
| N2 | Transmit channel | set per voice, 1–16; Roland sets every voice to channel 10 | documented |
| N3 | Note numbers | one per voice, 25–99, shared by MIDI In and Out; set on the MIDI pages (`nbr`) | documented |
| N4 | Mode on transmit | mode 3 (omni off) | documented |
| N5 | SysEx (TR-626) | Roland format: `F0 41 dev 1D cmd …`; `dev` = basic channel minus 1 (`00`–`0F`); model ID `1D`; one-way only, command DT1 (`12`); Roland checksum (address and data bytes plus the checksum sum to 0 in seven bits) | documented |
| N6 | SysEx (TR-505) | none in the implementation | documented |
| N7 | Where the settings apply | the MIDI settings are kept through power-off and are the same for every memory bank (TR-626) | documented |

## Messages

### Transmitted

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Note on `9n kk vv`, and the off as note on with velocity 0 (TR-626) | for each voice played, on its own channel. Velocity comes from the step's accent: -3 → 18 (`12`), -2 → 25, -1 → 35, 0 → 48 (`30`), +1 → 66, +2 → 91, +3 → 127 (`7F`) | TR-626 notes p.15 | documented |
| T2 | Note on (TR-505) | the velocity follows the step's accent level: none 48, then 64, 80, 96, 112 and 127 for levels 1–5; the off is sent as note on with velocity 0 | TR-505 notes p.19 | documented |
| T3 | Song Position Pointer `F2` | sent when MEASURE FORWARD or BACK is pressed or a bar number is entered; on the TR-626 only with the later CPU program ([boot-and-firmware.md](https://wiki.jamtronix.com/tr-626/boot-and-firmware/index.md#firmware-images)) | both service notes | documented |
| T4 | Song Select `F3 00`–`F3 05` | sent when a track 1–6 is chosen | both service notes | documented |
| T5 | Clock `F8` | sent all the time, playing or not, when not in MIDI sync (TR-626) | TR-626 notes p.15 | documented |
| T6 | Start `FA`, Continue `FB`, Stop `FC` | START, CONTINUE START and stopping | both service notes | documented |
| T7 | Soft thru | in MIDI sync, received real-time messages are sent on | both service notes | documented |
| T8 | Data set DT1 (TR-626) | the whole of bank 1, when sent from the `Esc t` page | TR-626 notes p.16; owner's manual p.91–93 | documented |

### Received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Note on `9n kk vv` | on the basic channel: plays the voice with that note number; the velocity sets its loudness, over the internal level | both service notes | documented |
| R2 | Note off | not used to stop a voice | both charts | documented |
| R3 | Omni off `Bn 7C 00`, omni on `Bn 7D 00` | switch omni | both service notes | documented |
| R4 | Song Position Pointer, Song Select | only when stopped in Track Play; song select 0–5 picks track 1–6, whatever bank is chosen; 6–127 ignored | both service notes | documented |
| R5 | Clock, Start, Continue, Stop | only in MIDI sync | both service notes | documented |
| R6 | Data set DT1 (TR-626) | stored when the unit is waiting on the `Esc r` page | TR-626 notes p.16; owner's manual | documented |
| R7 | Program change, control change, pitch bend, aftertouch | not recognised | both charts | documented |

### SysEx data set (TR-626)

| ID | Byte(s) | Meaning | Tag |
|---|---|---|---|
| X1 | `F0` | start | documented |
| X2 | `41` | Roland | documented |
| X3 | `0n` | device ID: the basic channel, minus 1 | documented |
| X4 | `1D` | model ID, TR-626 | documented |
| X5 | `12` | DT1, data set | documented |
| X6 | `aa bb` | address, two seven-bit bytes, MSB first | documented |
| X7 | `dd …` | data, `00`–`7F` | documented |
| X8 | `ss` | checksum: `aa + bb + dd… + ss` = 0 (mod 128) | documented |
| X9 | `F7` | end | documented |

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | `00 20` | first data address | documented |
| A2 | `2D 10` | last data address | documented |
| A3 | between | bank 1's patterns, tracks and each voice's level and pitch; the layout within is not given | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Two points from comparing the documents:

| ID | Point | Tag |
|---|---|---|
| D1 | Roland's generic pages in the owner's manual also describe a request (RQ1, `11`) and handshake transfers; the TR-626's own implementation lists only the one-way data set, so the unit is not documented to answer a request | documented |
| D2 | The TR-626 receiver must be set to receive by hand first; whether a data set arriving outside the `Esc r` page is stored is not stated | documented |
