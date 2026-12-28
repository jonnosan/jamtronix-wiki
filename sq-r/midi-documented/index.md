# Ensoniq SQ-R: documented MIDI implementation

What Ensoniq documents, restated in our own words. Nothing was tried on a unit.

## Sources

Ensoniq, SQ-R musician's manual, version 1.00: System bank and storage functions, read through its
[ManualsLib](https://www.manualslib.com/manual/1309129/Ensoniq-Sq-R.html) copy; for the family, the SQ-1 Plus/SQ-2
musician's manual (on [soundprogramming.net](https://soundprogramming.net/synthesizers/ensoniq/ensoniq-sq-1/)). Both
refer the programmer to Ensoniq's separate external MIDI specification, sent by post on request; no copy was found.
Details in [sources.md](https://wiki.jamtronix.com/sq-r/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | SysEx | Ensoniq's own; sent and received on the base channel; the header and product byte are in the external specification, not in the manual | documented |
| N2 | Enable | System bank, System Excl: on to receive | documented |
| N3 | Base channel | System bank, Base Channel; MIDI In Mode chooses Omni, Poly, Multi or Mono | documented |

## Messages

### SysEx transfers

| ID | Transfer | What it moves | Tag |
|---|---|---|---|
| S1 | Store Sounds (System bank) | one sound, or all, out as SysEx | documented |
| S2 | Store Presets (System bank) | the presets out as SysEx | documented |
| S3 | Receiving | another SQ-R, or a storage device such as an EPS or VFX-SD, can send them back | documented |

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
