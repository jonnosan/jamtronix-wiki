# TC-Helicon VoicePrism Plus: documented MIDI implementation

What TC-Helicon documents, restated in our own words, with what the host OS's code and strings show of the same features
([R1](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md#R1)). Nothing was tried on a unit.

## Sources

| ID | Document | Used for |
|---|---|---|
| R1 | TC-Helicon, VoicePrism user manual, edition 1.4 (PDF of Nov 2000), appendix B ([Wayback copy of tc-helicon.com](https://web.archive.org/web/20101231163749/http://www.tc-helicon.com/download/manuals/voiceprism/VOICEprism.pdf)) | controllers, the chart, the maker and device IDs |
| R2 | TC-Helicon, VoicePrismPlus MIDI System Exclusive, version 1.0 ([Wayback copy of tc-helicon.com](https://web.archive.org/web/20101231170845/http://www.tc-helicon.com/download/manuals/voiceprismplus/Voice_Prism_Plus_Sysex_Manual.pdf)) | the parameter-edit message, for a Plus or a VoicePrism with the VoiceCraft card |

Details in [sources.md](https://wiki.jamtronix.com/voiceprism-plus/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | one global receive channel, 1–16, set on the Utility MIDI page; default 1; mode 3 (omni off, poly) | documented |
| N2 | Maker ID | `00 01 38`, given as TC-Helicon's; the host's dump goes out under another ID ([E6](#E6)) | documented |
| N3 | Device ID | `01` is named the VoicePrism's device identifier; where it sits in a message is not stated | documented |
| N4 | SysEx filter | a Utility setting; when on, every incoming SysEx message is ignored | documented |
| N5 | Values | the parameter-edit message carries one 7-bit value; TC lists the ranges in decimal, to be converted to hex | documented |

## Messages

### Channel messages received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Note on, 0–127 | chord root and type (Chords mode), key and scale (Scale mode with set-key on); notes 24–96 pitch the voices in Notes mode | R1 | documented |
| D2 | Note on, four channels | Notes 4-channel mode uses the receive channel and the next three, wrapping after 16: one harmony voice each | R1 | documented |
| D3 | Pitch bend | shifts the voices, range 0–12 semitones set in Utility | R1 | documented |
| D4 | CC 1 | scales the vibrato depth, 0–100 % | R1 | documented |
| D5 | CC 3 | scales the detune amount | R1 | documented |
| D6 | CC 12, 13 | harmony and lead voice levels | R1 | documented |
| D7 | CC 14, 15 | effect 1 and effect 2 levels | R1 | documented |
| D8 | CC 16 | scale: library scales 0–5 or the custom scale 6 | R1 | documented |
| D9 | CC 17, 18 | song step forward, back (64–127) | R1 | documented |
| D10 | CC 19 | thickener depth 0–50, until the next program change | R1 | documented |
| D11 | CC 20 | vibrato rate, until the next program change | R1 | documented |
| D12 | CC 21 | scale-mode set key: a major or minor chord in octaves 1–3 then picks the scale | R1 | documented |
| D13 | CC 22 | song select 0–49, in song mode | R1 | documented |
| D14 | CC 64 | harmony hold: the last chord sustains | R1 | documented |
| D15 | Program change 0–127 | presets | R1 | documented |
| D16 | All notes off | received and sent | R1 | documented |

Not received: aftertouch, clock, start and stop, song position and select, active sensing (R1, documented).

### SysEx

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| S1 | `F0 00 01 38 02 00 01 05 01 01 X1 X2 X3 01 00 00 X4 F7` | parameter edit, one per message: X1 group, X2 voice 1–4 (or 01), X3 parameter, X4 value | R2 | documented |
| S2 | Group 1, voice mix | level 0–31, voice on 0–1, pan 0–40 (per voice) | R2 | documented |
| S3 | Groups 2–6 | detune (amount, randomness), gender (amount), vibrato (depth, rate, delay), scoop (amount, occurrence, rate), timing (delay, randomness), each per voice | R2 | documented |
| S4 | Group 7, mix | harmony, lead and aux sends to FX1 and FX2, FX1 into FX2, FX1, FX2, lead and harmony output levels (0–31); parameter 0 reserved | R2 | documented |
| S5 | Group 8, modulation | vibrato depth, rate and delay, detune depth (0–127) | R2 | documented |
| S6 | Group 9, harmony | mode 0–7, portamento, velocity sensitivity, attack and release, key 0–11, scale 0–6, four voicings 0–48, latch | R2 | documented |
| S7 | Group 11, lead | wet/dry mix, dry and wet pan, wet detune | R2 | documented |
| S8 | Group 20, voice modelling | vibrato, inflection, glottal, warp and spectral style and amount (the VoiceCraft card's parameters) | R2 | documented |
| S9 | Example | voice 1 off, then on: `F0 00 01 38 02 00 01 05 01 01 01 01 01 01 00 00 00 F7`, the same ending `01 F7` | R2 | documented |
| S10 | Group edit, preset save, song save | sent and received, whole or part of a preset; bytes not given | R1 (chart) | documented |
| S11 | Dumps | Utility MIDI DUMP sends one or all presets, one or all songs; a received program or song goes into the selected slot and is kept only when stored; a received "all" and the OS load are listed as utility functions | R1 | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. R1 says all parameters are reachable by SysEx, while R2 covers only some and calls the
rest not editable by SysEx (documented, both). The host OS 1.05 was disassembled for its MIDI receiver, its SysEx
receiver and its dump template; the rows marked strings confirm features, not bytes:

| ID | Feature | In the 1.05 host OS | Tag |
|---|---|---|---|
| E1 | SysEx filter (N4) | the Utility MIDI page offers two filter settings, SYSEX and SYSEX+PC: the second very probably also blocks program changes | code (strings); inferred (what SYSEX+PC does) |
| E2 | Note input (D1, D2) | a MIDI chord recognition setting with NOTES, CHORDS and SCALES, per channel, drives the harmony | code (strings) |
| E3 | Dumps (S11) | DUMP PRESET and DUMP SONG, with a progress counter; the payload is packed ([X8](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#X8)); started from the panel only: the SysEx receiver builds no reply, so no message asks for a dump ([X11](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#X11)) | code (strings; the receiver) |
| E4 | OS upload | the upgrade page's flow as TC's guide gives it: ENTER CODE, then the current OS erased, START UPLOAD, the SysEx sent, a restart; the update files named for TC's site | code (strings) |
| E5 | Top menu | MIDI, PREFERENCES, AUDIO, DIGITAL I/O, ROUTING, FOOTSWITCH, GLOBAL, MIDI DUMP, RESTORE/ERASE, VERSION, UPGRADE | code (strings) |
| E6 | Maker ID (N2) | the only SysEx the host builds, the dump, starts `F0 00 00 0B 7C 20 10`: maker ID `00 00 0B`, then `7C 20 10`. Both IDs stand: `00 01 38` is the one TC documents for the parameter edit, `00 00 0B` the one in the dump template's code; `00 00 0B` is IVL Technologies' ([X10](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#X10)) | code (the header); reported (whose ID: [Wireshark's MIDI maker-ID table](https://github.com/wireshark/wireshark/blob/master/epan/dissectors/data-midi-sysex-id.h)) |
| E7 | Channel messages (D1–D16) | the receiver decodes the status byte's high nibble and compares it with `80` to `E0` in turn: note off, note on, polyphonic aftertouch, controller, program change, channel aftertouch and pitch bend each go to a handler of their own; real-time bytes `F8`–`FF` are split off to a separate routine first. The chart's rows marking aftertouch and clock as not received are not contradicted: what those handlers do was not read ([H1](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#H1), [H2](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md#H2)) | code |
