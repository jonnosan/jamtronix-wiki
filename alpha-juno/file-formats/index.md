# Roland Alpha Juno-1 and Alpha Juno-2: file and filesystem formats

What user data the Alpha Juno stores and how. The messages that carry it are in
[midi-documented.md](https://wiki.jamtronix.com/alpha-juno/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM, 2 KB (TC5517APL) | 64 memory tones (M-11 to M-88), the tune/function and MIDI settings, the chord memory | panel, SysEx, tape | documented |
| M2 | EPROM | 64 preset tones (P-11 to P-88), read only, copied to memory by [K3](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#K3) | read only | documented |
| M3 | Tape | the 64 memory tones, through the save and load jacks; save, verify and load | DATA TRANSFER with NUMBER 3, 4, 5 | documented |
| M4 | M-64C cartridge (JU-2) | 64 more tones | the CARTRIDGE group button | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#acc)) |

## Formats

### Tone record

All rows: documented (the MIDI implementation, bulk dump tone format), unless a row says otherwise.

| ID | Item | Value |
|---|---|---|
| B1 | Size | 32 bytes a tone, sent as 64 nibbles, low nibble first |
| B2 | Layout | the 7-bit parameters and the switch fields are packed together: switch bits b0–b22 hold the envelope modes, the three waveforms, range, sub and noise level, HPF and chorus, and the chorus rate has its own byte; the bit map is in the owner's manual's tone data table, read here from an OCR and not restated bit by bit |
| B3 | Bulk dump | four tones a BLD message, from the program number given, through the memory group |
| B4 | Tone name | APR carries it as ten codes in Roland's 64-character table; whether the 32-byte record holds it too is not stated (not known) |

### Tape

Not decoded.
