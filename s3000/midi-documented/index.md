# Akai S3000 family: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | Akai's S2800/S3000/S3200 MIDI system exclusive document, read through Frank Neumann's transcription of 5 Feb 2002 on [lakai](https://lakai.sourceforge.net/docs/s2800_sysex.html), which says it is unverified | the S3000 messages | documented |
| R2 | Akai's S1000 SysEx document ([lakai](https://lakai.sourceforge.net/docs/s1000_sysex.html)); the S3000 is meant to support most of it | the base set | documented |

Details in [sources.md](https://wiki.jamtronix.com/s3000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 47 cc ff 48 …`: Akai `47`, exclusive channel `cc`, function `ff`, model `48`, the same model byte as the S1000. Functions special to the S3000 start at `20` | documented |
| V2 | Extended request | 13 bytes: the header, a 14-bit item number (two bytes, low first), a selector byte, a 14-bit byte offset, a 14-bit byte count, `F7` | documented |
| V3 | Post-change flags | in the item number's high byte: bit 13 holds back the screen update, bit 12 holds back recalculation. With bit 12 set, the unit may be left in an undefined state until the same parameter is sent again with it clear | documented |
| V4 | Data | low nibble, then high nibble, as on the S1000 | documented |
| V5 | Intent | anything done from the panel should be possible by SysEx; some functions are not covered, and some changes need an internal function run afterwards (for instance a re-sort after renumbering programs) | documented |

## Messages

### Extended header access (S3000)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | `27` / `28` | request / send bytes of a program header | R1 | documented |
| E2 | `29` / `2A` | the same for a keygroup | R1 | documented |
| E3 | `2B` / `2C` | the same for a sample header | R1 | documented |
| E4 | `2D` / `2E` | the same for effects and reverb: selector 0 effect header, 1 effect assign, 2 effect entry, 3 reverb assign, 4 reverb entry | R1 | documented |
| E5 | `2F` / `30` | the same for the cue list: selector 0 header, 1 a cue event | R1 | documented |
| E6 | `31` / `32` | the same for the take list (S3200 hard-disk recording): selector 0 header, 1 a take | R1 | documented |
| E7 | `33` / `34` | miscellaneous data: the selector picks bytes, words, double words, time codes, names or flag sets | R1 | documented |
| E8 | `35` / `36` | a volume list entry | R1 | documented |
| E9 | `37` / `38` | a hard-disk directory entry: entries 0 to 509, selector 0–6 for volume, program, sample, cue list, take list, effects file, drum file; 24 bytes | R1 | documented |

### Inherited from the S1000

The whole S1000 set (`00`–`16`, `1D`): status, name lists, whole headers, sample packets, deletes and SETEX
([S1000 family](https://wiki.jamtronix.com/s1000/midi-documented/index.md#messages)) (documented: R1, R2).

### Models

| ID | Model | Difference | Source | Tag |
|---|---|---|---|---|
| E10 | S2800 | two individual outputs in the output codes | R1 | documented |
| E11 | S3000 | eight outputs | R1 | documented |
| E12 | S3200 | a second filter chip, reverb setups, and output codes for reverb | R1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit here. Notes from others:

| ID | The document | Reported | Tag |
|---|---|---|---|
| X1 | the sample request's count and first-byte fields | look like typing slips in Akai's printout | reported ([lakai](https://lakai.sourceforge.net/docs/s2800_sysex.html)) |
| X2 | cue and take list writes | appear to carry nibbled data fields the printout leaves out | reported ([lakai](https://lakai.sourceforge.net/docs/s2800_sysex.html)) |
| X3 | functions `20`–`26` | not described | documented (absent from R1) |
| X4 | an extended request past the last item | on an S3000XL it returns the previous request's data, not an error ([S3000XL family](https://wiki.jamtronix.com/s3000xl/midi-undocumented/index.md#messages)); not known for the S3000 | reported ([lentferj/s3ked](https://github.com/lentferj/s3ked/blob/main/docs/RESOLUTION_NOTES.md)) |
| X5 | SysEx control of every parameter | the CD3000 was to gain it in software 1.3 | reported ([Sound On Sound](https://www.muzines.co.uk/articles/akai-cd3000/10709)) |
