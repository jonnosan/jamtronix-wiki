# Kurzweil K2000R, K2500R and K2600R: documented MIDI implementation

What Kurzweil documents in its manuals' System Exclusive chapter, restated in our own words. The K2600 Reference Guide and the K2000-series Musician's Guide give the same protocol. No unit was tried.

## Sources

| ID | Document | Where | Used for |
|---|---|---|---|
| R1 | K2600 Reference Guide, chapter 7 (System Exclusive Protocol) and chapter 8 | [Kurzweil, K26REF.zip](https://kurzweil.com/wp-content/uploads/2019/10/K26REF.zip) | message formats, object types, button codes, screen read |
| R2 | K2000 Series Musician's Guide (1999, K2vx edition), chapter 30 | [Kurzweil, K2KMAN.zip](https://kurzweil.com/wp-content/uploads/2019/10/K2KMAN.zip) | the same protocol on the K2000 family |

Details in [sources.md](https://wiki.jamtronix.com/k2000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 07 dd 78 mm …  F7`: Kurzweil `07`, device ID dd, product `78h`, message type mm | documented |
| V2 | Device ID | matches the SysEx ID parameter on the MIDI Receive page; with that set to 127 the unit answers any ID | documented |
| V3 | Object reference | type in two bytes, ID in two bytes | documented |
| V4 | Data form | 0 = nibblized, 1 = bit stream, chosen per request | documented |
| V5 | Sample dumps | MIDI Sample Dump Standard; its channel should match the SysEx ID, or the ID be set to 127 | documented (R1) |

## Messages

### Object messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `00` DUMP | send part of an object: type, ID, offset, size, form; answered by LOAD | R1, R2 | documented |
| X2 | `01` LOAD | write data into an existing object; answered by DACK or DNAK | R1, R2 | documented |
| X3 | `02` DACK, `03` DNAK | load accepted; refused, code 1 being edited, 2 checksum, 3 ID out of range, 4 no such object, 5 RAM full | R1, R2 | documented |
| X4 | `04` DIR, `05` INFO | ask for an object's size, RAM flag and name | R1, R2 | documented |
| X5 | `06` NEW | create an object (or a RAM copy of a ROM one); answered by INFO | R1, R2 | documented |
| X6 | `07` DEL | delete an object; a deleted RAM object may uncover a ROM one | R1, R2 | documented |
| X7 | `08` CHANGE | rename or move an object to a new ID, deleting whatever was there | R1, R2 | documented |
| X8 | `09` WRITE | delete, create and load a whole object in one message; sent by the unit for a front-panel dump or a READ | R1, R2 | documented |
| X9 | `0A` READ | ask for a WRITE of one object | R1, R2 | documented |

### Bank messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| B1 | `0B` READBANK | WRITE every object of a type (or all) in a bank (0–9, or 127 for all), RAM only or not; 50 ms between messages | R1 | documented |
| B2 | `0C` DIRBANK | INFO for each such object | R1 | documented |
| B3 | `0D` ENDOFBANK | sent after the last reply | R1 | documented |
| B4 | `0E` DELBANK | delete banks of RAM objects, without confirmation | R1 | documented |
| B5 | `0F` MOVEBANK | move RAM objects from one bank to another | R1 | documented |
| B6 | `10` LOADMACRO, `11` MACRODONE | load the macro now in memory; success or failure | R1, R2 | documented |

### Remote panel and screen

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | `14` PANEL | button events of three bytes each: `08` up, `09` down, `0A` repeat, `0D` alpha wheel (third byte − 64 = clicks), then the button number | R1, R2 | documented |
| P2 | `15` ALLTEXT | read the whole text screen: 320 characters, 8 rows of 40 | R1, R2 | documented |
| P3 | `16` PARAMVALUE, `17` PARAMNAME | read the current parameter's value and name as text | R1, R2 | documented |
| P4 | `18` GETGRAPHICS | read the graphics layer: 2,560 bytes, 6 pixels a byte, 240 × 64 | R1, R2 | documented |
| P5 | `19` SCREENREPLY | the answer to P2–P4 | R1, R2 | documented |

### Button numbers (for PANEL)

| ID | Group | Codes | Tag |
|---|---|---|---|
| N1 | Digits 0–9, +/-, Cancel, Clear, Enter | `00`–`0D` | documented (R1) |
| N2 | Cursor up, down, left, right; pairs | `10`–`13`; `18`, `1A` | documented (R1) |
| N3 | Chan/Bank inc, dec; both | `14`, `15`; `1C` | documented (R1) |
| N4 | Plus, Minus; both | `16`, `17`; `1E` | documented (R1) |
| N5 | Edit, Exit | `20`, `21` | documented (R1) |
| N6 | Soft buttons A–F; pairs AB, CD, EF | `22`–`27`; `28`–`2A` | documented (R1) |
| N7 | Program, Setup, Quick Access, Master, MIDI, Disk, Song, Effects | `40`, `41`, `42`, `43`, `44`, `45`, `46`, `47` | documented (R1) |

### Object types

| ID | Type | Code (type field) | Tag |
|---|---|---|---|
| T1 | Program | `01 04` | documented (R1) |
| T2 | Keymap | `01 05` | documented (R1) |
| T3 | Soundblock | `01 06` | documented (R1) |
| T4 | Setup | `01 07` | documented (R1) |
| T5 | Song | `00 70` | documented (R1) |
| T6 | Studio | `00 71` | documented (R1) |
| T7 | Velocity map, pressure map | `00 68`, `00 69` | documented (R1) |
| T8 | Quick Access bank | `00 6F` | documented (R1) |
| T9 | Intonation table | `00 67` | documented (R1) |
| T10 | Master parameters | type `00 64`, ID 16; not reachable by bank messages | documented (R1) |

### Channel and real-time messages

| ID | Message | Function | Tag |
|---|---|---|---|
| C1 | notes, controllers, poly and channel pressure, program change | multitimbral on 16 channels (Multi mode), or Omni and Poly | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| C2 | MIDI clock | LFOs, FUNs and tempo-based effects follow it; the sequencer can wait for clock to start | documented (R1, R2) |
| C3 | Fine bend | Bend Smooth gives 256 steps instead of 128 | documented ([Kurzweil K2000 support page](https://kurzweil.com/k2000/)) |
| C4 | Pong game | the hidden game sends notes on channel 16, changing as play goes on; not in the manual | documented ([Kurzweil support FAQ, Hidden Features](https://kurzweil.com/k2500r/)) |

## Where the unit differs from the documents

Nothing measured. The K2000 OS 2.0J's receive parser checks the documented header (`F0`, `07`, device ID with `7F` as any, `78`), so the frame in [V1](#V1) holds for the K2000 (code; [H1 to H5](https://wiki.jamtronix.com/k2000/midi-undocumented/index.md#H1)); its message-type handlers were not located. The K2600 guide's table gives Yes and No the same codes as soft buttons E and F (`26`, `27`) (documented).
