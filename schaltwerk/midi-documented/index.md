# Doepfer Schaltwerk: documented MIDI implementation

Doepfer printed no MIDI chart and no byte layout for the Schaltwerk. Its manual describes what goes in and out, and a
separate page, written for both the Schaltwerk and the [Regelwerk](https://wiki.jamtronix.com/regelwerk/midi-documented/index.md), gives the dump
header. Nothing was tried on a unit.

## Sources

| ID | Document | Date | Tag |
|---|---|---|---|
| R1 | Schaltwerk users manual ([Doepfer PDF](https://doepfer.de/pdf/sw_man.pdf)), written for software 1.1 | August 1997 | documented |
| R2 | SysEx dump header of Schaltwerk and Regelwerk ([Doepfer](https://doepfer.de/pub/rw_sw_sysformat.htm)) | undated | documented |
| R3 | Schaltwerk download page ([Doepfer](https://doepfer.de/pub/schaltwk/schaltwerkdownload.htm)) | summer 2000 (latest file) | documented |
| R4 | Regelwerk download page, for Werkmap and the dump warning ([Doepfer](https://doepfer.de/pub/regelwrk/regelwerkdownload.htm)) | 30 Jul 1999 | documented |
| R5 | Schaltwerk product page ([Doepfer](https://doepfer.de/sw.htm)) | undated | documented |

Details in [sources.md](https://wiki.jamtronix.com/schaltwerk/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Maker ID | `00 20 20` | documented (R2) |
| N2 | Device byte | `12`, shared with the Regelwerk | documented (R2) |
| N3 | Device channel | the byte after `12`; `00`, not used | documented (R2) |
| N4 | Command | `20` single dump | documented (R2) |
| N5 | Pattern type | `01`, then the pattern number minus one | documented (R2) |
| N6 | Song type | not given; Werkmap knows song, chunk and track numbers in Schaltwerk dumps, so they exist | documented (R4: Werkmap's description); the byte not documented |
| N7 | Checksum, packing | not documented | documented (absent) |
| N8 | Ports | dumps go out on MIDI OUT 1 and are taken at any MIDI input; OUT 1 carries the sequencer's data and real-time, OUT 2 only real-time (software 1.1); IN 1 and OUT 1 are the main pair | documented (R1) |
| N9 | Data through | nothing received is passed on to the outputs; there is no merge | documented (R1) |
| N10 | Channels | the effects use only incoming notes on the track's own channel | documented (R1) |

## Messages

### Dumps

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | `F0 00 20 20 12 00 20 01 nn …` `F7` | one pattern, `nn` = number minus one (patterns 1–128): eight tracks with their steps and settings; the Regelwerk's pattern format | R1, R2 | documented |
| D2 | Pattern bank | Pattern Tools, SysEx Transfer `Bank1`–`Bank4` sends patterns 1–32, 33–64, 65–96 or 97–128 as 32 blocks; or one pattern, 001–128 | R1 | documented |
| D3 | Song | Song Tools, SysEx Transfer sends one song (1–16); its header byte is not documented | R1 | documented |
| D4 | Receive | taken at any MIDI input at any time; each block goes to the slot named in it, overwriting it. The display shows `Receive Pat:xxx` or `Receive Song:xxx` | R1, R4 | documented |
| D5 | Receive errors | `MidiReceiveError` / `SysExDump`: a bad format or too much data at once; pause between the 32 blocks of a bank, and stop the sequencer first, as a dump while running can upset timing | R1 | documented |
| D6 | Failed receive | the slot is left partly written, possibly with illegal values mixing old and new data; check it before use | R1 | documented |
| D7 | Dump request | none documented | R1–R5 | documented (absent) |

### Program change and controllers

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| P1 | Program change on the pattern channel | selects the pattern linked to that program number; when several patterns share a number, the first wins | R1 | documented |
| P2 | Program change on the song channel | selects the linked song, in the same way | R1 | documented |
| P3 | Controller `ArpHoldCtrl` (default 64) | value above 63 holds the arpeggio: no new notes taken while held; shown by `!` | R1 | documented |
| P4 | Controller `ChordHoldCtr` (default 66) | value above 63 holds the chord trigger's note store | R1 | documented |
| P5 | Software 1.0 | the hold controllers were fixed at 64 and 66; from 1.1 they can be set | R1 | documented |
| P6 | Storage | these remote settings are kept at power-off | R1 | documented |

### Notes into the effects

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| E1 | Notes at `IN1`, `IN2` or `IN12` | the input each effect listens on, per track, or `OFF` | R1 | documented |
| E2 | Arpeggiator | held notes fill the track's steps in order, each with its velocity, and set its end step; up to 16 notes | R1 | documented |
| E3 | Record-Step | each note received is written to the next step | R1 | documented |
| E4 | Overdub-Rec | notes are caught into the current step while running | R1 | documented |
| E5 | Transpose | the incoming note number is added to the track's notes; on track 8 (the master track) it transposes every track whose transpose input is set, replacing their own | R1 | documented |
| E6 | Chord-Trig | held notes are played as a chord on each active step, transposed and velocity-scaled by the step; up to 2 x 128 notes a step in theory | R1 | documented |
| E7 | Gater | no input: on a non-note track, a zero-value event of the same type follows each step (for example controller 7 to chop a held sound); at most 2 events a step a track | R1 | documented |
| E8 | Order | arpeggio, record-step, transpose, overdub; gater and chord trigger exclude each other; arpeggio and chord trigger share one note store | R1 | documented |

### Track events sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| S1 | Note on and off, poly aftertouch, controller, mono aftertouch, pitch bend | the event type of a track (`NoteEv`, `PolyAft`, `Contrl`, `MonAft`, `PitchB`), on its channel; for pitch bend 64 is centre | R1 | documented |
| S2 | Program change per track | from 1.1, each track can send a program change (1–128) on its channel when the pattern is selected; 1.0 had none | R1 | documented |
| S3 | Values | note or controller number: the track's base plus the step's offset; velocity or value: the track's times the step's | R1 | documented |
| S4 | Second STOP | clears the arpeggio and chord stores and sends all notes off on all 16 channels at OUT 1 | R1 | documented |

### Sync and real-time

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | `FA`, `FB`, `FC`, `F8` sent | in internal mode: start, continue, stop and clock, at both outputs, or one (`MCL1`, `MCL2`), or none (`no MCL-Out`); the manual's sentence on the default is garbled | R1 | documented |
| T2 | `FA`, `FB`, `FC`, `F8` received | `Ext.MCL1` or `Ext.MCL2` follows MIDI IN 1 or 2 | R1 | documented |
| T3 | Continue | `Start; Cont` resumes from the current step; `Start=Cont` restarts every track | R1 | documented |
| T4 | DIN sync | out in internal and MIDI modes; in for `ExtDinSync`; pin 3 clock, pin 1 start (+5 V) and stop (0 V) | R1 | documented |
| T5 | Sync fixes | V1.30 fixed a slave running at half tempo on external sync and dropouts in the clock output under MIDI clock sync; needed only for DIN-sync use | R3 | documented |
| T6 | Volatile | the sync settings are lost at power-off | R1 | documented |

### Firmware update

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| U1 | none | no update over MIDI is documented; updates are EPROM swaps | R1, R3 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. The English manual names display terms differently from the screen in places (its own
table: the screen's `Gate Time` and `Note Time` are the manual's step time and gate time; `Pendel 1` and `Pendel 2` its
alternate and pendulum modes) (documented). Doepfer's download page says "Regelwerk" in places where it means the
Schaltwerk (documented, R3).
