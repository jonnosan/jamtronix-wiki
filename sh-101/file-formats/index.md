# Roland SH-101: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/sh-101/boot-and-firmware/index.md); the SH-101 has no MIDI or other data port, so no dump travels anywhere.

## Storage

| ID | Medium | Holds | How it is reached | Tag |
|---|---|---|---|---|
| S1 | The 80C49's internal RAM, battery-backed | one sequence of up to 100 steps, at RAM `1B`–`7F` | only from the keyboard in LOAD; no dump or load from outside | documented (sequence, batteries, keyboard only); reported (the addresses: [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled)) |

The batteries keep the sequence when the power switch is off: three cells are enough for that, six run the unit. With
the adaptor in use the batteries stay in as back-up; cells changed within one minute keep the sequence (documented).
There is no patch memory: the sound is the panel's settings.

## Formats

Not decoded. Rests and ties (LEGATO) are stored as steps of their own: a longer note costs more steps (documented); how
a step's byte is laid out is not known here.
