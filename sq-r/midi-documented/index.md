# Ensoniq SQ-R: documented MIDI implementation

What Ensoniq documents, restated in our own words. Nothing was tried on a unit.

## Sources

Ensoniq, SQ-R musician's manual, version 1.00: System bank and storage functions, read through its
[ManualsLib](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html) copy; for the family, the SQ-1 Plus/SQ-2
musician's manual (on [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-1/)). Both
refer the programmer to Ensoniq's separate external MIDI specification, sent by post on request. Its version 1.43
(the SQ family's) is not held here; the rows tagged reported below come from [lentferj/ensqsqed](https://github.com/lentferj/ensqsqed), which transcribes it ([ensqsqed sq/messages.py](https://github.com/lentferj/ensqsqed/blob/main/sq/messages.py)).
Details in [sources.md](https://wiki.jamtronix.com/sq-r/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | SysEx | Ensoniq's own; sent and received on the base channel | documented |
| N4 | Header | `F0 0F 06 00 dd tt … F7`: maker `0F`, SQ family `06`, SQ-1 model `00` (the SQ-R takes the same header), device `dd` (the base channel), message type `tt` | reported ([ensqsqed sq/messages.py](https://github.com/lentferj/ensqsqed/blob/main/sq/messages.py), from Ensoniq's specification v1.43) |
| N5 | Data | every data byte as two MIDI bytes, the high four bits first | reported ([ensqsqed sq/messages.py](https://github.com/lentferj/ensqsqed/blob/main/sq/messages.py)) |
| N2 | Enable | System bank, System Excl: on to receive | documented |
| N3 | Base channel | System bank, Base Channel; MIDI In Mode chooses Omni, Poly, Multi or Mono | documented |

## Messages

### SysEx transfers

| ID | Transfer | What it moves | Tag |
|---|---|---|---|
| S1 | Store Sounds (System bank) | one sound, or all, out as SysEx | documented |
| S2 | Store Presets (System bank) | the presets out as SysEx | documented |
| S3 | Receiving | another SQ-R, or a storage device such as an EPS or VFX-SD, can send them back | documented |

### Message types

All rows: reported ([ensqsqed sq/messages.py](https://github.com/lentferj/ensqsqed/blob/main/sq/messages.py), from Ensoniq's specification v1.43), unless a row says otherwise.

| ID | Type | Message | Notes |
|---|---|---|---|
| T1 | `00` | command | a command byte follows: `00` a virtual button press (button number; a release is the number plus 96), `01`–`05` dump requests (one sound, the internal sound banks, one sequence, all sequences, everything) |
| T2 | `01` | error | ACK, NAK, invalid button |
| T3 | `02` | one sound | 408 bytes on the wire (204 data bytes) |
| T4 | `03` | all sounds | 80 sounds of 408 bytes |
| T5 | `04` | one sequence | |
| T6 | `05` | all sequences | |
| T7 | virtual buttons on the SQ-R | an SQ-R Plus accepts presses 0–13 and 16–19 (and those plus 96 to release); any other number gets error 02 | reported ([ensqsqed BUTTON-MAP.md](https://github.com/lentferj/ensqsqed/blob/main/docs/BUTTON-MAP.md), tried by its author on an SQ-R Plus, 21 Oct 2026) |

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| C1 | Note on, off | 21–108 on the SQ-1 family's chart | SQ-1 Plus chart | documented |
| C2 | Control change | 1 mod wheel, 4 foot, 7 volume, 71 timbre, 72 release, 100 and 101 registered parameters; others programmable | SQ-1 Plus chart | documented |
| C3 | Program change | selects sounds or presets (Program Change and Preset Prog pages); a preset's effect can be chosen from MIDI | System bank | documented |
| C4 | Pressure, pitch bend | received | chart | documented |
| C5 | Clock, Start, Stop, Continue, Song position | on the keyboards for the sequencer; the SQ-R has none | SQ-1 Plus chart | documented (keyboards); SQ-R inferred |
| C6 | MIDI Loop, Xctrl | external controller and loop settings for use with a keyboard | System bank | documented |

## Where the unit differs from the documents

Nothing was tried on a unit.
