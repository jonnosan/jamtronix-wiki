# DigiTech VHM5 Vocalist: documented MIDI implementation

What DigiTech documents, restated in our own words. Nothing was tried on a unit.

## Sources

DigiTech's [VHM5 owner's manual](https://web.archive.org/web/20050129122848/http://digitech.com/ftp_mirror/PDFs/Discontinued%20Products/Manuals/VHM5.pdf)
(47-page scan, for version 1.0; the MIDI chart dated June 1991): the Utility menu's MIDI pages, the MIDI Applications
chapter and the MIDI implementation chart. Details in [sources.md](https://wiki.jamtronix.com/vhm5/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru; Out also carries program dumps | documented |
| N2 | Basic channel | 1–16, omni or off; mode 3 (omni off, poly); remembered | documented |
| N3 | Key-change channel | a second channel, 1–16, for key and variation changes only | documented |
| N4 | Program numbers | 0–255 on the wire, programs 1–256 in the unit; a table maps each incoming and outgoing number to a program | documented |
| N5 | SysEx frame | the chart marks SysEx as sent and received; its header, maker ID and layout are not given. DigiTech's own later units use `00 00 10` ([TSR-24S](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md)); IVL's later VoicePrism Plus sends `00 00 0B` ([VoicePrism Plus](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md)) | documented (SysEx used); not known (the bytes); the code's frame is in [midi-undocumented.md](https://wiki.jamtronix.com/vhm5/midi-undocumented/index.md#sysex-frame) |

## Messages

### Channel messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change, received | selects a program, through the map, when receiving is on | Utility, MIDI Parameters | documented |
| M2 | Program change, sent | sent when the program is changed on the panel, through the map, when sending is on | MIDI Parameters | documented |
| M3 | Program change 256 | bypasses the harmonies | Bypass Action | documented |
| M4 | Program change 1–48 on the key-change channel | with key change by program change: 1–12 variation 1 in keys C to B, 13–24 variation 2, 25–36 variation 3, 37–48 variation 4 | MIDI Applications | documented |
| M5 | Note on 36–83 on the key-change channel | with key change by notes: C3–B3 (36–47) variation 1, C4–B4 variation 2, C5–B5 variation 3, C6–B6 (72–83) variation 4; the note within the octave gives the key | MIDI Applications | documented |
| M6 | Notes as chords | with key change by chords: the unit names the chord held (major, minor, dominant 7th, minor 7th flat 5, and four related types) and picks the closest of the program's four variations and the root; a keyboard split limits the notes it reads | MIDI Applications | documented |
| M7 | Notes, playing | in vocoder and manual pitch-correct programs, the note played is the pitch the voice is moved to | Factory programs | documented |
| M8 | Notes and program changes, sent | when key changes are sent, a key or variation change on the panel goes out as a program change or a note, by the key-change mode | MIDI Parameters | documented |
| M9 | Pitch bend, received | transposes in vocoder and pitch-correct programs, by a range set per program in semitones | chart; Program Edit map | documented |
| M10 | Control change, received | a controller number can be assigned to a parameter (the manual's example: vibrato depth by controller 1, harmony volume by controller 7) | CC Assignments | documented |
| M11 | Velocity, aftertouch, clock, song position, mode messages | not sent, not received | chart | documented |

### System exclusive

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | Program dump, sent | one program or all, chosen on the MIDI Dump page, sent when Store is pressed | MIDI Dump | documented; the bytes: code ([U3, U4](https://wiki.jamtronix.com/vhm5/midi-undocumented/index.md#commands-received)) |
| X2 | Program dump, received | the chart marks SysEx as received; loading a dump from another VHM5 or a sequencer is the stated use | chart; MIDI Dump | documented; the bytes: code ([U3, U4](https://wiki.jamtronix.com/vhm5/midi-undocumented/index.md#commands-received)) |

## Where the unit differs from the documents

Nothing was tried on a unit.
