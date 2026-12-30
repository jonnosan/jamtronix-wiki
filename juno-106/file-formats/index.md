# Roland Juno-106: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/juno-106/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files. This
file is the data once it is off the wire or off the tape.

## Storage

All rows: documented (owner's manual), unless a row says otherwise.

| ID | Medium | Holds | Reached by |
|---|---|---|---|
| S1 | battery-backed static RAM, 2 KB (TC5517APL or MB8416) | 128 patches, groups A and B, banks 1–8, patches 1–8 | the panel; MEMORY PROTECT (rear) must be off to write. Part from the service notes (documented); size inferred from the part |
| S2 | cassette tape | one bank group (64 patches) at a time, recorded twice | SAVE, VERIFY and LOAD with the TAPE jacks |
| S3 | MIDI | one patch or the panel at a time, as it is selected ([X1](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#X1), [X2](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#X2)) | function III; no bulk dump and no request |

## Formats

### Patch record

A patch as it appears on the wire is 18 values, the parameter numbers 0–17 in order: 16 slider values 0–127 and two
switch bytes. The field table is [P1](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#P1)–[P18](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#P18) and
[B1](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#B1)–[B9](https://wiki.jamtronix.com/juno-106/midi-documented/index.md#B9) (documented: owner's manual; the order inferred).

The bender's sensitivities, portamento, assign mode and volume are not in the patch: the owner's manual marks the
stored settings as those under the red line on the panel (documented: owner's manual, page 7).

### How patches sit in RAM

Not decoded. 128 × 18 bytes is 2,304, more than the 2 KB part holds, so the RAM layout packs them (inferred).

### Tape

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Unit | a whole bank group, saved twice | documented (owner's manual) |
| F2 | Lead-in | a pilot tone of 4 to 5 seconds, then the modulated data | documented (owner's manual) |
| F3 | Verify | compares the tape with memory; an error shows `E-` | documented (owner's manual) |
| F4 | Modulation, bit rate, block layout | not decoded | — |
