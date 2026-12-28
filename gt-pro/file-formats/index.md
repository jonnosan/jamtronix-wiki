# Boss GT-Pro: file and filesystem formats

What user data the GT-PRO stores and how. The messages that move it are in [midi-documented.md](https://wiki.jamtronix.com/gt-pro/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory (type not known) | 200 user patches, the user Quick FX, user scales and phrases, custom types, system and MIDI settings | the panel; SysEx; the editor over USB | documented (contents) |
| M2 | Bulk dump | system, Quick FX and user patches, as DT1 messages | System, MIDI Bulk Dump; received in Bulk Load | documented |

## Formats

### Patch (at `08 pp 00 00` user, `0A pp 00 00` preset, `0C` and `0D` temporary)

Each patch is one address block: effect on/off and types, preamp channels A and B, speaker, the chain order (14 bytes),
the 16-character name, assigns, pedal settings and levels; every field's address, size and range is in Boss's
[MIDI implementation](https://static.roland.com/assets/media/pdf/GT-PRO_MI.pdf), Table PATCH (documented). Not
restated here.

### Other records

| ID | Record | Address | Tag |
|---|---|---|---|
| R1 | Quick FX: user and ROM, with a 12-byte name each | `04`, `05` | documented |
| R2 | Harmonist user scales | `03 00` | documented |
| R3 | Auto Riff user phrases | `03 01` | documented |
| R4 | Custom amp, speaker, OD/DS, wah | `03 02`–`03 05` | documented |
| R5 | System, MIDI and program maps | `01 xx` | documented |

The editor's own patch files were not examined.
