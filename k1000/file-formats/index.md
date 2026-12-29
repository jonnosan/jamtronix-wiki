# Kurzweil 1000 series: file and filesystem formats

What the units store and how. Nothing is on removable media; user data goes out over MIDI.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 24 KB user area | user programs and settings | panel; MIDI librarians | reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)) |
| M2 | SETUP EPROMs | factory programs, keymaps, soundfiles, waves, maps, tunings | chip swap | reported |
| M3 | Wave ROMs | samples | chip swap | reported |

## Formats

From [yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md), checked
there against factory data (reported).

### SETUP container

All rows: reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)), unless a row says otherwise.

| ID | Field | Value |
|---|---|---|
| S1 | Signature | "SROM" at the start |
| S2 | Blocks | a block's length is stored at `+0x20` as a negative long; a zero long ends the chain |
| S3 | Objects | tagged by a first byte `0x40`–`0x58`; length a long at `+4` for tag `0x40`, fixed for some tags, else a word at `+2`, rounded to even |
| S4 | Object types | `0x50` program, `0x51` layer, `0x46` keymap, `0x45` soundfile, `0x44` LFO and waveshapes, `0x47` program maps, `0x4B` tunings, `0x4D` velocity curves, `0x42` tables (`0x420D` DIAGOB, for the tests) |
| S5 | Chain | program → layer (byte 0 = keymap) → keymap (`+0x10` soundfile, name at `+0x20`, then a key table) → soundfile (32-byte entries) |
| S6 | Soundfile entry | root key, tuning in cents, start, alternate start, loop, end (32-bit each, two addresses a sample), two self-relative pointers |
| S7 | Checksum | each chip's last two bytes: a 16-bit sum of the rest |

### Wave ROM

All rows: reported ([yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md)), unless a row says otherwise.

| ID | Field | Value |
|---|---|---|
| W1 | Bank | three chips X, Y, Z; each address gives two samples: X with one nibble of Z, Y with the other |
| W2 | Sample | 12-bit sign-magnitude (bit 11 the sign) |
| W3 | Rate | about 30.2 kHz, from the factory sine waves |
