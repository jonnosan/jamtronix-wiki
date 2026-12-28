# Roland MKS-70: file and filesystem formats

What user data the MKS-70 stores and how. The messages are in [midi-documented.md](https://wiki.jamtronix.com/mks-70/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 8 KB on the assigner board (6000–7FFF) | 64 patches A1–H8, tones 1–50, MIDI functions | panel, SysEx | documented (contents); reported, size ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| M2 | ROM A | preset tones 51–100 | read only | documented (preset tones); inferred (where) |
| M3 | M-64C cartridge (2000–3FFF) | 64 patches, 50 tones, the MIDI functions; JX-10 cartridges load without the MIDI functions; the JX-8P's M-16C tones load | cartridge button, protect switches | documented; address reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_jx8p.cpp)) |
| M4 | Vecoven flash module | 16 or 32 banks, each a copy of the internal memory; a bank is written back when another is chosen (dirty shown by a dotted I) | VALUE then a bank | reported ([flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)) |

## Formats

### BLD dumps

| ID | Item | Value | Tag |
|---|---|---|---|
| B1 | Patch | one BLD message a patch, 64 in order, the internal memory only | documented |
| B2 | Tone | one BLD message a tone, tones 1–50, internal only | documented |
| B3 | Values | 7-bit, one parameter a byte, in the order of the parameter lists | documented |

### Flash

Erased in 4 KB sectors; the internal RAM is a working copy of the chosen bank, so a bulk load lands in RAM first
(reported: [flash manual](https://www.vecoven.com/superjx/downloads/files/SuperJX-flash.pdf)).
