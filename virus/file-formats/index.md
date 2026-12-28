# Access Virus: file and filesystem formats

What user data the Virus stores and how. How a dump travels is in [midi-documented.md](https://wiki.jamtronix.com/virus/midi-documented/index.md#dumps-and-requests).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed SRAM, 128 KB | the RAM single banks, the multi bank, global settings, edit buffers | the panel; SysEx dumps | reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/access/acvirus.cpp)); the contents documented |
| M2 | Flash, 512 KB | the OS, the DSP program, ROM sound banks and the demo song | OS update files only | documented; size reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |

There is no disk or card. Everything a user saves leaves the unit as SysEx.

## Formats

### Single

| ID | Bytes | Contents | Tag |
|---|---|---|---|
| S1 | 0–127 | page A parameters, in parameter-number order (bank select 0, then the oscillators from 17) | documented |
| S2 | 128–255 | page B parameters | documented |
| S3 | 240–249 | the name: page B parameters 112–121, ten ASCII characters 32–127 | documented |

The parameter list itself is in each manual's appendix; it is not copied here.

### Multi

256 bytes in a special order given by the manual's multi dump table; not restated (documented).

### Flash preset banks

Singles at `0x50000` + bank × `0x8000` + program × 256 in a 512 KB image, multis at `0x48000` (reported: [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/axel/virusLib/romfile.cpp)).
A byte inside a single gives the OS generation it was made for: `00` A, `06` B, `07` C (reported: [The Usual Suspects](https://theusualsuspects.io/technical/osirus-c)).
