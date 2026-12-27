# Akai S950: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

| ID | Document | Used for | Tag |
|---|---|---|---|
| R1 | S950 operator's manual, [Internet Archive](https://archive.org/details/synthmanual-akai-S950ownersmanual): MIDI pages, specifications, MIDI chart | channel messages, modes, pages | documented |
| R2 | Addendum to the S900 owner's manual, printed at the back of the same scan (its last page is missing) | the sample dump's compatibility | documented |
| R3 | Akai, MIDI system exclusive data format for S900, disk version 2.0, [Internet Archive](https://archive.org/details/Akai_S900_SysEx_format), restated in the [S900 folder](https://wiki.jamtronix.com/s900/midi-documented/index.md#messages) | the SysEx the S950 is said to share | documented (for the S900) |

No SysEx document written for the S950 was found. Details in [sources.md](https://wiki.jamtronix.com/s950/sources/index.md).

## Conventions

| ID | Item | Rule | Tag |
|---|---|---|---|
| V1 | SysEx | the chart marks system exclusive as sent and received, with Akai's maker number (`47`) | documented |
| V2 | Header and model byte | presumably the S900's `F0 47 cc ff 40`, since Akai's addendum says the S950 shares the S900's sample dump and S900 tools are used with it; not stated for the S950 | inferred |
| V3 | Sample dump | the S900's pre-standard form (the Prophet 2000's), not the MIDI Sample Dump Standard; the S900 talks to the S950 directly | documented (R2) |
| V4 | Speed | Akai promises sample dumps at twice the usual speed. A reviewer found Akai had not yet published how | documented; reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |

## Messages

### Channel and system messages

| ID | Message | S950 | Tag |
|---|---|---|---|
| C1 | Note on, off | received, notes 24 to 96 for playing; release velocity used | documented |
| C2 | Pitch bend | received; range 0 to 12 semitones, set on MIDI page 04 | documented |
| C3 | CC 1, CC 64 | modulation wheel, sustain | documented |
| C4 | Channel pressure | received (LFO depth) | documented |
| C5 | Program change | received, on or off on MIDI page 04 | documented |
| C6 | All notes off (CC 123) | received | documented |
| C7 | System exclusive | sent and received | documented |
| C8 | Clock, song position, start, stop | not used | documented |
| C9 | Modes | omni on or off, poly or mono; channel 1, omni on, without a disk, otherwise from the disk | documented |
| C10 | Sent | SysEx and the test note of MIDI page 02 | documented |

### MIDI pages

| ID | Page | What it sets | Tag |
|---|---|---|---|
| G1 | 01 | basic channel, omni on or off | documented |
| G2 | 02 | a test note: channel, key, velocity | documented |
| G3 | 03 | shows incoming MIDI | documented |
| G4 | 04 | program change on or off, CC 7 loudness, pitch-wheel range | documented |
| G5 | 05 | control by MIDI or RS-232 | documented |
| G6 | DISK 11 | with a hard disk, program changes load a floppy's worth from a hard-disk volume | documented |

### SysEx

The S900's messages ([S900 folder](https://wiki.jamtronix.com/s900/midi-documented/index.md#messages)) are the only Akai description found. A read
of the ROM confirms the S950 carries the same librarian opcodes, and adds three the document does not mention
([midi-undocumented.md](https://wiki.jamtronix.com/s950/midi-undocumented/index.md#messages)) (code). Its larger limits (99 samples, more programs) don't
fit the S900 document's one-byte numbers 0–31 without change (inferred).

## Where the unit differs from the documents

| ID | Item | Tag |
|---|---|---|
| X1 | an MPC3000 owner could not receive a sample from an S950 by MIDI; the S950's protocol is not the standard | reported ([mpc-forums](https://www.mpc-forums.com/viewtopic.php?p=829132)) |
| X2 | the sample dump needs software written for it | reported ([polynominal.com](https://polynominal.com/akai-s950)) |
| X3 | the manual's diagrams still show velocity crossfade, which this model lacks | reported ([Music Technology, Jan 1989](https://www.muzines.co.uk/articles/akai-s950-digital-sampler/16)) |
