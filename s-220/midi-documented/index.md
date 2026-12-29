# Roland S-220, MKS-100 and S-10: documented MIDI implementation

What Roland documents, restated in our own words. The S-220's owner's manual prints a full MIDI implementation
(version 1.00) with the SysEx address map; the MKS-100 and S-10 manuals print shorter maps for the same model ID.
Nothing was tried on a unit.

## Sources

| ID | Document | Date | Where |
|---|---|---|---|
| R1 | S-220 owner's manual: MIDI chapter, MIDI implementation version 1.00 and chart | chart 30 Apr 1987; manual © 1987 | [Roland](https://cdn.roland.com/assets/media/pdf/S-220_OM.pdf) |
| R2 | MKS-100 owner's manual: MIDI implementation and chart | chart 18 Oct 1986; manual © 1986 | [Roland](https://cdn.roland.com/assets/media/pdf/MKS-100_OM.pdf) |
| R3 | S-10 owner's manual: MIDI implementation and chart, version 2.00 | 1986 | [Roland](https://cdn.roland.com/assets/media/pdf/S-10_OM.pdf) |

All three are scans; the values below were read from them by OCR and checked against the page images where two
readings disagreed. Details in [sources.md](https://wiki.jamtronix.com/s-220/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `41` (Roland) | documented |
| N2 | Model ID | `10`, shared by the S-10, MKS-100 and S-220 | documented (R1, R2, R3) |
| N3 | Device ID | the basic MIDI channel minus one, `00`–`0F` | documented |
| N4 | Exclusive switch | SysEx is sent and received only with the MIDI function System Exclusive on | documented |
| N5 | Address | three bytes of 7 bits (the S-550's model `1E` uses four); a request must name the first address of a parameter or it is ignored | documented (R1) |
| N6 | Size | in normal mode the size field is ignored, except for wave data and the LCD buffers, but a sender must still fill it in | documented (R1) |
| N7 | Data | normal-mode parameters are one 7-bit byte each; 18-bit wave addresses (start, end, loop length) go as five bytes of four bits, lowest nibble first; one parameter per DT1 | documented (R1) |
| N8 | Checksum | the bytes after the command ID and before `F7`, the checksum included, must sum to 0 in their low 7 bits | documented |
| N9 | Pacing | at least 20 ms between one-way messages, and between a parameter-select and a value-edit message; at least 10 ms before the switch to bulk-dump mode | documented (R1) |
| N10 | Two modes | normal mode (playing and editing, one-way RQ1/DT1 only) and bulk-dump mode (whole sounds, one-way or handshake); bulk-dump mode uses its own address map, unrelated to the normal one | documented (R1) |

## Messages

### Channel messages (S-220)

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| C1 | Note on, note off | in | notes 24–103, others ignored; note-on velocity used, note-off velocity ignored | documented |
| C2 | CC 1 | in | modulation: 0 off, 1–127 on | documented |
| C3 | CC 7, CC 8 | in, out | volume and balance; sent when edited on the unit; per-structure volume only in the Multi modes | documented |
| C4 | CC 64 | in | hold: 0–63 off, 64–127 on | documented |
| C5 | RPN 0 and 1 (CC 100, 101, 6, 38) | in, out | bend range 0–12 semitones; master fine tune −99 to +99 cents; sent when either is edited | documented |
| C6 | Program change | in, out | 0–122 used, 0–127 accepted; each number selects a structure and switches Detune, Delay, Dual, velocity mix or velocity switch; the table is fixed | documented |
| C7 | Channel pressure | in | used for vibrato, detune, volume, balance and per-output level, as set in the performance parameters | documented |
| C8 | Pitch bend | in | 9-bit resolution | documented (chart) |
| C9 | `7B`, `7C`, `7D` | in | all notes off (held notes wait for hold off); omni off and on act as all notes off; in Mono mode they are ignored | documented |
| C10 | `7E` mono, `7F` poly | in | mono's channel count: 0 or 9 and up means eight, 1–8 that many, kept until power-off; default modes 3 and 4 | documented |
| C11 | Active sensing | in | recognised | documented (chart) |
| C12 | Clock, song position, song select, tune request, local, reset | — | not recognised | documented (chart) |
| C13 | Receive switches | — | pitch bend, hold, modulation, volume, balance, program change, pressure, RPN and SysEx each have their own on/off in the MIDI functions; MIDI OUT does not echo MIDI IN | documented |

In Mono mode each voice listens on its own channel from the basic channel up; controllers, programs and pressure
come either on the basic channel or on a global channel one below it, as set (documented).

### SysEx: normal mode

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 41 dd 10 11 aa aa aa ss ss ss cs F7` | Request data (RQ1). Accepted during play and editing; answered with DT1 when the address is a parameter's first byte, otherwise nothing. LOAD pressed in normal mode sends an RQ1 for the parameter shown | documented |
| X2 | `F0 41 dd 10 12 aa aa aa <data> cs F7` | Data set (DT1). Received during play and editing; sent when a parameter is edited, when SAVE is pressed on a parameter page, and in answer to RQ1 | documented |

The parameters that DT1 changes take effect either on the sounding voices or on the next note, as tabled for each
parameter (documented, R1).

### Normal-mode address map

| ID | Address | Holds | Tag |
|---|---|---|---|
| A1 | `00 00 00`, `00 01 00`, `00 02 00`, `00 03 00` | the four temporary wave-parameter blocks (the edit buffers), 60 bytes each; which blocks are in use depends on the structure and the Multi mode | documented |
| A2 | `00 08 00` | performance parameters, `00`–`31` | documented |
| A3 | `00 09 00` | status, read-only | documented |
| A4 | `00 10 00` | commands | documented |
| A5 | `00 11 00` | edit control and the LCD buffers (S-220) | documented |
| A6 | `00 20 00` | wave edit control: named in the coarse map, not described | documented (listed only) |
| A7 | `02 00 00`, `06 00 00`, `0A 00 00`, `0E 00 00` | wave data of banks A, B, C and D, each to `xx 7F 7F` four segments on; the last byte of bank D is `11 7F 7F` | documented |

### Wave-parameter block (`00 0b 00`)

| ID | Offset | Field | Tag |
|---|---|---|---|
| W1 | `00`–`07` | tone name, ASCII | documented |
| W2 | `09`, `0A`, `0B` | recording key (24–103), bank tune and loop tune 1 (each −50 to +50 around 64) | documented |
| W3 | `0C`, `0D` | scan mode (forward, alternate, backward); loop type and address group | documented |
| W4 | `0E`, `13`, `18`, `1D`, `22` | start 1, end 1, loop length 1, end 2, loop length 2: five 4-bit bytes each (18 bits), limits set by the structure's bank size | documented |
| W5 | `27`, `28`, `29` | key follow, pitch bend and vibrato, each on or off | documented |
| W6 | `2A`–`32` | envelope velocity sensitivity, four rates and three levels, dynamic range | documented |
| W7 | `33`, `34` | auto-bend rate and depth | documented |
| W8 | `35`, `36`, `37` | split keys 1–3 | documented |
| W9 | `38`, `39`, `3A`, `3B` | sampling clock (30 or 15 kHz), loop tune 2, start 2 (start 1 or the top of the bank), address velocity switch (16 thresholds) | documented |

A structure that uses several blocks is named by its top block (documented, R1).

### Performance parameters (`00 08 00`)

Offsets `00`–`31`: vibrato (rate, depth, delay), bend mode, arpeggio (sync source, rate, mode, range, repeats,
decay), velocity mix and switch thresholds, detune and delay settings, key offset, external trigger (gate time,
four trigger keys), the aftertouch sensitivities, total and per-output level and balance by aftertouch, the common
and per-output key ranges, the per-output channel offsets, and a four-bit separate switch (documented, R1). The
per-output entries apply to the S-220 only; the rest to all three models (documented, R1).

### Status (`00 09 00`)

| ID | Message | Function | Tag |
|---|---|---|---|
| X11 | RQ1 for `00 09 00`–`0F`, `10`–`13`, `20`–`23` | the structure number of each temporary block, of each bank and of each output (0–6 the seven single and joined structures, 7–0A the split ones, `0F` not used); answered only, never set | documented |
| X12 | RQ1 for `00 09 30`, size 16 | **version number**: the model name and version as 16 ASCII characters, in the form of the model name followed by `x.xx` | documented |

### Commands (`00 10 00`)

| ID | Address | Function | Tag |
|---|---|---|---|
| X13 | `00 10 00` | write request: any value copies the temporary wave parameters into the bank area. Sent when ENTER is pressed; received, ignored by the table, though the MIDI chapter says a received ENTER message acts as the key (see [midi-undocumented.md](https://wiki.jamtronix.com/s-220/midi-undocumented/index.md#Q2)) | documented |
| X14 | `00 10 01` | arpeggio on or off | documented |
| X15 | `00 10 02` | bulk-dump mode switch: any value leaves normal mode for bulk-dump mode | documented |
| X16 | `00 10 03` | key assign mode in MIDI poly mode, 1 or 2 | documented |
| X17 | `00 10 04` | key assign mode in MIDI mono mode, 1 or 2 | documented |
| X18 | `00 10 05` | Multi mode: 0 off, 1–5 Multi-1 to Multi-5, 6 same-structure Multi; a program change also leaves Multi mode | documented |
| X19 | `00 10 06` | what the LCD's top line shows in play mode: the structure, block, bank or output status | documented |

### Edit control (`00 11 00`, S-220)

Roland states that these let a sender run almost every parameter without touching the panel (documented, R1).

| ID | Address | Function | Tag |
|---|---|---|---|
| X20 | `00 11 00` | edit mode change: 0 play, 1 master tune, 2 performance, 3 MIDI, 4 wave parameters, 5 program-change table, 6 (and 7) split points, 8 bend range, 9 arpeggio on/off, 10 level, 11 utility. Can be requested | documented |
| X21 | `00 11 01` | parameter select, as the keys: 0 top, 1 index back, 2 back (BWD), 3 forward (FWD), 4 index forward, 5 bottom, 6 right (F1), 7 left (F2) | documented |
| X22 | `00 11 02` | value edit: 0 minimum, 1 cancel, 2 maximum; the unit answers with a DT1 of the new value | documented |
| X23 | `00 11 03` | alpha-dial edit: a sign bit and a 4-bit step code, 1 to 0x5AB in fifteen steps for the wave addresses; the unit answers with a DT1 | documented |
| X24 | `00 11 04` | wave parameter copy, in split, dual or Multi modes: the current parameter, or all fixed parameters, to the other blocks in use | documented |
| X25 | `00 11 05` | initialise: 0–3 one temporary block, 4 all of them, 5 master tune, 6 performance parameters, 7 MIDI parameters except the basic channel, 8 levels | documented |
| X26 | `00 11 06` | current-parameter request: an RQ1 here returns the parameter on the screen, as SAVE does | documented |
| X27 | `00 11 08` | wave addresses shown in decimal or hexadecimal | documented |
| X28 | `00 11 09` | LCD control: clear buffer 1 or 2, or show buffer 1 or 2 on the top or bottom line; requests ignored | documented |
| X29 | `00 11 10`–`1F` | message buffer 1, the top line: 16 ASCII characters, written at any offset; shown only by X28 | documented |
| X30 | `00 11 20`–`2F` | message buffer 2, the bottom line; both buffers can be requested, so a message shown can be read back or overwritten over MIDI | documented |

### Wave data in normal mode

| ID | Message | Function | Tag |
|---|---|---|---|
| X31 | RQ1 or DT1 at a segment's first address (`xx xx 00`) | one segment of 64 words, 128 addresses; no wait needed between segments; 2,048 segments in all | documented |
| X32 | word format | two bytes: the top 7 bits, then the low 5 bits shifted up by 2; 12-bit two's complement | documented |

### SysEx: bulk-dump mode

Entered from the panel (F1 then MIDI, then a transfer page) or by X15. Data always goes in the order wave data, wave
parameters, performance parameters (documented, R1).

| ID | Message | Function | Tag |
|---|---|---|---|
| X3 | `F0 41 dd 10 40 aa aa aa ss ss ss cs F7` | want to send (WSD): sent by ENTER on the handshake transmit page | documented |
| X4 | `F0 41 dd 10 41 aa aa aa ss ss ss cs F7` | request data (RQD): sent by ENTER on the handshake receive page | documented |
| X5 | `F0 41 dd 10 42 aa aa aa <data> cs F7` | data set (DAT) | documented |
| X6 | `F0 41 dd 10 43 F7` | acknowledge (ACK) | documented |
| X7 | `F0 41 dd 10 45 F7` | end of data (EOD) | documented |
| X8 | `F0 41 dd 10 4E F7` | communication error (ERR): on receiving it the unit sends the same packet again | documented |
| X9 | `F0 41 dd 10 4F F7` | rejection (RJC): sent when a structure key is pressed during a transfer; on receiving it the unit stops | documented |
| X10 | `F0 41 dd 10 12 aa aa aa <data> cs F7` | one-way data set (DT1): sent by ENTER on the one-way transmit page, about 20 ms apart; received only in bulk-dump mode | documented |

| ID | Address (bulk-dump map) | Holds | Packet | Tag |
|---|---|---|---|---|
| B1 | `01 00 00`, `01 00 49`, `01 01 12`, `01 01 5B` | wave parameters of blocks 1–4, 73 bytes each, fields in pairs of 4-bit bytes; one field marks whether an S-220 or an MKS-100/S-10 edited it | 73 or 146 bytes | documented |
| B2 | `01 08 00` | performance parameters, 28 bytes, ending in a word for the Quick Disk type (I to III) | 28 bytes | documented |
| B3 | `02 00 00` (bank A) to `0E 00 00` (bank D) | wave data, as X32; size `04 00 00` a bank, `10 00 00` for all four | 128 bytes (DT1) | documented |

A handshake bank takes about 25 seconds and a one-way one about 45 (documented, R1). Illegal messages, a note-on
among them, are ignored during a transfer (documented, R1).

### Model differences

| ID | Item | S-220 | MKS-100, S-10 | Tag |
|---|---|---|---|---|
| D1 | Voices | 16 | 8 | documented |
| D2 | Edit control, LCD buffers, version number (`00 11 00`, `00 09 30`) | in the map | not in their manuals' maps | documented (R1, R2, R3) |
| D3 | Commands block | seven commands, `00 10 00`–`06` | write switch, arpeggio, sample-dump switch and voice assign mode, `00 10 00`–`03` | documented (R1, R2) |
| D4 | Volume, balance, pressure | CC 7, CC 8 and channel pressure received | the MKS-100 chart lists none of them | documented (R1, R2) |
| D5 | Disks and dumps | all three read each other's Quick Disks and SysEx data | | documented (R1) |

## Where the unit differs from the documents

Nothing was tried on a unit. The S-220 1.04 code was read for its SysEx receiver (and the MKS-100 1.04 and S-10 2.07 for
theirs); where the code and the manual part:

| ID | Documented | In the code | Tag |
|---|---|---|---|
| Z1 | the LCD buffers at `00 11 10` and `00 11 20`, written and requested ([F2](https://wiki.jamtronix.com/s-220/index.md#F2)) | S-220 1.04 rejects both RQ1 and DT1 for them: its address table lists `00 11 00` to `03` only. The MKS-100 1.04 and S-10 2.07 have no `00 11` region at all, so the newer program has the smaller surface | code |
| Z2 | edit-control addresses `00 11 04` (copy), `05` (initialise), `06` (current-parameter request), `08` (decimal or hex) and `09` (LCD control): [X24](#X24)–[X28](#X28) | rejected by S-220 1.04, as W1 | code |
| Z3 | `00 11 00` edit mode ([X20](#X20)) | answered: an RQ1 returns one status byte; a DT1 sets the edit mode and redraws the display, as documented | code |
| Z4 | the Wave Edit control block at `00 20 00` ([A6](#A6)) | not among the regions S-220 1.04 accepts | code |
| Z5 | the version request `00 09 30` ([X12](#X12)) | accepted; the model and version come from a table in the ROM | code |

The receiver checks Roland's ID `41`, the model `10` and the device number's low four bits, and a received message's checksum; replies go out as DT1 with Roland's checksum (code). Whether a received write-request (ENTER) acts is still open ([Q2](https://wiki.jamtronix.com/s-220/midi-undocumented/index.md#Q2)).
