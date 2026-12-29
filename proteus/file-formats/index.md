# E-mu Proteus: file and filesystem formats

What user data the Proteus stores and how. The SysEx dumps are in [midi-documented.md](https://wiki.jamtronix.com/proteus/midi-documented/index.md#X1).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery-backed RAM | user presets (64; 256 on an XR), the master settings, the user tuning table, the program map | panel; SysEx | documented |
| M2 | Program EPROMs | the program, the factory presets and each sound set's instrument data | chip swap only | documented (instrument data in the program ROMs); reported (the layout) |
| M3 | Sample mask ROMs | 4 MB of samples a sound set | the sound chip only | documented |

No card, disk or tape. Everything a user keeps goes out as SysEx.

## Formats

### Sample ROM

From [gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md),
checked there on two sound sets (reported):

All rows: reported ([gmcnaught/synthcores](https://github.com/gmcnaught/synthcores/blob/main/cores/proteus/docs/hardware-notes.md)), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| R1 | Words | 16-bit signed; word n is in chip pair n mod 4, at chip address n ÷ 4; one chip of a pair holds the high bytes |
| R2 | Header | the bytes `0100 0302 0504 0706` first, then an ID text (each character four times), then per-chip 16-bit byte sums; the offsets are in the notes |
| R3 | Test signal | a 64-sample sine after the header, used by the diagnostics' frequency-response test |
| R4 | Samples | after the test signal, with zero padding between them |
| R5 | Sample table | in the program EPROMs: 16-byte records of start, end, loop start, loop end. XR 2.00 at `0x112EE` (194 records); 2.30 at `0x18A12` (283) |

### Preset data

A preset travels as one SysEx block of 14-bit words with a checksum ([X2](https://wiki.jamtronix.com/proteus/midi-documented/index.md#X2)); its parameter list is
in the manual's Preset Parameters table. In 2.05 the block is 128 words, preset names are 11 characters and
instrument names 12 ([W7](https://wiki.jamtronix.com/proteus/midi-documented/index.md#W7), [W11](https://wiki.jamtronix.com/proteus/midi-documented/index.md#W11), code). The byte layout in RAM is not
decoded.
