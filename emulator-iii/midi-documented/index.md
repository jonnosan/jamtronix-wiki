# Emulator III: documented MIDI implementation

No E-mu MIDI implementation chart or SysEx document for the EIII or EIIIX was read. E-mu's diagnostics manual
describes the serial hardware; reviews describe the rest.

## Sources

[E-mu, Emulator III Diagnostics and Trims, 1988](https://archive.org/details/e-mu_Emulator_III_Diagnostics); [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) (version 1.21);
[Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530) (EIIIX 2.1). An EIIIx operations manual is on the
[Internet Archive](https://archive.org/details/eiiix-operations-manual) and was not read. Details in [sources.md](https://wiki.jamtronix.com/emulator-iii/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI in, out, thru; RS-422 for computers | reported ([Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349)); documented (RS-422: [diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| N2 | Serial chip | one serial controller (SCC) handles MIDI and the computer port; SMPTE reading and writing use it too, in different modes | documented ([diagnostics manual](https://archive.org/details/e-mu_Emulator_III_Diagnostics)) |
| N3 | SysEx | not described in the sources read | — |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Notes, velocity, pressure | played; velocity routes to ten destinations | [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | reported |
| D2 | External channel | a preset with no samples, set to an external channel, plays another instrument | [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | reported |
| D3 | MIDI Time Code, SMPTE | the sequencer follows either | [Music Technology, Aug 1988](https://www.muzines.co.uk/articles/e-mu-systems-emulator-iii-version-1-21/349) | reported |
| D4 | Remote librarian (EIIIX) | a Macintosh program by E-mu controls every EIIIX function over MIDI | [Sound On Sound, Oct 1994](https://www.soundonsound.com/node/4926530) | reported |

## Where the unit differs from the documents

Nothing was tried on a unit.
