# Roland U-220 and U-110: documented MIDI implementation

What Roland documents, restated in our own words. Nothing was tried on a unit.

## Sources

The owner's manuals' MIDI implementation sections (U-220: [manualslib.com](https://www.manualslib.com/manual/693258/Roland-U-220.html);
the U-110's, which editors found incomplete), as restated and checked by the
[Edisyn editors](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu220) and the U-220 emulator's authors
([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)). Details in [sources.md](https://wiki.jamtronix.com/u-220/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 41 dd mm cc …`: Roland `41`, device ID, model `2B` (U-220) or `23` (U-110), command | documented; reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |
| V2 | Device ID | 17 (`10`) from the factory on the U-220 | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| V3 | Commands | `11` RQ1 (request: 3-byte address, 3-byte size), `12` DT1 (data: 3-byte address, up to 128 bytes) | documented |
| V4 | Checksum | over address and data: 128 minus (sum mod 128), 0 when that is 128 | documented |
| V5 | Big transfers | split into DT1 packets of 128 data bytes at successive addresses; a U-220 needs about 20 ms between packets | documented; the gap reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| V6 | Receive switch | the U-220 takes SysEx only with Rx SysEx on (Edit, Setup, MIDI) | reported |
| V7 | Control channel | 16 from the factory; each part has its own receive channel | reported ([U220-Emulator](https://github.com/rjburrows/U220-Emulator)) |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | notes, bend, pressure, CC on a part's channel | play the part | manual | documented |
| D2 | program change on the control channel | selects a patch (Part Change On or Direct) | manual | documented; reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu220)) |
| D3 | RQ1 / DT1 to the U-220's map | setup, patches, timbres, rhythm setup; answered with DT1 | manual | documented |
| D4 | DT1 to `10 1n 00` (U-220) | the temporary timbre of part n+1; tone media at `+18`, tone number at `+19`; takes effect from the next note | manual | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| D5 | Bulk dumps (U-220 Data, Bulk: All, Setup, Temp, Memory) | DT1 packets; All is 247 packets, 33,398 bytes | manual | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| D6 | U-110 parameters `00 01 00`–`00 01 1C` | patch name (nibbles), output mode (0–49), chorus and tremolo rate and depth | manual, completed by Edisyn | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |
| D7 | U-110 parameters `00 1n 00`–`00 1n 19` | part n+1: output, channel, tone media and number, bend, key range, level, sensitivities, envelope, pitch, LFO, program change map, detune | manual, completed by Edisyn | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |

## Where the unit differs from the documents

| ID | Item | Tag |
|---|---|---|
| W1 | the U-110 does not answer a request for one stored patch; an editor selects it, then reads the working patch | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110)) |
| W2 | while a timbre is being edited, the U-220 will not change patch on a received message | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu220)) |
| W3 | a single patch and one part of a bulk dump look the same on the wire, so a receiver can't tell them apart | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu220)) |
| W4 | a tone change for a card tone is dropped silently when the card is not in | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/SYSTEM-DESIGN.md), on the U-110) |
