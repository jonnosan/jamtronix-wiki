# Waldorf Microwave: documented MIDI implementation

What Waldorf documents, restated in our own words, and, for the Microwave II, how OS 2.33's code handles it ([below](#where-the-unit-differs-from-the-documents)). Nothing was tried on a unit.

## Sources

Microwave I: Waldorf's SysEx documentation for system software 1.0, the 1.25 addendum, and 2.00 revision 00 (1 March 1994), in the Microwave documentation set ([waldorfmusic.com](https://waldorfmusic.com/legacy-microwave/)).
Microwave II/XT/XTk: Waldorf's SysEx specification for software 2.16 and the user's manual for OS 2.18, in the Microwave II documentation set ([waldorfmusic.com](https://waldorfmusic.com/legacy-microwave-ii-xt-xtk-series/)). Details in [sources.md](https://wiki.jamtronix.com/microwave/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header, Microwave I | `F0 3E 00 dd mm … cs F7`: Waldorf `3E`, equipment `00`, device `dd` (`00`–`7E`, `7F` global), message `mm` | documented |
| N2 | Header, Microwave II | `F0 3E 0E dd mm …  cs F7`: equipment `0E`; most messages carry two location bytes after `mm` | documented |
| N3 | Checksum | the sum of the data bytes only (not the IDs), masked to 7 bits; `00` for a request without data. On the II a checksum of `7F` is always accepted | documented |
| N4 | Request and dump | Microwave I: a request's message number with bit 6 set is its dump (`00`–`3F` requests, `40`–`7F` dumps). Microwave II: the high three bits give the action (`0x` request, `1x` dump, `2x` parameter change, `3x` store, `4x` recall, `5x` compare), the low four the data type | documented |
| N5 | Data | Microwave I: plain 7-bit bytes, or BYTE and WORD values sent as two or four nibbles, high nibble first; unused bytes should be kept and sent as zero | documented |
| N6 | No handshake | the Microwave I answers a request when its CPU gets to it and sends no error message; unknown messages are ignored | documented |
| N7 | Broadcast | the II always takes a dump with device ID `7F`, whatever its own ID; it never sends `7F` | documented |

## Messages

### Microwave I

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| W1 | `00` / `40` | version number and date (ASCII `VVRRYYMMDD`) | SysEx 2.00 | documented |
| W2 | `01` / `41` | device status: overflow mode, MIDI out as thru, device number, SysEx speed (2.0) | SysEx 2.00 | documented |
| W3 | `02` / `42` | sound (BPR) dump of the active sound, 180 data bytes; a received one goes to an edit buffer only, after switching to poly mode | SysEx 2.00 | documented |
| W4 | `03` / `43`, `15` / `55` | arrangement (multi) without and with its sounds | SysEx 2.00 | documented |
| W5 | `04` / `44`, `05` / `45` | one wave; one wave control table (user waves 246–367 and user tables are writable) | SysEx 2.00 | documented |
| W6 | `06` / `46`, `07` / `47` | user tuning table; user velocity table | SysEx 2.00 | documented |
| W7 | `08` / `48`, `09` / `49` | sound and multi program change maps | SysEx 2.00 | documented |
| W8 | `0A` / `4A` | global parameters; a received dump replaces them all | SysEx 2.00 | documented |
| W9 | `0B` / `4B` | one instrument's sound within the current multi | SysEx 2.00 | documented |
| W10 | `10` / `50`, `11` / `51` | the whole internal sound bank, the whole multi bank; a received bank replaces RAM | SysEx 2.00 | documented |
| W11 | `12` / `52`, `13` / `53` | all user tables and maps; the user wavetable | SysEx 2.00 | documented |
| W12 | `14` / `54` | a cartridge (memory card) dump | SysEx 2.00 | documented |
| W13 | `60`–`64` | real-time edits sent from the panel when overflow mode is Lnk: sound, multi, global, tuning and velocity | SysEx 2.00 | documented |
| W14 | `70`, `71` | store the current multi, or an instrument's sound, to a program number; no acknowledgement even on failure | SysEx 2.00 | documented |
| W15 | `72`–`75` | recall or compare a multi or a sound (undo edits, or swap edited and stored) | SysEx 2.00 | documented |
| W16 | `76` | **button and dial**: button 0 Shift, 1 Store, 2 Compare, 3 Recall, 4 Mode, 5 OK, 6 the dial; direction `00` press or dial left, `01` release or dial right | SysEx 2.00 | documented |

### Microwave II, XT, XTk

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | `00` / `10` | sound request and dump: `00 nn` A001–A128, `01 nn` B001–B128, `10 00` all sounds, `20 00` the sound-mode edit buffer, `30 0n` multi instrument buffers; 256 data bytes | SysEx 2.16 | documented |
| M2 | `20` | sound parameter change: buffer, two-byte index, value; no checksum | SysEx 2.16 | documented |
| M3 | `01` / `11` | multi request and dump | SysEx 2.16 | documented |
| M4 | `02` / `12`, `03` / `13` | wave; wave control table (wavetable) | SysEx 2.16 | documented |
| M5 | `04` / `14` / `24` | global parameters: request, dump, change | SysEx 2.16 | documented |
| M6 | `07` / `17` | mode request and dump: `0` sound, `1` multi | SysEx 2.16 | documented |
| M7 | Dump menu | sends all sounds, all multis, wavetables and waves, globals, everything, the current sound's controllers, or **the OS** | manual 2.18 | documented |
| M8 | Receiving | no receive mode is needed; dumps are taken whenever they arrive, and clear every edit buffer | manual 2.18 | documented |
| M9 | Microwave I sounds | a Microwave I sound dump, recognised by its equipment ID, is converted on arrival; multis are not | manual 2.18 | documented |
| M10 | Clock, start, stop, continue, song position | the chart: clock and start, stop and continue sent and received; song position received; the arpeggiator follows the clock | MIDI implementation chart, manual 2.18 | documented |

### Microwave II remote panel and display

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | `F0 3E 0E dd 05 00 F7` | display request: the II answers with R3 | SysEx 2.16 | documented |
| R2 | `F0 3E 0E dd 26 uu mm cs F7` | **remote control**: element `uu` `00`–`04` encoders 1–5 (5 the big one), `05` Play/Shift, `06` Sound par 1/Store, `07` Sound par 2/Recall, `08` Sound par 3/Compare, `09` Multi par/Undo, `0A` Global/Utility, `0B` Power; `mm` `00` release, `01` press, else an encoder turn (`40` none, below left, above right by the distance); `cs` = (`uu`+`mm`) AND `7F`. Waldorf warns it may still have bugs | SysEx 2.16 | documented |
| R3 | `F0 3E 0E dd 15 <80 ASCII> ll 00 F7` | display dump: the upper and lower rows of the LCD, and an LED byte (`01` MIDI, `02`–`20` columns 1–5, `40` Play) | SysEx 2.16 | documented |
| R4 | `F0 3E 0E dd 25 pp cc cs F7` | write character `cc` at position `pp` (0–79) of the LCD | SysEx 2.16 | documented |
| R5 | `F0 3E 0E dd 45 00 F7` | display recall: the II redraws its own LCD and LEDs over anything written by R4 | SysEx 2.16 | documented |
| R6 | `08` / `18` | information request and dump (sample rate, routing, MIDI switches, input select): only for the Microwave PC card | SysEx 2.16 | documented |

### OS update (Microwave II)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| U1 | the update file | a standard MIDI file, one track of SysEx; taken at any time; its bytes are not documented | manual 2.18 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. For the Microwave II, OS 2.33's code was read: its SysEx dispatcher matches Waldorf's
2.16 document, and settles the document's two doubtful numbers. For the Microwave I, OS 2.0's code was read: its
header checks match Waldorf's 2.00 document, but its dispatcher sorts message numbers differently from the
document's table (DM3), and no handler for the button message was found (DM5); both are untried on a unit.

| ID | Point | What the code does | Tag |
|---|---|---|---|
| D1 | Dispatcher | the handler at 0x1161A4 takes `F0 3E 0E`, then the unit's device ID or `7F`, then the message byte; the low four bits pick the data type through a jump table at 0x116232, bits 4–6 the operation (`0x` request, `1x` dump, `2x` parameter change, `3x` store, `4x` recall, `5x` compare), as N4 | code |
| D2 | Checksum | the sum of the data bytes, masked to 7 bits, as N3 | code |
| D3 | Data types | `0` sound (`00`, `10`, `20`), `1` multi (`01`, `11`, `21`), `2` wave (`02`, `12`), `3` wavetable (`03`, `13`), `4` global (`04`, `14`, `24`), `5` display (`05`, `15`, `25`, `45`), `6` remote (`26`), `7` mode (`07`, `17`), `8` information (`08`, `18`) | code |
| D4 | Global request | `04`: the document's `14` for the request is the dump's number | code |
| D5 | Information | type `8` (`08` / `18`); type `7` is the mode message (M6) | code |
| D6 | Display request and dump (Waldorf's DISR, DISD) | handled: `05` is answered by `15` with the 80 characters of both LCD rows and the LED byte at byte 85 of the message, as R1 and R3 | code |
| D7 | Remote (Waldorf's RMTP) | handled: `26` takes the element `00`–`0B` and the movement, as R2, the power button included | code |
| D8 | Universal Device Inquiry | `F0 7E ch 06 01`, the documented universal inquiry, is answered, with family code `00 00` for the Microwave II, `03 00` for the XT, `19 00` for the 30-voice version | documented (the inquiry); code (the family and version bytes) |
| D9 | Microwave I compatibility | `F0 3E 00 dd 42 …`, with the Microwave I's model byte `00` and command `42`, is the Microwave I's documented sound (BPR) dump ([W3](#W3)), which the II's manual says it converts on arrival ([M9](#M9)). Its handler copies a 256-byte template into the edit buffer and parses the received sound into it | documented, confirmed in code |
| D10 | Information type `04` | `F0 3E 0E dd 18 04 F7`, with no checksum byte, opens the Frontpanel Test ([X2](https://wiki.jamtronix.com/microwave/midi-undocumented/index.md#X2)); Waldorf does not list it | code |

### Microwave I, OS 2.0

| ID | Point | What the code does | Tag |
|---|---|---|---|
| DM1 | Header | the parser at 0x1204 checks `3E` (Waldorf) and model `00`, as N1; under one internal flag the model byte is `02` instead. Device `7F` is taken by any unit; any other must match the stored number at 0x8D385 | documented (N1); code (the checks, the `02` case) |
| DM2 | Replies | the unit sends back framed messages: `F0 3E 00` (or `02`), its device number or `7F`, the message, the 7-bit data, the checksum of N3, `F7` | documented (N3, N6); code (the framing) |
| DM3 | Message numbers | the dispatch at 0x1670 treats `40`–`4F` as dumps with a body, which it stores, and `50`–`5F` as requests, which it answers at once from a table of six handlers at 0x2C00 (`50` current sound, `51` current multi, `52` a table block, `53` a wave or user-wave block, `54` all, `55` all sounds). The document has `00`–`3F` as requests and `40`–`7F` as dumps, with `50`–`55` the bank dumps of W4, W10–W12; which reading the unit follows needs a test on a unit | documented (N4, W1–W12); code (the dispatch) |
| DM4 | Sizes | a sound record is 360 bytes on the wire (W3's 180 data bytes, as nibbles, N5), a multi 452 | documented (W3, N5); code |
| DM5 | Button message | `76` (W16) falls outside both of DM3's ranges, and no code in OS 2.0 was found that feeds the key matrix from MIDI: the keys are read only from the panel port. So Waldorf documents it, and this read could not find where 2.0 acts on it; untried on a unit | documented (W16); code (no handler found) |

