# MFB Tanzbär (mk1): file and filesystem formats

What user data the unit keeps and how it moves. The dump message is in [midi-documented.md](https://wiki.jamtronix.com/tanzbar/midi-documented/index.md#T5).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Internal memory, kept at power-off (type not known) | 144 patterns (sets A–C, three banks of 16 each); the global settings | the panel | documented (contents); medium not known |
| M2 | SysEx bank dump | the 16 patterns of the current bank | Shift + Dump (step 9) to send; any time to receive | documented |
| M3 | Factory patterns | set A: banks 1 and 2 by Yapacc, bank 3 the patterns of MFB's earlier Kult drum machine | the panel; restored only by a dump | documented |

## Formats

### Bank dump

114,848 bytes for one bank of 16 patterns (documented: the manual warns MIDI-OX users the received file must be
exactly that size). That is 7,178 bytes a pattern if the patterns are equal (inferred). A pattern holds per-step
trigger, accent, bend, flam, the per-step settings of every knob of its instrument, the track lengths, shuffle, scale,
measure and mutes (documented: what the manual says is stored with a pattern), which is why it is large. The byte layout
is not published and is not known to have been decoded.
