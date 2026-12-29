# DigiTech Studio Vocalist: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | not known (battery-backed RAM is likely) | 99 user programs and the song lists | panel; MIDI dump | documented (what is held); inferred (the medium) |
| M2 | program EPROM | 99 factory programs | read only | documented (the factory programs); inferred (where) |

No removable medium: programs leave the unit only as a MIDI dump.

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Program | not decoded; its edit parameters are detune, vibrato, time, scoop, mix, harmony and name | documented (the parameters) |
| R2 | Program dump | not decoded; it accepts dumps from the VHM5 and Vocalist II, so it reads their format too | documented (the compatibility) |
