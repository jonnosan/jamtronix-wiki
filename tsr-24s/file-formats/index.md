# DigiTech TSR-24 and TSR-24S: file and filesystem formats

What user data the unit stores and how. Dumps are listed in [midi-documented.md](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md#sysex-dumps).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM | 128 user programs, 32 user algorithms, global controller links, settings | the panel; SysEx dumps; SysEx RAM read and write | documented |
| M2 | SysEx | the whole memory (25,856 bytes) or one program | MIDI menu; SysEx requests | documented |

No removable medium.

## Formats

DigiTech's [S-DISC SysEx document](https://www.tube-tester.com/sites/gsp2101/dat/SDisc-SysEx1-25.pdf) gives the order
of a TSR-24 program in a single-program dump (`42`); every byte goes as two MIDI bytes (documented):

| ID | Field | Size | Tag |
|---|---|---|---|
| R1 | algorithm number | 1 byte | documented |
| R2 | program name, then a carriage return | 16 characters | documented |
| R3 | algorithm name for the display, then a null | 16 characters | documented |
| R4 | number of local controller links | 1 byte | documented |
| R5 | per link: controller number (129 = no link), parameter number, minimum and maximum | 1 + 1 + 4 + 4 bytes | documented |
| R6 | the parameters given to Access 1–4 (255 = none) | 4 bytes | documented |
| R7 | parameter count, then each parameter's value | 1 byte, then one per parameter | documented |
| R8 | register set-up count and strings for S-DISC 1, then for S-DISC 2 | varies | documented |
| R9 | software version | 2 bytes | documented |
| R10 | seamless program change hold and ramp times | 2 bytes | documented |

The sizes in R4 to R10 are read from the document's worked example, not stated as rules (inferred). The bulk dump's
layout is not documented beyond being RAM sent as `48` blocks. A program refers to an algorithm by number; an algorithm used by other programs cannot be edited in
place and has to be saved as a new one (reported: [Sound On Sound, Dec 1993](https://www.muzines.co.uk/articles/digitech-tsr24/10823)).
