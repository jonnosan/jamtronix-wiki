# MIDItemp MP-44: documented MIDI implementation

No maker's document for the MP-44 was found online: no owner's manual, no MIDI implementation chart, no update notes.
The rows below are what the one detailed review, [Music Technology, December 1990](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)
(by Vic Lennard, of a v1.04 unit and its manual), says the unit sends, receives and filters. They stand in for the
manual until one turns up, and are tagged reported.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | Music Technology review, MIDItemp MP44 MIDI Player ([mu:zines](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) | December 1990; unit v1.04 | reported |

Details in [sources.md](https://wiki.jamtronix.com/mp-44/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | four MIDI inputs and four outputs; number keys 1–4 pick inputs and 6–9 outputs | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| N2 | Channels | 64 in all: 16 on each output | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| N3 | Maker ID, SysEx of its own | none described: no dump, remote or identity message is mentioned | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Messages

### Song and program selection

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change on bank P's channel | calls song 1–128 of bank P | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P2 | Program change on bank S's channel | calls song 1–128 of bank S; each bank's channel is set by the user | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P3 | Song select | also calls songs | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| P4 | A song-program number (very likely program change) | runs a Job (.MPJ), a macro of stop, matrix, song, footswitch, start and wait-for-stop steps | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); the message inferred |
| P5 | Matrix program change | two banks of 128 matrix programs; how they are called over MIDI the review leaves unclear | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

### Sent by the unit

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| O1 | Up to 250 bytes per output, typed in hex or decimal | sent when a matrix program is called: any message, SysEx included; no handshake | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| O2 | Controller 7 and program change per channel and output | set for each matrix program (matrix function 7) | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)); controller 7 inferred from "MIDI volume" |
| O3 | Panic (key 0) | zero on controllers and all notes off, on all 16 channels of all four outputs | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| O4 | All notes off on a matrix change | sent unless switched off in matrix function 88 | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| O5 | Song data | each recorded track goes to any of the four outputs | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

### Sync

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | MIDI clock, start, stop | master or slave (function 2), with the ports that carry timing chosen there | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| T2 | Tempo and time-signature changes | recorded into songs and played back; set with functions 3 and 4 | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

### Real-time processor and filters

Per input, in each matrix program.

| ID | Item | Function | Source | Tag |
|---|---|---|---|---|
| X1 | Routing | each input in one of three modes: standard, multi-converting, manifold | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X2 | Filters | by channel and port: notes, controllers, program change, aftertouch (polyphonic too), pitch bend, SysEx, system common (MIDI time code and song select with it), real time, active sensing | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X3 | Velocity | up to 74 ranges, each scaled by −16 to +15.88, offset, switched, crossfaded or limited | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X4 | Splits | up to four, each with a transpose | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X5 | Transpose | −64 to +63 semitones per output | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| X6 | Analyser | a page of bars showing data flow on each input and output | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

### Recording

| ID | Item | Function | Source | Tag |
|---|---|---|---|---|
| E1 | Record | always ready; started internally or by incoming data; takes append or merge; no MIDI activity light | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| E2 | Resolution | 384 ppqn (function 33) | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |
| E3 | SysEx | recorded and played; packets of split SysEx failed on v1.04 in the review, though MIDItemp said they work | R1 | reported ([R1](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)) |

## Where the unit differs from the documents

Nothing was tried on a unit. The review found its manual wrong on the recording resolution and on which function sets
it (33, not 88), silent on the filtering of polyphonic aftertouch, MIDI time code and song select, and without the
function-file dialogue (reported: [Music Technology](https://www.muzines.co.uk/articles/miditemp-mp44-midi-player/463)).
