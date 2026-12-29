# Yamaha SPX990: documented MIDI implementation

What Yamaha documents, restated in our own words. Nothing was tried on a unit.

## Sources

Yamaha's SPX990 [service manual](https://archive.org/details/yamaha_yamaha_spx990) (1993): MIDI data format, pages
37–42, and the MIDI implementation chart (26 Jan 1993, version 1.0), page 47; and the
[owner's manual](https://archive.org/details/manualzz-id-1326386): MIDI operations, parameter control, program change
table and bulk out. The service manual's byte tables are restated below as facts. Details in [sources.md](https://wiki.jamtronix.com/spx990/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In; one more DIN that is Out or Thru by a rear switch | documented |
| N2 | Channels | four banks A–D, each with its own receive channel (1–16, omni or off) and program-change table; the current bank's channel is used for everything | documented |
| N3 | What is sent | bulk data only, on the current bank's channel, when a bulk out is done on the panel or a dump request arrives | documented |
| N4 | SysEx frame | `F0 43 sn 7E` …, `43` Yamaha, `s` = 0 for data, 2 for a request, `n` the channel − 1, `7E` the format number | documented |
| N5 | Byte count | two 7-bit bytes, high first, counting the header and data but not the checksum or `F7` | documented (the values); inferred (what is counted, from the sums) |
| N6 | Header | ASCII `LM  8A21` (`4C 4D 20 20 38 41 32 31`) then a data-name letter | documented |
| N7 | Checksum | one 7-bit byte before `F7`; its rule is not stated; Yamaha's usual rule makes the low 7 bits of the counted bytes plus the checksum zero | documented (that it exists); inferred (the rule) |
| N8 | Pacing | when dumps are sent to the unit, leave 180 ms or more between one `F7` and the next `F0` | documented |

## Messages

### Channel and system messages received

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | Note on `9n kk vv` | with the MIDI trigger on, opens the gate of programs whose main effect is Reverb, FiltRev, EchRoom or TrigPan; for the Mono, Dual, Triple and Stereo Pitch main effects, sets the pitch; velocity ignored | documented |
| M2 | Note off `8n kk vv` | ends playback of the main effect Freeze | documented |
| M3 | Control change `Bn cc vv`, `cc` 1–95 | sets the parameter that the program assigns to controller 1 or 2, within its range | documented |
| M4 | Program change `Cn pp`, 0–127 | loads the program that the current bank's table gives for that number: any preset, user or card program | documented |
| M5 | Timing clock `F8` | sets the tempo of the main effects TmpEch1, TmpEch2 and TmpEch4 | documented |
| M6 | Other controller sources | the owner's manual also lets a note number, a note-on velocity or channel pressure drive the two controllers; the chart marks aftertouch as not received | documented |

### System exclusive: bulk data (sent and received)

Every message is `F0 43 0n 7E`, a two-byte count, the header `LM  8A21`, the data name, the data, the checksum and
`F7`.

| ID | Data | Count | Name and number | Payload | Tag |
|---|---|---|---|---|---|
| X1 | One user program | `02 34` (308) | `M` (`4D`), then the user program 1–100 (100 = U00) | 298 bytes | documented |
| X2 | One bank's program-change table | `02 0A` (266) | `T` (`54`), then the bank 1–4 (A–D) | 256 bytes | documented |
| X3 | System setup | `00 1E` (30) | `S` (`53`), space, software version (two bytes, 1 and 0 in the manual's example) | 18 bytes | documented |
| X4 | User scales | `03 3B` (443) | `I` (`49`), space | one tune byte, then 72 bytes each for user scales 1 and 2 of Mono, Dual and Triple Pitch | documented |
| X5 | All | — | U01 to U00, tables A to D, system setup, user scales, as the messages above in that order | — | documented |
| X6 | Bank change (received) | `00 0D` (13) | `U` (`55`), space, the version (two bytes, 1 and 0) | the bank 1–4 | documented; the format byte is printed as binary `7E` and hex `7C` |

With the memory number set to All on the panel, X1 goes out for every user program, and X2 for every bank (documented).

### System exclusive: dump requests (received)

Every request is `F0 43 2n 7E`, the header `LM  8A21`, the name, an optional number and `F7`, with no count or
checksum.

| ID | Request | Name and number | Answer | Tag |
|---|---|---|---|---|
| R1 | One user program | `M`, then the program 1–100 | X1 | documented |
| R2 | One bank's table | `T`, then the bank 1–4 | X2 | documented |
| R3 | System setup | `S`, space | X3 | documented |
| R4 | User scales | `I`, space | X4 | documented |
| R5 | All | named in the text; bytes not given | X5 | documented (that it exists) |

### Not used

Pitch bend, aftertouch, song position and select, tune, start and stop, local, all notes off, active sensing and reset
(documented: the chart).

## Where the unit differs from the documents

Nothing was tried on a unit. The bank-change message's format byte is printed as `01111110` with the hex `7C`; the
binary is `7E` (documented). The service manual's system setup and bank change carry software version 1.0, while the
public F image is labelled 1.4 (documented; reported).
