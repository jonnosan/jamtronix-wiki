# Novation Bass Station: file and filesystem formats

What the Rack stores. The SysEx dumps that carry it are in [midi-undocumented.md](https://wiki.jamtronix.com/bass-station/midi-undocumented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Rack: 2 KB EEPROM, CPU data `0x8000`–`0x87FF` | 60 user programs (40–99) and the settings | WRITE on the panel; SysEx | documented (what is kept); code |
| M2 | Rack: program ROM | 40 factory programs (0–39), 34 bytes each from `0x0C00` | read-only | documented (the number); code (12 compared with its dump) |
| M3 | Keyboard | 7 memories | panel; SysEx | documented |
| M4 | Super | 50 programs in ROM, 150 in RAM | panel; SysEx | documented |

There is no card or disk.

## Formats

### The Rack's program

34 bytes, the same in ROM, EEPROM, the edit buffer (`0x00C0`) and the SysEx data. The layout is reported by
[Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack); bytes 9, 10, 12–21 and 25 were also checked here by sending their controllers (code, v1.5 run in an
emulator). Knob bytes run from 0 to 255; two-way knobs have their centre at `80`.

| ID | Byte | Holds | Tag |
|---|---|---|---|
| B1 | 0 | portamento | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B2 | 1, 2 | oscillator 2 detune (two-way), semitone | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B3 | 3 | oscillator mix | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B4 | 4, 5, 6 | oscillator 1: envelope 2 depth, LFO depth, pulse width | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B5 | 7, 8 | LFO speed, delay | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B6 | 9, 10 | filter frequency (CC 105), resonance (CC 106) | code |
| B7 | 11 | filter mod depth from the LFO | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B8 | 12–16 | envelope 1: attack, decay, sustain, release, velocity (CC 108–112) | code |
| B9 | 17–21 | envelope 2: the same (CC 114–118) | code |
| B10 | 22, 23, 24 | oscillator 2: envelope 2 depth, LFO depth, pulse width | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B11 | 25 | filter mod depth from envelope 2 (CC 107 when that is the source) | code |
| B12 | 26 | high nibble: mod wheel to filter; low: mod wheel to pitch | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B13 | 27 | high nibble: aftertouch to pitch, signed; low: breath to pitch, presumed | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B14 | 28 | high nibble: aftertouch to filter, signed; low: breath to filter, presumed | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B15 | 29 | high nibble: aftertouch to envelope level; low: breath to envelope level | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B16 | 30, 31 | pitch bend range 0–12; MIDI clock rate of the LFO | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B17 | 32 | bit 7 oscillator 1 saw; bits 5–6 oscillator 2 range (16', 8', 4', 2'); bit 4 oscillator 2 saw; bit 3 filter mod source; bit 2 12 dB; bits 0–1 LFO shape (random, triangle, saw) | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| B18 | 33 | bit 6 oscillator sync; bits 4–5 triggering; bits 2–3 and 0–1 pulse width source of oscillators 1 and 2 | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |

### Settings

User program *p* is at EEPROM offset (*p* − 40) × 34. The settings follow, at `0x07F8`; the "all" dump carries the first six.

| ID | Offset | Setting | Tag |
|---|---|---|---|
| E1 | `0x07F8` | bit 0: poly mode | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| E2 | `0x07F9`, `0x07FA` | CV/Gate type, channel | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| E3 | `0x07FB`, `0x07FC` | MIDI transmit, receive channel | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| E4 | `0x07FD` | program number | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)) |
| E5 | `0x07FE`, `0x07FF` | CV In scale and offset trim, probably set at the factory. Not in the "all" dump, so a dump doesn't back them up | reported ([Lemus](https://github.com/lemus-dev/lemus/tree/main/machines/bsrack)); code (the dump's length) |
