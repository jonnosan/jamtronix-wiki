# Casio FZ-10M: documented MIDI implementation

What Casio documents, restated in our own words. Both documents were written for the FZ-1; the FZ-10M shares its program (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)), so they are taken to apply (inferred). No unit was tried.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | FZ-1 owner's manual ([manuals.fdiskc.com](https://manuals.fdiskc.com/tree/Casio/Casio%20FZ-1%20Owners%20Manual.pdf)) | MIDI functions, receive table, dump devices |
| R2 | Casio's FZ-1 data structures and programmer's reference, translated by Casio's overseas division ([copy in jacobvosmaer/fz1](https://github.com/jacobvosmaer/fz1/blob/master/Casio%20FZ-1%20Data%20Structures.pdf); also on [Rainer Buchty's page](http://www.buchty.net/casio/)) | the SysEx transfer protocol |

Details in [sources.md](https://wiki.jamtronix.com/fz-10m/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 44 02 00 7n` … `F7`: Casio `44`, then `02 00`, then `7n` with n = the basic channel | documented (R2) |
| V2 | Command byte | follows the header: `70` open, `71` close, `72` OK, `73` error, `74` data, `78` effect, `7F` remote | documented (R2) |
| V3 | Data | each byte sent as two, low nibble then high nibble, in the low four bits; 64 bytes go as 128 | documented (R2) |
| V4 | Checksum | two's complement of the sum of the 128 data bytes, ANDed with 7Fh | documented (R2) |
| V5 | Block | 1,024 bytes, the same unit as on disk; one block takes 16 data/OK exchanges | documented (R2) |
| V6 | Channels | basic channel, or per-area channels; dumps need IN and OUT both connected and the same channel at both ends | documented (R1) |

The effect command's byte is read from a poor scan as `78` (inferred: it could be `7B`).

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on/off with velocity | play | R1 | documented |
| C2 | Channel pressure, mod wheel, pitch bend, sustain, foot volume | controllers, routed by the Effect/MIDI sub-mode | R1 | documented |
| C3 | Program change | bank selection | R1 | documented |
| C4 | Master volume, local control off | | R1 | documented |
| C5 | Receive basic or by area | an area table chooses which messages each area answers | R1 | documented |

### SysEx: data transfer

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `7F eb ev sta mod` | remote: from a computer, put the unit into save (0), load (1), merge (2) or verify (3) of full (0), voice (1), bank (2) or effect (3) data; eb/ev choose the bank and voice (7F = unchanged) | R2 | documented |
| X2 | `70 sta bn vn w0 w1 w2 w3 eb ev` | open: what follows and how many 1,024-byte wave blocks | R2 | documented |
| X3 | `74 data(128) sum` | data: 64 bytes nibble-split, checksum | R2 | documented |
| X4 | `72` | OK: answer to open or data | R2 | documented |
| X5 | `73` | error: bad format or checksum; data is resent, a failed open shows Data Error | R2 | documented |
| X6 | `71` | close: end of the transfer | R2 | documented |
| X7 | `78 en vv` | effect: one controller routing value, en from 00 (bend depth) to 16, vv 00–7F | R2 | documented |

### Effect numbers (X7)

| ID | Source | LFO pitch | LFO amp | LFO filter | DCA | DCF | Tag |
|---|---|---|---|---|---|---|---|
| E1 | Mod wheel | 03 | 04 | 05 | 07 | 08 | documented (R2) |
| E2 | Foot volume | 0A | 0B | 0C | 0E | 0F | documented (R2) |
| E3 | Aftertouch | 11 | 12 | 13 | 15 | 16 | documented (R2) |

### Order of a transfer

| ID | Direction | Sequence | Tag |
|---|---|---|---|
| Q1 | unit to computer | computer sends remote (save); unit sends open; computer OK; then data and OK in turn; unit sends close | documented (R2) |
| Q2 | computer to unit | computer sends remote (load), waits a second, sends open; unit OK; data and OK in turn; computer sends close | documented (R2) |

A full memory takes 20 to 30 minutes over MIDI and 40 seconds over the 25-pin port (documented, R2). Program data (file type 5) cannot be sent over MIDI or the port (documented, R2).

Over the 25-pin port the same exchange runs in 17-byte blocks without SysEx framing: the remote block starts `7F`, carries the same eb, ev, sta and mod fields, and ends in a checksum (two's complement of the 16 bytes before it); the open block likewise (documented, R2). A computer drives either only when the unit is set to remote mode first (SELECT DEVICE, REMOTE MODE: [menu map](https://wiki.jamtronix.com/fz-10m/menu-map/index.md#T3)).

## Where the unit differs from the documents

| ID | Item | What the FZ-10M's ROM version B does | Tag |
|---|---|---|---|
| W1 | SysEx receive | a receiver at `0xFEB54` frames `F0` … `F7` and matches Casio's ID `44`, as V1 expects; the bytes after the ID were not decoded, so the command set has not been checked against R2 | code |
| W2 | Dump devices | the DUMP VOICE and DUMP BANK functions offer DISK, PORT or MIDI, and the REMOTE MODE item follows them, as R1 describes | code |
| W3 | MIDI hardware | the V50's own serial unit carries MIDI | reported ([MAME fz1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/casio/fz1.cpp)); code (set up at boot) |

No difference from the documents found; nothing measured on a unit.
