# Oberheim DPX-1: documented MIDI implementation

What Oberheim documents, restated in our own words, and how the 2.2 program handles it. Nothing was tried on a unit.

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

## The 2.2 code as it parses MIDI

Read from the 2.2 program. The unit is a player, not a thin receiver: it takes the whole channel-voice set and the
mode messages.

| ID | Message | Handling | Tag |
|---|---|---|---|
| P1 | `80`, `90` note off and on; `A0` poly pressure; `C0` program change; `D0` channel pressure; `E0` pitch bend | all parsed, with running status, by the routine `FUN_0040f76a`: they play notes, bend and select presets | code |
| P2 | `B0` control change, with the mode messages `7A`–`7F` (local, all notes off, omni off, omni on, mono, poly) | parsed; the mode messages go through a table at `0x40f958` | code |
| P3 | `F1`–`F7` system common | through a table at `0x40f938` | code |
| P4 | `F8` and above, real time | passed to a routine that does nothing (`FUN_0040fc98`): clock, start, stop and active sensing are ignored | code |
| P5 | `F0` SysEx | the header is read into the buffer at `0x1370` and offered to the format detectors; only the sample dump standard (`F0 7E`) and an E-mu frame (`F0 18`, [midi-undocumented.md](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md#U1)) are taken; anything else is dropped at `F7` | code |
| P6 | Sample dump standard | the only SysEx that replies; dump header and data packet are told apart by the byte at `+3` ([file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md#midi-sample-dump-standard)); detector `FUN_0040afda` | code; documented (both directions) |
| P7 | MIDI echo | done in the receive interrupt at `0x40f996`: with echo on, each byte received is written straight back to MIDI OUT | code |
| P8 | Device inquiry | none: there is no handler for a universal identity request | code |
