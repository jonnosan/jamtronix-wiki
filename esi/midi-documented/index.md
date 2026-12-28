# ESI: documented MIDI implementation

What E-mu documents for the ESI samplers, restated. The MIDI implementation charts in the ESI-32 manual and in the later
ESI operation manual (the one ManualsLib files under ESI2000, which shows OS 3.00) are identical, row for row.

## Sources

E-mu, ESI-32 operation manual: Master/Global MIDI submodule, MIDI Sample Dump, the chart on printed page 210
([ManualsLib, page 218](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html?page=218)); E-mu, ESI operation manual
(ESI-4000/ESI-2000, OS 3.00), the chart on printed page 244 ([ManualsLib, page 252](https://www.manualslib.com/manual/1105146/Esi-Esi2000.html?page=252));
E-mu, ESI-4000 brochure, 1999 ([Audiofanzine](https://medias.audiofanzine.com/files/brochure-esi-4000-480200.pdf)). Details in [sources.md](https://wiki.jamtronix.com/esi/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out, Thru | documented |
| N2 | Basic channel | 1 by default, 1–16, memorised | documented |
| N3 | Multimode | 16 parts, each MIDI channel playing its own preset; Multimode Enable and MIDI Mix in Master/Global 9 | documented |
| N4 | Mode messages | neither sent nor received | documented |
| N5 | Notes | 21–108 (A-1 to C7) | documented |
| N6 | Transmit | the chart marks every row "no" except the MIDI Sample Dump: the ESI sends no notes, controllers or program changes | documented |
| N7 | SysEx | the chart's System Exclusive row is "no" both ways, and lists the sample dump (and SCSI's SMDI) as the only SysEx-type transfers. The unit in fact also receives an E-mu manufacturer SysEx command set and replies to a catalogue request, which the chart omits | documented (chart); code ([midi-undocumented.md](https://wiki.jamtronix.com/esi/midi-undocumented/index.md)) |
| N8 | SMDI | SCSI sample transfer; not yet working on the ESI-32 in January 1995 | documented; reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |

## Messages

| ID | Message | Sent | Received | Function | Tag |
|---|---|---|---|---|---|
| D1 | Note on | no | yes | velocity 1–127 | documented |
| D2 | Note off velocity | no | no | | documented |
| D3 | Poly aftertouch | no | no | | documented |
| D4 | Channel aftertouch | no | yes | | documented |
| D5 | Pitch bend | no | yes | | documented |
| D6 | Control change | no | yes | controllers 0–31 and 64–79 (assignable in Master/Global 9-2), volume and pan; pan 0 hard left, 127 hard right | documented |
| D7 | Bank select, then program change | no | yes | `Bn 00 00 20 bb Cn pp`: controller 0 = 0, controller 32 = bank, then the program within it | documented |
| D8 | Program change | no | yes, 0–127 | chooses a preset; with MIDI Load Bank (9-3) on it also loads a disk bank | documented |
| D9 | All sound off, all notes off, reset all controllers | no | yes | | documented |
| D10 | Local on/off, active sensing, reset | no | no | | documented |
| D11 | Song position, song select, tune request | no | no | | documented |
| D12 | Clock, start, stop, continue | no | no | | documented |
| D13 | MIDI volume pedal | — | yes | Master/Global 9-4 | documented |
| D14 | Sample Dump Standard | yes | yes | Sample Management 9: 14-bit or 16-bit words (14-bit for an SP-1200, and about 30% faster); loops kept, preset data not; ESI sample number = dump number; location 000 (the clipboard) can't be received; open or closed loop | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Sample dumps are reported as slow and mono only, so SCSI is the better route
(reported: [Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)).

A 68000 disassembly of OS 3.02 shows the unit receives more SysEx than the chart admits: an E-mu manufacturer frame
with a six-command set (one of which replies with a catalogue of names) and the full Sample Dump Standard, behind a
device-id gate, and OS 1.04, 2.10 and 3.0 have the same surface. So the System Exclusive "no" and the "transmit nothing but the sample dump" framing both understate
the unit. The command set is set out in [midi-undocumented.md](https://wiki.jamtronix.com/esi/midi-undocumented/index.md). The same 2001 article's mention
of editing over SysEx, zones excepted, is consistent with it
(reported: [Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)).
