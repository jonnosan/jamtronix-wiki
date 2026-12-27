# Emulator III: documented MIDI implementation

E-mu's own MIDI implementation charts, restated: the EIII's in its 1988 technical manual and the EIIIX's in its 1992
reference manual. No SysEx document for either was found.

## Sources

[E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics); [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) (version 1.21);
[Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530) (EIIIX 2.1); E-mu's [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual) (1988, chart and the
1.13 and 1.21 notes); the [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual) (rev D, 1992). Details in [sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI in, out, thru; RS-422 for computers | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)); documented (RS-422: [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| N2 | Serial chip | one serial controller (SCC) handles MIDI and the computer port; SMPTE reading and writing use it too, in different modes | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| N3 | SysEx | EIII: marked sent and received on the 1988 chart, with a note that it would come in October 1988; no message list found. EIIIX: marked not implemented on the 1992 chart | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| N4 | Supermode (EIII) / Multimode (EIIIX) | like poly mode on all 16 channels at once, each channel playing its sequencer-track preset (EIII) or the preset set for it (EIIIX); the omni/poly setting is ignored but each preset's MIDI notes/wheels flag still counts | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual); [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)) |
| N5 | Realtime controllers (EIII) | six sources (left wheel, right wheel, pressure, pedal, MIDI A, MIDI B), each on any controller 0–31; nine destinations: pitch, filter, level, LFO to pitch, cutoff and level, attack, pan, crossfade | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D5 | EIII chart (1988) | sent and received: note on and off (keys 21–108), controllers 0–31, program change 0–99, channel pressure, pitch wheel, sustain (assignable 64–79), song position, song select, clock, start, continue, stop. Received only: local control, all notes off. Sent only: MIDI Time Code. Neither: poly pressure, tune request, active sensing, reset. Omni, mono and poly messages turn notes off and are otherwise ignored | [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual) | documented |
| D6 | EIIIX chart (1992) | sent and received: notes 21–108, controllers 0–31, program change 0–127, channel pressure, pitch wheel, sustain 64–79; clock received; SysEx not implemented; mode messages turn notes off. Multimode, MIDI Mix (controller 7 volume and 10 pan per channel), MIDI Globals, and MIDI Load Bank: a "magic" program change then a second one loads that hard-disk bank | [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual) | documented |
| D7 | Sample Dump Standard (EIIIX) | send and receive, 14- or 16-bit words, open or closed loop; sample numbers map to an Emax's key numbers | [EIIIX reference manual](https://archive.org/details/eiiix-operations-manual) | documented |
| D8 | Added by software | 1.13: overflow, MIDI Time Code, song select, echo thru, all notes off, reset all controllers. 1.21: song select sent, song position sent and received, local control, faster note-on response | [technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual) | documented |
| D1 | Notes, velocity, pressure | played; velocity routes to ten destinations | [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | reported |
| D2 | External channel | a preset with no samples, set to an external channel, plays another instrument | [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | reported |
| D3 | MIDI Time Code, SMPTE | the sequencer follows either | [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | reported |
| D4 | Remote librarian (EIIIX) | a Macintosh program by E-mu controls every EIIIX function over MIDI | [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530) | reported |

## Where the unit differs from the documents

Nothing was tried on a unit. Between the documents:

| ID | Item | What they say | Tag |
|---|---|---|---|
| X1 | SysEx on the EIIIX | E-mu's 1992 chart says none, while a 1994 review ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)) says the Mac librarian controls every function over MIDI; a later OS (2.1) may have added it | documented ([EIIIX reference manual](https://archive.org/details/eiiix-operations-manual)); reported ([Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530)); inferred (the explanation) |
| X2 | MIDI hardware | the EIII's MIDI out is a spare line driver and a diode, not the usual open collector; MIDI and RS-422 share one SCC channel, so only one works at a time | documented ([technical manual](https://archive.org/details/e-mu_Emulator_III_Service_Manual)) |
