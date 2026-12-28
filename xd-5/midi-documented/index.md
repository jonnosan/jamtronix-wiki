# Kawai XD-5: documented MIDI implementation

What Kawai documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI chapters, the "MIDI for the advanced user" pages and the implementation chart (version 1.0, August 1990) of
Kawai's [XD-5 owner's manual](https://archive.org/details/manual_XD5_OM_KAWAI_EN). Details in [sources.md](https://wiki.jamtronix.com/xd-5/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Frame | `F0 40 0n ff 00 06 s1 s2 data… F7` | documented |
| N2 | `40` | Kawai | documented |
| N3 | `0n` | the MIDI channel, `n` = 0–15 | documented |
| N4 | `ff` | function number | documented |
| N5 | `00` | group: synthesizer | documented |
| N6 | `06` | model: XD-5 | documented |
| N7 | `s1`, `s2` | subcommands; for a dump request their values and the function number come from a table | documented; the table is only partly legible in the copy read |
| N8 | Receive switch | SYSTEM's RCV EXCL turns SysEx reception on or off | documented |

## Messages

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 40 00 30 00 06 00 00 F7` | program changes select internal patches (function `30`) | documented |
| X2 | `F0 40 00 30 00 06 02 00 F7` | program changes select card patches; the unit sends X1 or X2 when the INT/EXT key is pressed | documented |
| X3 | dump requests | one single (internal or card), with subcommands that include `00`, `03` and `40`–`4F` in the legible part of the table | documented; not fully legible |
| X4 | data dumps | sent from WRITE's DATA DUMP page: one patch or the whole block of singles, kits or output patches, internal or card, or everything | documented |

### Channel messages

| ID | Message | Function | Tag |
|---|---|---|---|
| M1 | Note on | received 0–127, transmitted 24–108 by the chart; velocity received, switchable | documented |
| M2 | Note length | GATE MODE and GATE TIME in SYSTEM let a tone play its whole cycle from controllers that send no useful gate | documented |
| M3 | Program change | received and transmitted, each switchable: 0–63 single patches, 64–95 kits; internal or card by X1/X2 | documented |
| M4 | CC 7 | volume, received, switchable | documented |
| M5 | CC 100, 101, 6 | RPN 1, master fine tune, set by Data Entry | documented |
| M6 | CC 123–127 | all notes off | documented |
| M7 | Mode | omni on or off, by SYSTEM; mono ignored | documented |
| M8 | Active sensing | sent and received | documented |
| M9 | Pitch bend, aftertouch, clock, song position, local | not sent or received | documented |

## Where the unit differs from the documents

Nothing was tried on a unit.
