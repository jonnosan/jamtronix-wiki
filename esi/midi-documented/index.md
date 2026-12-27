# ESI: documented MIDI implementation

What E-mu documents for the ESI samplers, restated. The ESI-32 manual's MIDI chart could not be read cleanly from the
copy used, so the rows below come from its MIDI pages; gaps are marked.

## Sources

E-mu, ESI-32 operation manual: Master/Global MIDI submodule, MIDI Sample Dump, appendix
([ManualsLib](https://www.manualslib.com/manual/2450386/E-Mu-Esi-32.html)); E-mu, ESI-4000 brochure, 1999
([Audiofanzine](https://medias.audiofanzine.com/files/brochure-esi-4000-480200.pdf)). Details in [sources.md](https://wiki.jamtronix.com/esi/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out, Thru | documented |
| N2 | Basic channel | 1 by default, 1–16 | documented |
| N3 | Multimode | 16 parts, each MIDI channel playing its own preset; Multimode Enable and MIDI Mix in Master/Global 9 | documented |
| N4 | Notes | 21–108 | documented |
| N5 | SysEx | implemented; the chart notes that SMDI (SCSI) is also sent and received | documented |
| N6 | SMDI | SCSI sample transfer; not yet working on the ESI-32 in January 1995 | documented; reported ([Sound On Sound, Jan 1995](https://www.soundonsound.com/reviews/emu-esi32-1)) |

## Messages

| ID | Message | Direction | Function | Tag |
|---|---|---|---|---|
| D1 | Note on, off, velocity | in, out | play; velocity 1–127 | documented |
| D2 | Control change | in | assignable controllers (Master/Global 9-2), volume and pan; pan 0 hard left, 127 hard right | documented |
| D3 | Bank select, then program change | in, out | chooses a preset: the bank number, then the program within it | documented |
| D4 | Program change | in | also loads a disk bank, with MIDI Load Bank (9-3) on | documented |
| D5 | MIDI volume pedal | in | Master/Global 9-4 | documented |
| D6 | Aftertouch, mode messages, most system common and real-time | — | marked "no" on the chart; which rows exactly could not be read | documented |
| D7 | Sample Dump Standard | in, out | Sample Management 9: 14-bit or 16-bit words (14-bit for an SP-1200, and about 30% faster); loops kept, preset data not; ESI sample number = dump number; location 000 (the clipboard) can't be received; open or closed loop | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Sample dumps are reported as slow and mono only, so SCSI is the better route
(reported: [Sound On Sound, Dec 2001](https://www.soundonsound.com/techniques/emu-esi-samplers-masterclass)).
