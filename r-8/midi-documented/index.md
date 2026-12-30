# Roland R-8, R-8M and R-8 MkII: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI chapters, implementations and charts at the back of the three owner's manuals:
[R-8](https://cdn.roland.com/assets/media/pdf/R-8_OM.pdf) (implementation version 1.00, 30 Sep 1988),
[R-8M](https://cdn.roland.com/assets/media/pdf/R-8M_OM.pdf) (version 1.00) and
[R-8 MkII](https://cdn.roland.com/assets/media/pdf/R-8MKII_OM.pdf). Each includes Roland's generic pages on exclusive
messages. In the R-8 manual (printed page = PDF page − 12) the MIDI implementation is on pp. 213–222, its exclusive part (§4) on p. 217 and the chart on p. 222. The scans have no text layer; they were read by OCR, and the model IDs were checked on the page images.
Details in [sources.md](https://wiki.jamtronix.com/r-8/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Sections (R-8, MkII) | an **Instrument section** on the basic channel (notes play instruments by note number, sent and received) and four **Performance sections**, receive only, each playing one instrument with a note-controlled parameter (pitch, decay, nuance or pan) | documented |
| N2 | Channels | basic channel 1–16; transmit channel per instrument, 1–16; performance sections 1–16 or off; mode 3 | documented |
| N3 | Function switches (R-8, MkII) | channel messages on/off, note off, pan, program change and exclusive receive, each on or off | documented |
| N4 | SysEx header | `F0 41 dev mdl cmd …`; `dev` = basic channel minus 1 (R-8M: its control channel minus 1) | documented |
| N5 | Model ID | **R-8 `28`**, **R-8M `36`**, **R-8 MkII `5E`** | documented |
| N6 | Commands | RQ1 request `11` and DT1 data set `12`, one-way | documented |
| N7 | Addresses | seven-bit bytes; four bytes on the R-8 and MkII, three on the R-8M; sizes in the same form | documented |
| N8 | Checksum | Roland's: address, data and checksum sum to 0 in seven bits | documented |

## Messages

### Instrument section (R-8, R-8 MkII)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, in | plays every instrument with that note number, up to 12 at once (more: higher instrument numbers win); velocity 1–127 | R-8 implementation §2 | documented |
| D2 | Note on, out | each instrument on its own transmit channel; note off is sent as velocity 0 | R-8 chart | documented |
| D3 | Note off, in | mutes the instrument only with the NOTE OFF switch on | R-8 §2 | documented |
| D4 | Pan `Bn 0A`, in | with the PAN switch on, places later notes on that channel at one of seven positions until changed; only for notes received, not the R-8's own playback | R-8 §2; manual p.177 | documented |
| D5 | Modulation `Bn 01`, controllers `Bn 10`–`13` (with LSBs `30`–`33`) and `Bn 50`–`53` | carry performance parameters (pitch, decay, nuance, pan) assigned to them; received values are held and applied at the next note; sent just before the note of an instrument that has one assigned | R-8 §1, §2 | documented |
| D6 | Program change, in | with the switch on, on the basic channel: in Pattern Play, 1–100 picks pattern 0–99; in Song Play, 1–8 picks a feel patch, 128 cancels it; ignored in other modes | manual p.178 | documented |
| D7 | Song Position, Song Select (0–9) | sent on a bar or song choice; followed in MIDI sync | R-8 §1, chart | documented |
| D8 | Clock, Start, Continue, Stop | sent when sync is internal or tape, even while stopped; followed only in MIDI sync | R-8 §1, §2 | documented |
| D9 | Active Sensing | sent, not received | R-8 chart | documented |

### Performance sections 1–4 (R-8, R-8 MkII)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Note on | the section's instrument sounds; the note number is turned into the chosen parameter, centred on a set note | R-8 §3 | documented |
| P2 | Pan, modulation, controllers | as D4 and D5, per section | R-8 §3 | documented |
| P3 | Priority | if a performance section shares the instrument section's channel, the instrument section wins | R-8 §3 | documented |

### R-8M

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Notes, controllers | the current patch's instrument section and sections played as a melodic module, as on the R-8 | R-8M implementation | documented |
| M2 | Program change, on the control channel | picks a patch or feel patch through a program change map | R-8M manual p.57 | documented |
| M3 | SysEx | individual parameters of the temporary patch, feel patch and set-up; bulk dumps of patches, feel patches and set-up, internal and card | R-8M implementation §3 | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 41 dev 28 11 aa aa aa aa ss ss ss ss sum F7` | R-8 request (RQ1) | R-8 §4 | documented |
| X2 | `F0 41 dev 28 12 aa aa aa aa dd … sum F7` | R-8 data set (DT1). Sent by the MIDI mode's bulk dump (ALL, SEQ, SETUP or one pattern) and by ENTER in Sound Edit (that instrument's sound parameters). Received when the sequencer is stopped and EXCLSV is on: songs and patterns as all songs, all patterns or one pattern; anything else a byte at a time | R-8 §4 | documented |
| X3 | `F0 41 dev 5E 11 …`, `F0 41 dev 5E 12 …` | R-8 MkII, the same rules with four-byte addresses | MkII §4 | documented |
| X4 | `F0 41 dev 36 11 aa aa aa ss ss ss sum F7` | R-8M request: **answered** with the parameters matching the address and size, when SysEx is on | R-8M §3 | documented |
| X5 | `F0 41 dev 36 12 aa aa aa dd … sum F7` | R-8M data set. Sent by UTIL/BULK, by NOTE # in an edit mode (the parameter being edited) and in answer to a request. Received except during ROM play, card load or save, a bulk dump, or while a card is being checked; with memory protect on, the memory areas are not changed | R-8M §3 | documented |

### R-8 address map (top level)

| ID | Address | Contents | Tag |
|---|---|---|---|
| A1 | `00 00 00 00`–`00 00 09 26` | sound parameters of instruments 1–120, ten bytes each: pitch (four nibbles and sign), decay of two partials, nuance, output, assign type, curve | documented |
| A2 | `00 01 00 00` | copy-instrument area: sources and seven-character names | documented |
| A3 | `00 02 00 00` | ROM card data area, read when LOAD ROM runs in Card mode | documented |
| A4 | `00 03 00 00` | performance parameters of pads A-1 to M-16; dummy, ignored on receive | documented |
| A5 | `00 05 00 00`, `00 06 00 00`, `00 07 00 00`, `00 08 00 00` | assign area, output levels, MIDI parameters, system data | documented |
| A6 | `01 00 00 00` | song data | documented |
| A7 | `02 00 00 00` on | pattern data, pattern 00 first, each pattern two steps apart in the second byte, to pattern 99 at `03 46 00 00` | documented |

The R-8 MkII map has the same shape at `00 00 00 00` with its own sizes (documented: MkII manual).

### R-8M address map (top level)

| ID | Address | Contents | Tag |
|---|---|---|---|
| B1 | `00 00 00`, `03 00 00`, `04 00 00` | individual parameters: temporary patch, temporary feel patch, internal set-up | documented |
| B2 | `10 00 00`, `11 00 00` | bulk: temporary patch, temporary feel patch | documented |
| B3 | `12 00 00`–`15 70 00` | internal patches I-01 to I-32 | documented |
| B4 | `16 00 00` on | internal feel patches I-01 to I-16; set-up at `17 00 00` | documented |
| B5 | `18 00 00` on, `1C 00 00` on, `1D 00 00` | card patches C-01 to C-32, card feel patches, card set-up | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The code rows are our reading of the R-8 2.02 image ([sources.md](https://wiki.jamtronix.com/r-8/sources/index.md#R1)).

| ID | Point | Tag |
|---|---|---|
| W1 | **The R-8 answers RQ1.** Its implementation (p. 217) prints the RQ1 format but lists only the bulk dump and Sound Edit's ENTER as the times it sends; the 2.02 code answers a valid RQ1 with DT1 messages holding the memory at the address asked for, through the bulk dump's own senders (`93B0`; details in [midi-undocumented.md](https://wiki.jamtronix.com/r-8/midi-undocumented/index.md#U1)). The R-8 MkII's code was not read | code; format documented |
| W2 | The R-8's parser at `C217` takes the frame exactly as printed (X1, X2): device ID compared with the stored one, model `28`, command `11` or `12`, four address bytes, then for RQ1 four size bytes; the checksum test adds every byte from the address on and accepts a total of 0 in seven bits (`C30D`) | code |
| W3 | This parser takes only `11` and `12` after model `28`; any other command byte, the handshake commands of Roland's generic pages (`40` to `4F`) among them, ends the message there. The panel's BULK LOAD offers ONE WAY and HANDSHAKE, so a handshake load may take another path; it is not traced | code |
| W4 | A received RQ1 for songs is answered only when it asks for the whole song block (size `01 00 00 00`), and for patterns only for one whole pattern (`00 02 00 00`) or all of them (`01 48 00 00`), the units in which X2 says they are received | code |
