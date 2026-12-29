# DigiTech VHM5 Vocalist: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | user memory, type not stated (battery-backed RAM is likely) | programs 1–128, their song lists, the Utility settings | panel; MIDI dump | documented (what is held); inferred (the medium) |
| M2 | program EPROM | factory programs 129–256 | read only; they can be edited but not stored over | documented (the programs); inferred (where) |

No removable medium: programs leave the unit only as a MIDI dump.

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Program | not decoded; holds a title, four variations each with its own title and harmony (scalic, chordal, vocoder or pitch correct and their settings), the start-up key, harmony mute, detune, harmony volumes, vibrato, pitch randomise, portamento and a song list | documented (the contents) |
| R2 | Song list | up to 32 steps, each a variation and a key or root | documented (the contents) |
| R3 | Program dump | SysEx, one program or all; not decoded | documented (that it exists) |
