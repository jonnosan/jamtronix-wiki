# Oberheim DPX-1: documented MIDI implementation

What Oberheim documents, restated in our own words. Nothing was tried on a unit.

## Sources

The DPX-1 owner's manual, 1st edition, and the Software Revision 2.1 and 2.2 owner's manual addendum (September
1987). Details in [sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | one basic channel for receive and send, 1–16, or omni | documented |
| N2 | Modes | 1 (omni on, poly) and 3 (omni off, poly); a Prophet 2000-series disk saved in mode 4 plays each of its 16 sounds on its own channel, counted up from the basic channel and wrapping round | documented |
| N3 | SysEx | none of its own; only the MIDI sample dump standard | documented |
| N4 | Mode messages | channelised from 2.2 | documented |

## Messages

| ID | Message | Direction | Meaning | Tag |
|---|---|---|---|---|
| D1 | Note on, off | in | play the loaded sounds, eight voices | documented |
| D2 | Pitch bend, modulation (CC 1) | in | per voice in mode 4 | documented |
| D3 | Volume (CC 7), sustain (CC 64) | in | volume starts at full from 2.2; sustain follows the source machine's rules (Mirage loops and fades, Prophet 2000 alternate release, Emulator II as on the E-II) | documented |
| D4 | Controllers on/off | — | the CE setting enables controllers; turning it off zeroes them at once | documented |
| D5 | Program change | in, out | selects a preset; from 2.2 a front-panel change is always sent, even to a preset that is not valid | documented |
| D6 | MIDI echo | in to out | from 2.2, EC on merges what arrives with what the unit makes, so MIDI OUT also acts as a thru; not passed while loading or writing disks | documented |
| D7 | Sample dump standard | in, out | one recording or all of memory; from 2.2 the unit can start a send or a request itself. A recording is the samples, rate and loops, without envelope, filter or key map | documented |
| D8 | Sample dump, receive | in | the unit must be idle and on the same channel; the first byte shows UF and clears memory; each later single dump keeps memory if its preset number is new. Memory is 1 MB (512 K 12-bit samples); beyond it an open loop drops the last recordings and a closed loop drops the first | documented |
| D9 | Sample dump presets | — | from 2.2, received patches get bend ±2, vibrato on CC 1, volume on CC 7, sustain on CC 64, and answer only the basic channel | documented |
| D10 | Clock, song position, start, stop | — | not described | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. [Sound On Sound](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478) found that
asking for single samples needed outside software, and found only Oberheim's Prommer able to do it at the time
(reported); version 2.2 added that request to the panel (documented).
