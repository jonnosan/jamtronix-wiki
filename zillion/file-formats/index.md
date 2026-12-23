# Future Retro Zillion: file and filesystem formats

What user data the device stores. The firmware is in [boot-and-firmware.md](https://wiki.jamtronix.com/zillion/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Non-volatile memory | one setup (every mode's four slots and sources) and user scales 17–99 | Save Everything (Playback, +, +); recalled at power-on | documented |

Edits are lost at power-off unless saved (documented). There is no card, and no SysEx dump is documented, so nothing
leaves the unit.

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | User scale | 8 notes, each a pitch; scales 17–99 | documented (contents); not decoded |
| F2 | Setup | tempo, swing, direction, loop, transpose, scale choice (four slots each), the melody/rhythm/velocity/theme sources, the parity types, MIDI channels, sync | documented (contents); not decoded |
