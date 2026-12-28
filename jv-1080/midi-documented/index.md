# Roland JV-880 and JV-1080: documented MIDI implementation

What Roland documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | JV-1080 owner's manual, with its MIDI implementation (version 1.00) and chart, [Roland](https://static.roland.com/assets/media/pdf/JV-1080_OM.pdf) | the JV-1080's SysEx, address map, bank select | documented |
| R2 | JV-880 owner's manual, 1992, with its MIDI implementation (version 1.00), [Roland](https://static.roland.com/assets/media/pdf/JV-880_OM.pdf) | the JV-880's SysEx, address map, bank select | documented |

Details in [sources.md](https://wiki.jamtronix.com/jv-1080/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | Header | `F0 41 dev mdl cmd`: `41` Roland; `dev` the device ID, the unit number (System, MIDI) minus 1, so the default 17 is `10`; `mdl` `46` for the JV-880, `6A` for the JV-1080; `cmd` `11` RQ1 or `12` DT1 | documented |
| V2 | Addresses and sizes | four 7-bit bytes each, most significant first; an address is a base (the tables below) plus offsets | documented |
| V3 | Split values | some parameters wider than seven bits are sent as two bytes, high nibble first (marked in the tables) | documented |
| V4 | Checksum | 128 minus the remainder of (address + data or size bytes) ÷ 128 | documented |
| V5 | Gate | System, MIDI: the Exclusive receive switch must be on | documented |
| V6 | GS | only the GS scale-tune parameter (model `42`) is taken; with device ID `7F` it is taken whatever the unit number | documented |

## Messages

### Roland exclusive

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | RQ1: `F0 41 dev mdl 11 aa bb cc dd ss tt uu vv sum F7` | asks for the data at an address and size; the unit answers with DT1. Received only: neither unit sends RQ1 | R1, R2 | documented |
| E2 | DT1: `F0 41 dev mdl 12 aa bb cc dd data… sum F7` | writes data at an address; sent by the unit in answer to RQ1 and by its bulk dump | R1, R2 | documented |
| E3 | JV-880 example: `F0 41 10 46 12 00 00 10 0D 06 5D F7` | reverb type of the temporary performance to Delay | R2 | documented |
| E4 | JV-1080 example: `F0 41 10 6A 12 01 00 00 28 06 51 F7` | the same on the JV-1080 | R1 | documented |

### JV-880 base addresses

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

Parameters marked in the manual as for the JV-80 do nothing on the JV-880 (documented).

### JV-1080 base addresses

| ID | Start | Data | Tag |
|---|---|---|---|
| B1 | `00 00 00 00` | system | documented |
| B2 | `01 00 00 00` | temporary performance | documented |
| B3 | `02 00 00 00` to `02 0F 00 00` | performance-mode temporary patches, parts 1–16; part 10's slot `02 09 00 00` is the temporary rhythm setup | documented |
| B4 | `03 00 00 00` | patch-mode temporary patch | documented |
| B5 | `10 00 00 00` to `10 1F 00 00` | user performances 01–32 | documented |
| B6 | `10 40 00 00` and on | user rhythm setups | documented |
| B7 | `11 00 00 00` to `11 7F 00 00` | user patches 001–128 | documented |
| B8 | `20 00 00 00` to `20 1F 00 00` | DATA card performances 01–32, followed by the card's patches and rhythm setups | documented |

### Bank select and program change

| ID | Unit | Rule | Tag |
|---|---|---|---|
| P1 | JV-880 | bank select MSB only (LSB ignored): `50` (80) user, `51` (81) preset; held until the next program change; ignored when the system's program bank select switch is off | documented |
| P2 | JV-1080 | MSB `50`–`54` (80–84) with LSB: user, presets A–D, DATA card, PCM card, and the expansion boards A–D (each in two halves of 128) | documented |
| P3 | both | in performance mode a bank select and program change on a part's channel choose that part's patch; on the control channel they choose the performance | documented |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | notes, pitch bend, channel and key aftertouch | play; each switchable in System | R1, R2 | documented |
| C2 | controllers: modulation, breath, foot, volume, pan, expression, hold, portamento, and the assignable ones | as routed by the patch; each switchable | R1, R2 | documented |
| C3 | RPN | pitch-bend sensitivity, fine and coarse tune | R1, R2 | documented |
| C4 | GM mode (JV-1080 only) | a General MIDI sound module, chosen on the panel (SHIFT + PERFORM); Preset D is the GM sound set | R1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit, and no other source reports a difference.
