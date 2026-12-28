# Roland JP-8080: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

Roland, JP-8080 owner's manual, appendix: MIDI implementation (model JP-8080, version 1.00), parameter address map and MIDI implementation chart ([Roland](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf)). The JP-8000's own manual ([Roland](https://static.roland.com/assets/media/pdf/JP-8000_OM.pdf)) is a scan without text and was not read; the JP-8080 map marks the JP-8000-only parameters. Details in [sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 41 dev 00 06 cmd …` : Roland `41`, device ID, model ID `00 06` (the JP-8000 has the same model ID) | documented |
| N2 | Device ID | `10`–`1F`, factory `10`; two JP-8080s on one line are told apart by it | documented |
| N3 | Commands | `11` RQ1 (data request: four address bytes, four size bytes), `12` DT1 (data set: four address bytes, then data) | documented |
| N4 | Checksum | Roland's: the address and data bytes summed, the result's low seven bits subtracted from 128 | documented |
| N5 | Split bytes | parameters marked in the map are 8-bit values sent as two bytes (`00` or `01` for the top bit, then the low seven); both must arrive together | documented |
| N6 | JP-8000 parameters | addresses shown as unused in the JP-8080 map are JP-8000-only and ignored by the JP-8080 | documented |
| N7 | Rx Exclusive SW | MIDI IN ignores SysEx when it is off; REMOTE KBD IN always takes SysEx, though only for the part PANEL SELECT picks | documented |

## Messages

### Address map

| ID | Start address | Area | Source | Tag |
|---|---|---|---|---|
| A1 | `00 00 00 00` | system: system parameters (25 bytes: performance bank and number, control channel, power-up mode, MIDI sync source, local, Tx/Rx edit mode and switch, program change mode, master tune, pattern and motion settings, remote keyboard channel), motion setup at `00 00 20 00`, Tx/Rx assignments at `00 00 30 00` | address map 4-1 | documented |
| A2 | `01 00 00 00` | the temporary performance (its common part and the upper and lower patches) | 4-2 | documented |
| A3 | `02 00 00 00` | user patches U:A11–U:B88 | 4-4 | documented |
| A4 | `03 00 00 00` | user performances U:11–U:88 | 4-5 | documented |
| A5 | `09 00 00 00`, `0A 00 00 00` | motion control data, sets A and B | 4-6 | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 41 dev 00 06 11 aa bb cc dd ss ss ss ss sum F7` | RQ1: the unit answers with DT1 if the address and size make sense, otherwise nothing | implementation | documented |
| X2 | `F0 41 dev 00 06 12 aa bb cc dd <data> sum F7` | DT1: set parameters; sent by the unit for dumps and, in Tx/Rx Edit MODE2, for panel moves | implementation | documented |
| X3 | `F0 7E dev 06 01 F7` | Identity Request | implementation | documented |
| X4 | `F0 7E dev 06 02 41 06 01 00 01 00 02 00 00 F7` | Identity Reply: Roland, family `06 01`, number `00 01`, software revision `00 02 00 00`; its own device ID even when asked by broadcast | implementation | documented |
| X5 | Bulk dump | from the panel: ALL (user patches, performances, motions, system), PERFORM USER ALL or TEMP, PATCH USER ALL, USER A, USER B, TEMP UPPER, LOWER or both | owner's manual, chapter 10 | documented |
| X6 | JP-8000 dumps | the JP-8080 takes a JP-8000's bulk dump after a factory reset of the matching JP-8000 type; RPS patterns are not taken | chapter 10 | documented |

### Channel and real-time messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Control change | panel knobs and sliders as CCs in Tx/Rx Edit MODE1, or as SysEx in MODE2; each assignment set in the Tx/Rx table (`00 00 30 00`) | implementation | documented |
| C2 | Program change, bank select | performances and patches, per the Tx/Rx Program Change setting (off, PC, bank select + PC) | implementation | documented |
| C3 | Aftertouch, pitch bend from audio | with the voice modulator's vocal morph on, sound at VOCAL/UPPER is sent as channel pressure or pitch bend | implementation | documented |
| C4 | Clock, start, continue, stop, song position | received (chart), from MIDI IN or REMOTE KBD IN as MIDI Sync chooses; clock is not sent | chart | documented |
| C5 | Active sensing | sent about every 200 ms; when received, 400 ms of silence acts as all notes off and reset controllers | implementation | documented |
| C6 | REMOTE KBD IN | a second input: only it plays the arpeggiator and RPS, and it is handled like the front panel | owner's manual | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. A read of the JP-8000 1.05 and JP-8080 1.04 builds ([sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read)) shows how the documented messages are handled; nothing in it contradicts Roland's tables.

| ID | Point | Tag |
|---|---|---|
| W1 | The header the receiver compares is `F0 41 00 00 06 12` in the JP-8000 image (at `0x2C1A`) and `F0 41 10 00 06 12` in the JP-8080 image (at `0x4E5DB`); the receiver matches the incoming device byte against that fixed header byte (00 on the JP-8000, 10 on the JP-8080), not against the user's Device ID setting, which only sets the byte the unit transmits | code |
| W2 | Sent SysEx carries the Device ID setting (held at `0x210085`), factory `10` | code; the factory value documented |
| W3 | RQ1 is answered with DT1, so the whole address map can be read back, as documented | code |
| W4 | The model ID `00 06` is shared across the family; patch, performance, pattern, motion and system data are all written by DT1 | code |
| W5 | The running-mode parser handles note on and off, control change, program change, aftertouch, pitch bend and SysEx, and also `FF`-style meta events from standard MIDI files, used inside for RPS and pattern playback | code |
| W6 | The same DT1 framing also carries the operating-system update ([midi-undocumented.md](https://wiki.jamtronix.com/jp-8080/midi-undocumented/index.md#X3)) | code |
| W7 | REMOTE KBD and its REMOTE WAITING screen are note and controller playing only: no message reads the panel or presses its keys | code |
