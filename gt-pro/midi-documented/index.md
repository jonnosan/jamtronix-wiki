# Boss GT-Pro: documented MIDI implementation

What Boss documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Boss, GT-PRO MIDI Implementation, version 1.00, 1 Apr 2005 ([roland.com](https://static.roland.com/assets/media/pdf/GT-PRO_MI.pdf)) | every message and the address map |
| R2 | Boss, GT-PRO owner's manual (2005), chapters 7 and 9 and the chart ([roland.com](https://static.roland.com/assets/media/pdf/GT-PRO_OM.pdf)) | MIDI settings, bulk dump and load, USB |

Details in [sources.md](https://wiki.jamtronix.com/gt-pro/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Header | `F0 41 dev 00 00 0B cmd …`: Roland, device ID 00–1F (shown 1–32), model ID `00 00 0B` | documented |
| N2 | Addresses and sizes | four 7-bit bytes each | documented |
| N3 | Checksum | Roland's: the sum of address and data bytes plus the checksum is a multiple of 128 | documented (Roland's usual rule in R1) |
| N4 | Rules | one parameter per DT1 packet for individual edits; multi-byte parameters in one packet; no first address marked `#`; no odd address for Quick FX data or the program map | documented |
| N5 | Bulk | received only while the System MIDI Bulk Load screen waits for it | documented |
| N6 | USB | the GT-PRO sends and receives the same MIDI over USB as over DIN | documented |

## Messages

### Channel and real-time messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Program change 0–127 | selects a patch through the current program change map | R1 | documented |
| D2 | CC 0 values 0–3 | picks one of four program change maps (MIDI Map Select set to Prog); 4 and above ignored; CC 32 ignored | R1 | documented |
| D3 | CC 1–31, 64–95 | assign sources in patches | R1 | documented |
| D4 | Clock | received; the sync clock setting chooses auto or internal | R1 | documented |
| D5 | Active sensing | watched once seen: after 400 ms of silence the display reports MIDI off line | R1 | documented |
| D6 | Sent | CC 0 and program change on patch change when PC Out is on; CCs from the pedals and switches; Start and Stop | R1 | documented |
| D7 | MMC | Play (`02`) and Stop (`01`) sent, `F0 7F 7F 06 cc F7` | R1 | documented |
| D8 | Identity | request `F0 7E dev 06 01 F7` (or broadcast 7F); reply `F0 7E dev 06 02 41 0B 02 00 00 00 00 00 00 F7` | R1 | documented |

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | RQ1 `F0 41 dev 00 00 0B 11 aa bb cc dd ss tt uu vv sum F7` | request size ssttuuvv from address aabbccdd; received only | R1 | documented |
| X2 | DT1 `F0 41 dev 00 00 0B 12 aa bb cc dd … sum F7` | data, sent and received | R1 | documented |

### Address map

| ID | Address | Block | Source | Tag |
|---|---|---|---|---|
| A1 | `00 00 00 00` | tuner pitch, tuner out | R1 | documented |
| A2 | `01 00 00 00` | output select, main and sub global EQ, total NS and reverb, output channel, USB/digital levels | R1 | documented |
| A3 | `01 02 00 00` | system: contrast, input select (guitar or USB), input level and presence, patch change mode, preamp mode, patch extent, pedal and CTL functions | R1 | documented |
| A4 | `01 04 20 00` | MIDI: receive channel, omni, transmit channel, device ID, sync clock, PC out, pedal CC outs, map select | R1 | documented |
| A5 | `01 04 30 00` | program change maps: 4 × 128 entries, two bytes each, to U1-1 … P40-10 | R1 | documented |
| A6 | `01 05 00 00` | meter point | R1 | documented |
| A7 | `01 10 00 00` | the system preamp (used when preamp mode is System) | R1 | documented |
| A8 | `02 01 00 00` | manual mode pedal assignments | R1 | documented |
| A9 | `03 00`–`03 05` | Harmonist user scales, Auto Riff user phrases, custom amp, speaker, OD/DS and wah types | R1 | documented |
| A10 | `04`, `05` | Quick FX settings: user, ROM | R1 | documented |
| A11 | `08 00`–`09 47` | user patches U1-1 to U20-10 (200) | R1 | documented |
| A12 | `0A 00`–`0B 47` | preset patches P21-1 to P40-10 (200) | R1 | documented |
| A13 | `0C` | temporary patch, for bulk | R1 | documented |
| A14 | `0D` | temporary patch, for one parameter at a time | R1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit.
