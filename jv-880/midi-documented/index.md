# Roland JV-880: documented MIDI implementation

What Roland documents, restated in our own words. Nothing here was tried on a unit. The same tables sit beside the
JV-1080's in [jv-1080/midi-documented.md](https://wiki.jamtronix.com/jv-1080/midi-documented/index.md).

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | JV-880 owner's manual, 1992, with its MIDI implementation (version 1.00) and chart, [Roland](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf) | SysEx, the address map, bank select, channel messages | documented |

Details in [sources.md](https://wiki.jamtronix.com/jv-880/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Header | `F0 41 dev 46 cmd`: `41` Roland; `dev` the device ID, the unit number (System, MIDI) minus 1, so the default 17 is `10`; `46` the JV-880's model ID; `cmd` `11` RQ1 or `12` DT1 | documented |
| V2 | Addresses and sizes | four 7-bit bytes each, most significant first; an address is a base (below) plus offsets | documented |
| V3 | Split values | some parameters wider than seven bits are sent as two bytes, high nibble first | documented |
| V4 | Checksum | 128 minus the remainder of (address + data or size bytes) ÷ 128 | documented |
| V5 | Gate | System, MIDI: the Exclusive receive switch must be on | documented |
| V6 | GS | only the GS scale-tune parameter (model `42`) is taken; with device ID `7F` it is taken whatever the unit number | documented |

## Messages

### Roland exclusive

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | RQ1: `F0 41 dev 46 11 aa bb cc dd ss tt uu vv sum F7` | asks for the data at an address and size; the unit answers with DT1; received only, the unit never sends RQ1 | R1 | documented |
| E2 | DT1: `F0 41 dev 46 12 aa bb cc dd data… sum F7` | writes data at an address; sent by the unit in answer to RQ1 and by its bulk and temporary dumps | R1 | documented |
| E3 | GS DT1: `F0 41 dev 42 12 aa bb cc dd data… sum F7` | GS scale tune only | R1 | documented |
| E4 | Example: `F0 41 10 46 12 00 00 10 0D 06 5D F7` | reverb type of the temporary performance to Delay | R1 | documented |

### Base addresses

| ID | Start | Data | Tag |
|---|---|---|---|
| A1 | `00 00 00 00` | system common | documented |
| A2 | `00 00 10 00` | temporary performance | documented |
| A3 | `00 00 20 00` to `00 06 20 00` | performance-mode temporary patches, parts 1–7 | documented |
| A4 | `00 07 40 00` | temporary rhythm setup | documented |
| A5 | `00 08 20 00` | patch-mode temporary patch | documented |
| A6 | `01 …` | internal performances I01–I16, internal patches I01–I64, internal rhythm setup | documented (the entries); the exact starts not legible in the scan read, inferred from the card rows |
| A7 | `02 00 10 00` to `02 0F 10 00` | card performances C01–C16 | documented |
| A8 | `02 40 20 00` to `02 7F 20 00` | card patches C01–C64 | documented |
| A9 | `02 7F 40 00` | card rhythm setup | documented |

Parameters the manual marks as for the JV-80 do nothing on the JV-880 (documented).

### Bank select and program change

| ID | Rule | Tag |
|---|---|---|
| P1 | bank select MSB only (LSB ignored): `50` (80) internal, `51` (81) preset; held until the next program change; ignored when the system's program bank select switch is off | documented |
| P2 | in performance mode a bank select and program change on a part's channel choose that part's patch; on the control channel they choose the performance | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | notes, pitch bend, channel aftertouch | play; each switchable in System | R1 | documented |
| C2 | controllers: modulation, breath, foot, volume, pan, expression, hold, and the assignable ones | as routed by the patch; each switchable | R1 | documented |
| C3 | RPN | pitch-bend sensitivity, fine and coarse tune | R1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The 1.01 code agrees with the documents on the header, the model ID and the checksum, and
its DT1 sender builds the documented frame (code; [F2](https://wiki.jamtronix.com/jv-880/index.md#F2)). Its model check also accepts three bytes the
documents don't name: [U1](https://wiki.jamtronix.com/jv-880/midi-undocumented/index.md#U1).
