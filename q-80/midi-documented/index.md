# Kawai Q-80: documented MIDI implementation

What Kawai documents, restated in our own words. Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | Kawai, Q-80 owner's manual (1989), Appendix A, MIDI data format, p. 198 ([ManualsLib](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=208)) | transmitted, received and echoed messages |
| R2 | the same, Appendix B, MIDI implementation chart, p. 199 ([ManualsLib](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=209)) | the yes/no summary |
| R3 | the same, Syncing, pp. 177–184, and Data Dump, pp. 185–191 ([ManualsLib](https://www.manualslib.com/manual/997918/Kawai-Q-80.html?page=187)) | clock, Song Position, Song Select; SysEx storage |

Details in [sources.md](https://wiki.jamtronix.com/q-80/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channels | each of the 32 tracks plays on one channel, 1–16, set on the TRACK CH page; SYSTEM CHANNEL sets the channel for motif recording | documented (R2, R3) |
| N2 | SysEx | the Q-80 has no SysEx header or command of its own: SysEx is recorded as track events (when REC DATA lets it) or stored in the data filer, and sent back unchanged | documented (R1, R3) |
| N3 | Note off | sent as note on with velocity 0 | documented (R2) |
| N4 | Clock | 96 clocks a beat internally; MIDI clock in and out at the standard 24 | documented (specifications); the out rate inferred |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, off | recorded and played; velocity 1–127 kept unless REC DATA VELOCITY is off, when every note is recorded at 64 | R1, manual p. 165 | documented |
| C2 | Poly key pressure | passed by echo only; not recorded | R1, R2 | documented |
| C3 | Control change 0–121 | recorded and played; REC DATA can filter all, or keep one number | R1, manual p. 165 | documented |
| C4 | Local on/off, mode messages | sent only when written in with event edit; received all notes off (123–127) is obeyed but not recorded | R1, R2 | documented |
| C5 | Program change 0–127 | recorded and played | R1 | documented |
| C6 | Channel pressure, pitch bend | recorded and played; each can be filtered | R1 | documented |

### System messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | System exclusive | recorded on a track, or received into a data file block from DATA DUMP RECEIVE, and sent back from DATA DUMP TRANSMIT | R1, R3 | documented |
| Y2 | Song Position Pointer | sent as master; obeyed when CLOCK is MIDI | R1, R3 | documented |
| Y3 | Song Select | sent, songs as 0–9; received, and obeyed as slave | R1, R3 | documented |
| Y4 | Timing clock, Start, Continue, Stop | sent with CLOCK set to INT or TAPE, tempo-track changes included; followed only with CLOCK set to MIDI, when PLAY waits for Start | R1, R3 | documented |
| Y5 | Tune request, active sensing, reset | neither sent nor obeyed | R2 | documented |

## Where the unit differs from the documents

Nothing known: no unit was tried and no firmware read.
