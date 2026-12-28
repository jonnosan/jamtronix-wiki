# Roland MKS-80: documented MIDI implementation

What Roland documents, restated in our own words, and, where Roland's MIDI booklet was not found, what others' code
shows. Nothing was tried on a unit.

## Sources

Roland, MKS-80 owner's manual, October 1984 ([roland.com](https://cdn.roland.com/assets/media/pdf/MKS-80_OM.pdf)): the
MIDI channel, MIDI function switch, function table and save and load pages. The manual refers to a separate volume,
"MIDI", that was not found. The SysEx bytes below are reported from
[christofmuc/MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80), the MKS-80 code of the
[KnobKraft Orm](https://github.com/christofmuc/KnobKraft-orm) librarian. Details in [sources.md](https://wiki.jamtronix.com/mks-80/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | MIDI CH held, a bank button picks the channel; kept through power-off; in the Split 2 key mode the lower section takes the next channel up | documented |
| N2 | Input | the rear Input Selector takes MIDI either from MIDI IN or from the programmer connector (MPG-80) | documented |
| N3 | Function switch | I: notes, damper, active sensing, mode messages only. II: adds bend, volume, modulation, aftertouch, tune request and program change, which picks tones. III: as II, program change picks patches, and SysEx is on | documented |
| N4 | Out | MIDI OUT repeats what comes in and adds the unit's own messages | documented |
| N5 | SysEx header | `F0 41 op 0n 20 …`: Roland, operation code, channel 0–15, model 20 | reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |

## Messages

### Channel messages (function table)

| ID | Message | I | II | III | Tag |
|---|---|---|---|---|---|
| C1 | Note on and off, velocity | yes | yes | yes | documented |
| C2 | Damper (hold, when the patch's hold is on) | yes | yes | yes | documented |
| C3 | Active sensing, mode messages | yes | yes | yes | documented |
| C4 | Bender, its sensitivity, volume, modulation, aftertouch, tune request | no | yes | yes | documented |
| C5 | Program change | no | tone memory (and sent when tones change on the panel) | patch preset (not sent from the panel) | documented |
| C6 | System exclusive | no | no | yes | documented |

### SysEx

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | PGR `F0 41 34 0n 20 02 00 00 pp 00 F7` | program number: starts a patch, followed by four APR messages | reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |
| X2 | APR `F0 41 35 0n 20 ll gg … F7` | all parameters of one section: level 30 a patch, 20 a tone; group 01 upper, 02 lower. Four make a whole patch, and sent to the unit they set its edit buffer | reported |
| X3 | IPR `F0 41 36 0n 20 …` | one parameter | reported |
| X4 | WSF `F0 41 40 0n 20` "MKS-80" sum `F7` | want to send a file; the unit answers on the right channel only, so a scan goes channel by channel | reported |
| X5 | RQF `F0 41 41 0n 20` "MKS-80" sum `F7` | request the file: the unit answers with DAT blocks | reported |
| X6 | DAT `F0 41 42 0n 20 <248 bytes> sum F7` | one block of four patches, each a 62-byte tone and patch record; 16 blocks make all 64 | reported |
| X7 | ACK 43, EOF 45, ERR 4E, RJC 4F | handshake replies | reported |
| X8 | Checksum | sum of the payload, 128 minus it, masked to 7 bits | reported |

No message stores the edit buffer into a memory, and none changes the channel (reported:
[MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)).

### Panel save and load

| ID | Operation | Steps | Tag |
|---|---|---|---|
| P1 | Save to MIDI | S/L Mode switch to MIDI, function switch III, receiver unprotected; hold SAVE (and bank buttons to choose banks), press WRITE/EXECUTE; SAVE COMPLETE after about two seconds | documented |
| P2 | Load from MIDI | S/L Mode to MIDI, function II, Protect off; hold LOAD (and banks), press WRITE/EXECUTE, then send | documented |
| P3 | Errors | a receiver that can't take the data, or a protected MKS-80, shows an error | documented |

## Where the unit differs from the documents

Nothing was tried on a unit, and the MIDI booklet was not found to compare against.
