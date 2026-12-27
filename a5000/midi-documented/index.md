# Yamaha A3000, A4000 and A5000: documented MIDI implementation

Yamaha printed a full MIDI data format in each owner's manual: message diagrams, the bulk dump layouts, every parameter number and the panel's
switch numbers. The two generations share the same scheme; the model number inside the messages differs.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | A3000 owner's manual, MIDI data format and chart ([Yamaha](https://ca.yamaha.com/files/download/other_assets/3/328693/A3000E.PDF)) | chart dated 4 Feb 1997 | documented |
| R2 | A5000/A4000 owner's manual, MIDI data format and chart ([Yamaha](https://br.yamaha.com/files/download/other_assets/1/328621/A5000E.PDF)) | 14 Sep 1999 | documented |

Details in [sources.md](https://wiki.jamtronix.com/a5000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `43` | documented |
| N2 | Device number | low nibble `n` of the third byte; the unit's Device# setting, 1–16 or all (dumps then go out as 1) | documented |
| N3 | Sub-status (high nibble of the third byte) | `0` bulk dump, `1` parameter change, `2` dump request, `3` parameter request | documented |
| N4 | Group byte | `58` for parameter messages, `7A` for bulk dumps | documented |
| N5 | Model name in bulk dumps | ASCII `LM  0278` (A3000), `LM  0474` (A4000), `LM  0475` (A5000), then two letters for the data type | documented |
| N6 | Data bytes | each byte of a parameter or bulk value sent as two MIDI bytes, high nibble first; switch-remote data is not split | documented |
| N7 | Checksum | bulk dumps: exclusive-or of every byte between the byte count and the checksum | documented |
| N8 | Packets | a bulk dump longer than 4,096 bytes goes in 4,096-byte blocks; only the first carries the full header | documented |
| N9 | Protect | bulk data is received only with Bulk Protect off | documented |
| N10 | A5000 MIDI | two inputs, A and B, each with 16 channels; one output | documented |

## Messages

### Identity

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| I1 | `F0 7E nn 06 01 F7` | identity request; received only | R1, R2 | documented |
| I2 | `F0 7E nn 06 02 43` + 2 bytes family + 2 bytes model + 4 bytes version + `F7` | identity reply: family `$0041` ("LM"); model `$0116` (#0278, A3000), `$01DA` (#0474, A4000) or `$01DB` (#0475, A5000), each sent low part first; then the software version | R1, R2 | documented |

### Sample Dump Standard

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| S1 | `F0 7E nn 01 …`, `02 …`, `03 …` | dump header, data packet, dump request | R1, R2 | documented |
| S2 | `F0 7E nn 7C`, `7D`, `7E`, `7F` … | wait, cancel, NAK, ACK | R1, R2 | documented |
| S3 | `F0 7E nn 05 01 …`, `05 02 …` | loop point transmission and request | R1, R2 | documented |

The Bulk Dump command can send all wave data as SDS, numbered from a chosen sample number (`SDS#1` to `SDS#1025`) (documented, R2).

### Bulk dump

`F0 43 0n 7A bb bb 4C 4D 20 20 30 34 37 3x mm mm` + 16-byte object name + data + checksum + `F7` (R2; `30 32 37 38` for the A3000, R1).

| ID | Type (`mm`) | Holds | Size (A4000/A5000) | Tag |
|---|---|---|---|---|
| B1 | `SY` | system parameters | 4,064 bytes | documented |
| B2 | `PG` | one program | 408 + 56 per sample | documented |
| B3 | `SB` | one sample bank | 312 + 20 per sample | documented |
| B4 | `SP` | one sample's parameters | 336 bytes | documented |
| B5 | `WD` | one sample's wave data | 72 + 2 per word | documented |
| B6 | `SQ` | one sequence | 72 + its length | documented |
| B7 | `OL` | the list of every object in memory | 17 per object | documented |

| ID | Message | Function | Tag |
|---|---|---|---|
| B8 | `F0 43 2n 7A` + `LM  047x` + type + object name `F7` | dump request for that object | documented |

Program objects are named by number (`001` and spaces); system parameters and the object list have fixed names (documented, R2).

### Parameter change and request

| ID | Message | Function | Tag |
|---|---|---|---|
| P1 | `F0 43 1n 58 00` + 16-byte name + type `F7` | object select: names the program (`14`), sample bank (`11`), sample (`10`), wave data (`02`) or sequence (`13`) that later edits apply to | documented |
| P2 | `F0 43 1n 58 01` + P1–P6 + data `F7` | object edit: set one parameter of the selected object | documented |
| P3 | `F0 43 1n 58 02` + P1–P6 + data `F7` | set one system parameter | documented |
| P4 | `F0 43 1n 58 03` + switch + `00 00 00 00 00` + data `F7` | switch remote: see below | documented |
| P5 | `F0 43 1n 58 04` + upper name, type, lower name, type, on/off `F7` | link or unlink a sample to a program or bank (A4000/A5000) | documented |
| P6 | `F0 43 3n 58 01`, `02`, `04` + P1–P6 `F7` | request one object, system or link parameter; answered with a parameter change | documented |

The parameter numbers (P1 to P6) for every sample, program, effect and system parameter are tabled in the manuals (documented, R1, R2).

### Switch remote

`F0 43 1n 58 03 ss 00 00 00 00 00 dd F7`: `ss` is the switch, `dd` `00`–`3F` releases it and `40`–`7F` presses it. For the five knobs (123 to 127),
`dd` minus 64 is the number of steps, 30 to a turn, positive clockwise. Received only (documented, R2).

| ID | Switch | Key | Tag |
|---|---|---|---|
| W1 | 0–5 | F1–F6 | documented |
| W2 | 6 | COMMAND/EXIT | documented |
| W3 | 7 | ASSIGNABLE | documented |
| W4 | 8 | AUDITION | documented |
| W5 | 9–13 | PLAY, EDIT, REC, DISK, UTILITY | documented |
| W6 | 14–18 | knob 1–5 pressed | documented |
| W7 | 20, 21 | COMMAND/EXIT held with ASSIGNABLE, with AUDITION | documented |
| W8 | 123–127 | knob 1–5 turned | documented |

The A3000's chart lists the same message ([R1](https://ca.yamaha.com/files/download/other_assets/3/328693/A3000E.PDF)); its switch table was not compared here.

### Channel and real-time messages

| ID | Message | Function | Tag |
|---|---|---|---|
| C1 | Notes, velocity, aftertouch, pitch bend | received, each class switchable; sent from the panel's keys and knobs when set | documented |
| C2 | Control changes 0–120 | received, switchable; the controllers each program uses are assigned on the unit | documented |
| C3 | Program change | selects a program, switchable | documented |
| C4 | `F8` clock | received: syncs the program LFO and the sequencer | documented |
| C5 | `FA`, `FB`, `FC` | received: start, continue, stop (sequencer) | documented |
| C6 | `FE` active sensing | received | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The [A-Series emulator](https://github.com/finny76/A5005-FB/blob/main/docs/FINDINGS.md) uses the documented bulk,
parameter and switch-remote messages against Yamaha's own A4000 OS to read and edit programs and to press DISK > Import (reported); it found
nothing contrary to the documents.
