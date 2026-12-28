# Korg M1R: documented MIDI implementation

What Korg documents, restated in our own words. Nothing was tried on a unit.

## Sources

Korg, M1R owner's manual: Global mode, the MIDI data dump, and the MIDI implementation at the back (English, on
[soundprogramming.net](https://soundprogramming.net/synthesizers/korg/korg-m1r/); Japanese from
[korg.com](https://www.korg.com/jp/support/download/manual/1/198/3164/)). Details in [sources.md](https://wiki.jamtronix.com/m1r/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Frame | `F0 42 3n 19 ff …  F7`: Korg's ID `42`, format byte `3n` with n the global channel, model `19` (M1 and M1R alike), a function byte | documented |
| N2 | Channel | the global channel (Global 5-1) for the unit as a whole; sequencer tracks and combination timbres have their own | documented |
| N3 | Filters | Global 5-2 enables or disables program change, aftertouch, control change and exclusive parameter change | documented |
| N4 | Protect | Global 6-1 to 6-3 protect programs, combinations and sequence data; a received dump needs them off | documented |

## Messages

### SysEx functions

| ID | Function | Meaning | Direction | Tag |
|---|---|---|---|---|
| X1 | `40` | one program's parameters | sent on request; received | documented |
| X2 | `4C` | all program parameters | sent on request or by Global 7-1; received | documented |
| X3 | `49` | one combination | both | documented |
| X4 | `4D` | all combinations | both | documented |
| X5 | `48` | all sequence data | both | documented |
| X6 | `51` | global data | both | documented |
| X7 | `50` | all data: global, combinations, programs, sequences | both | documented |
| X8 | `41` | parameter change | sent and received with Exclusive enabled | documented |
| X9 | `42` | mode data | sent on request | documented |
| X10 | `4B` | mode change | sent | documented |
| X11 | `45`, `47` | all multisound names, all drum-sound names (PCM card) | sent on request | documented |
| X12 | `21`, `22`, `23`, `24`, `26` | write completed, write error, load completed, load error, format error | sent | documented |

### Requests the M1R answers

| ID | Function | Asks for | Tag |
|---|---|---|---|
| R1 | `12` | mode data (`42`) | documented |
| R2 | `10` | the current program (`40`) | documented |
| R3 | `1C` | all programs (`4C`) | documented |
| R4 | `19` | the current combination (`49`) | documented |
| R5 | `1D` | all combinations (`4D`) | documented |
| R6 | `18` | all sequence data (`48`) | documented |
| R7 | `0E` | global data (`51`) | documented |
| R8 | `0F` | all data (`50`) | documented |
| R9 | `16`, `1F` | multisound and drum-sound names of the PCM card (`45`, `47`) | documented |
| R10 | `11` | program write: stores the edit buffer into a program number | documented |
| R11 | `1A` | combination write: stores the edit buffer into a combination number | documented |

### Universal and channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| U1 | Identity request `F0 7E 0n 06 01 F7` | answered with `F0 7E 0n 06 02 42 19 00 01 00 …`: Korg, family `19`, member `01`, a ROM number and the software version | implementation 1-4 | documented |
| U2 | Note on, off | velocity 1–127 | implementation | documented |
| U3 | Control change | 1 pitch modulation, 2 VDF modulation, 6 and 38 data entry, 7 volume, 64 damper, 96 and 97 increment and decrement, 100 and 101 the registered parameter for master tune; 123–127 all notes off | implementation | documented |
| U4 | Program change | programs or combinations, each switchable | implementation | documented |
| U5 | Clock, Start, Stop, Song position | sent in Sequencer mode on the internal clock; followed on external | implementation | documented |
| U6 | Overflow | notes beyond 16 voices can be passed to MIDI OUT (Global 5-1) | Global 5-1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit.
