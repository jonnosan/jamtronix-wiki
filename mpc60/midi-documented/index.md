# Akai MPC60: documented MIDI implementation

What the makers document, restated in our own words. The main source is Roger Linn Design's manual for version 3.1, which has
two implementation charts: one for the sequencer and one for the pads and sound generator. Version 1 and 2 behaviour comes
from reviews of the time.

## Sources

The MPC60 Software Version 3.1 Operator's Manual (Roger Linn Design, revision of 22 Jan 2002), its MIDI chapter and charts;
reviews in [Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079) (version 1.0) and
[Sound On Sound, November 1991](https://www.muzines.co.uk/articles/akai-linn-mpc60-ii/7524) (MPC60-II). Details in [sources.md](https://wiki.jamtronix.com/mpc60/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Inputs | two MIDI inputs, which can be merged; the sync screen chooses which one carries sync | documented |
| N2 | Outputs | four independent MIDI outputs, A to D; a track sends on a channel and port (1A to 16D), 64 channels in all, with an optional second channel and port | documented |
| N3 | Sound generator | receives on the active track's channel (set under MIDI, option 2); drum notes 35 to 98, one for each of 64 pad assignments | documented |
| N4 | Soft thru | on by default: what arrives is echoed to the active track's output | documented |
| N5 | Local mode | off disconnects the pads from the sound generator, for use with an outside sequencer | documented (3.1) |
| N6 | SysEx | recorded into the active track, and played back, as a sequence event; it leaves on the channel it was recorded on, which Step Edit can change byte by byte | documented |
| N7 | Resolution | 96 ticks a quarter note | documented |

## Messages

### Sequencer (3.1 chart)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| Q1 | Note on/off, 0–127, with velocity | recorded and played on any channel | 3.1 chart | documented |
| Q2 | Poly and channel pressure, pitch bend, controllers 0–127, program change 0–127 | recorded and played | 3.1 chart | documented |
| Q3 | Controller 64 (sustain) | with Convert Sustain Pedal To Duration on, not recorded: held notes are lengthened instead | 3.1 manual | documented |
| Q4 | System exclusive | sent and received; a message of 1,000 bytes or more is refused whole | 3.1 manual | documented |
| Q5 | Song Position Pointer | sent and received; following it can be switched off on the sync screen | 3.1 chart and sync screen | documented |
| Q6 | Song Select | received, not sent | 3.1 chart | documented |
| Q7 | Clock, Start, Continue, Stop | sent (on one chosen output) and received | 3.1 chart and sync screen | documented |
| Q8 | MIDI Time Code | followed as a sync source | 3.1 manual | documented |
| Q9 | All Notes Off | sent (MIDI, option 4), not received | 3.1 chart and manual | documented |
| Q10 | Mode messages, Local On/Off, Active Sensing, Reset, Tune Request | neither sent nor received | 3.1 chart | documented |

### Pads and sound generator (3.1 chart)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| G1 | Note on, notes 35–98 | plays the sound assigned to that note in the active program; pads send these notes | 3.1 chart | documented |
| G2 | Note off | sent with velocity 64; not used on receive | 3.1 chart | documented |
| G3 | Channel pressure | received, for Note Repeat; not sent | 3.1 chart | documented |
| G4 | Control change | received; one controller can be assigned to the Note Variation slider | 3.1 chart and manual | documented |
| G5 | Program change | received: 0–7 choose programs 1–8, anything higher program 8; not sent | 3.1 chart | documented |
| G6 | System exclusive | marked sent and received on the chart; no message of the unit's own is listed | 3.1 chart | documented |
| G7 | All Notes Off | received | 3.1 chart | documented |
| G8 | Pitch bend, poly pressure, clock, Song Position | not used | 3.1 chart | documented |

### Earlier versions

| ID | Version | What differs | Tag |
|---|---|---|---|
| E1 | 1.0 | MIDI Sample Dump Standard sent and received (to and from an S900); MTC read but not generated; SysEx recorded up to 512 bytes at a time; at most 32 samples, 5.2 s each | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079)) |
| E2 | 1.0 | sync bugs when slaved to SMPTE, or to clock with Song Position; Akai said fixes would follow | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079)) |
| E3 | MPC60-II (version 2) | Sample Dump supported; seven sync modes, one at a time: MIDI clock with or without Song Position, MTC, SMPTE, FSK24, Pulse 96 and quarter-note clicks | reported ([Sound On Sound, Nov 1991](https://www.muzines.co.uk/articles/akai-linn-mpc60-ii/7524)) |
| E4 | 3.1 | Sample Dump and Pulse 96 sync removed; drum notes stored as note numbers instead of pads; MIDI Local mode added | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Roger Linn Design reports timing irregularities where a sequence holds a large SysEx event, or
more than about 10 to 12 notes on one tick, and where programs are sent at the start of each sequence in a song (documented:
[Roger Linn Design FAQ](https://www.rogerlinndesign.com/support/support-mpc-3-10-faqs)).
