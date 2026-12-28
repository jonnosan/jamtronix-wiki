# Simmons SDS 9: documented MIDI implementation

What Simmons documents, restated in our own words. Nothing was tried on a unit.

## Sources

The [SDS 9 user guide](https://www.manualslib.com/manual/1062380/Simmons-Sds-9.html) (its contents page and opening
chapters; the copy read stops before the MIDI chapter; the 56-page [owner's manual](https://www.manualslib.com/manual/1000929/Simmons-Sds-9.html) was not read), and reviews in
[Electronics & Music Maker](https://www.muzines.co.uk/articles/simmons-9th/9117) and
[Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359). Details in [sources.md](https://wiki.jamtronix.com/sds-9/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Interface | MIDI In and MIDI Out, built in; assignable voice changes and note values | documented |
| N2 | Enabling | MIDI is off until enabled from MIDI mode (the third mode on the MODE button) | documented (the guide's chapter titles and mode description) |
| N3 | SysEx frame | not found in the documents read | not known |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Notes out | each pad plays a note on another instrument, the note per drum assignable | guide, reviews | documented; reported ([Home & Studio Recording](https://www.muzines.co.uk/articles/simmons-sds9/8359)) |
| M2 | Notes in | a keyboard or sequencer plays the SDS 9's voices, with dynamics | guide, reviews | documented |
| M3 | Program change | "voice changes" are assignable, so kits follow MIDI programs and send them | guide | documented; the detail not read |
| M4 | Kit, kit-sequence and MIDI data dumps | the guide has a chapter on dumping and loading kit data, the footswitch kit sequence and the MIDI settings over MIDI | guide contents | documented; format not read |
| M5 | Initialise MIDI | a function resets the MIDI settings to a documented initial state | guide contents | documented; the state not read |

## Where the unit differs from the documents

Nothing was tried on a unit, and no document read describes a firmware update over MIDI.
