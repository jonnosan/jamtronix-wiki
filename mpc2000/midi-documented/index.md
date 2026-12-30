# Akai MPC2000 and MPC2000XL: documented MIDI implementation

What Akai documents, restated in our own words.

## Sources

The MPC2000XL Operator's Manual, whose two implementation charts are dated May 1999, version 1.0
([Internet Archive](https://archive.org/details/manual_MPC2000XL_OM_AKAI_EN)), and the MPC2000 service manual's specifications
([Internet Archive](https://archive.org/details/lost_manuals_Akai--MPC2000--service--ID9621)). The MPC2000's own operator's manual was not read.
Details in [sources.md](https://wiki.jamtronix.com/mpc2000/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Ports | two MIDI IN, two MIDI OUT: 32 output channels, written 1A–16A and 1B–16B | documented |
| V2 | Drum notes | pads and sounds use note numbers 35–98 | documented |
| V3 | SysEx | none of its own beyond Sample Dump; other SysEx is recorded into sequences | documented |

## Messages

### Sound generator

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| G1 | Note on, off | notes 35–98, one channel; note off sent with velocity 64 | XL chart | documented |
| G2 | Channel pressure | received; used in Note Repeat | XL chart | documented |
| G3 | Control change | received; one can be assigned to the Note Variation slider | XL chart | documented |
| G4 | Program change | 0–127 received | XL chart | documented |
| G5 | All Notes Off | received | XL chart | documented |
| G6 | SysEx | MIDI Sample Dump only, both ways | XL chart | documented |

### Sequencer

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Q1 | Notes, pressure, pitch bend, controllers, program change | recorded and played, channels 1–16 of each output | XL chart | documented |
| Q2 | Sustain pedal | optionally turned into longer notes instead of being recorded | XL chart | documented |
| Q3 | SysEx | recorded into sequences only; the step editor can filter it out | XL chart; [Sound On Sound](https://www.soundonsound.com/reviews/akai-mpc2000) | documented; reported |
| Q4 | Song Position | sent and received | XL chart | documented |
| Q5 | All Notes Off | sent | XL chart | documented |

### Clock and sync

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Y1 | MIDI clock, Start, Stop, Continue | sent and followed | XL chart | documented |
| Y2 | MIDI Time Code, MIDI Machine Control | supported | XL manual | documented |
| Y3 | SMPTE | with the IB-M20T board (MPC2000) or the IC-M2TC chip (XL) | service manual; XL manual | documented |

## Where the unit differs from the documents

Nothing measured. Read from the XL's OS 1.20 code:

| ID | Message | What the code does | Tag |
|---|---|---|---|
| W1 | `F0 7E …` (Universal Non-Real-Time) | taken by one branch at `0xBD7C0`; Sample Dump is in this family. Whether an Identity Request is answered was not traced | code |
| W2 | `F0 7F …` (Universal Real-Time) | taken by the same branch; MMC is in this family; the image has Receive MMC and Send MMC settings | code |
| W3 | Other SysEx | recorded into the sequence as an event; the record filter lists note, pitch bend, control change, program change, channel and poly pressure, exclusive and mixer events | code |
| W4 | Sync | MIDI clock, MIDI Time Code and SMPTE choices; MIDI files of type 0 and 1 read and written | code |
| W5 | Ports | the MIDI routines read and write I/O `0x182` of the MB89371A serial chip | code |
