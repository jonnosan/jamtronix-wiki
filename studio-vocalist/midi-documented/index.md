# DigiTech Studio Vocalist: documented MIDI implementation

What DigiTech documents, restated in our own words. Nothing was tried on a unit.

## Sources

DigiTech's [Studio Vocalist product page](https://web.archive.org/web/19970124003317/http://www.digitech.com:80/harmony/sv5/index.htm)
(captured January 1997) and the [Sound On Sound review of August 1995](https://www.soundonsound.com/node/4925530). The
owner's manual, which holds the MIDI chart, was listed by DigiTech in 2004 but its file was not archived, and the
copies found online are on hosts that refuse automated readers; it was not read. Details in [sources.md](https://wiki.jamtronix.com/studio-vocalist/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | MIDI In, Out and Thru | reported ([Sound On Sound, Aug 1995](https://www.soundonsound.com/node/4925530)) |
| N2 | SysEx frame | not found in the documents read. DigiTech's own units use the maker ID `00 00 10` ([TSR-24S](https://wiki.jamtronix.com/tsr-24s/midi-documented/index.md)); IVL's later VoicePrism Plus sends `00 00 0B`, IVL's ID ([VoicePrism Plus](https://wiki.jamtronix.com/voiceprism-plus/midi-undocumented/index.md)); which this unit uses is not known | not known |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Notes in | set the chord root or key for the harmonies, the target note in pitch correction, and the pitches in vocoder mode | product page; review | documented; reported ([Sound On Sound](https://www.soundonsound.com/node/4925530)) |
| M2 | Front-panel key presses out | the unit sends its panel adjustments as MIDI, so a sequencer can record them and play them back to automate the unit | product page | documented |
| M3 | Program dump in, from a VHM5 or Vocalist II | the unit takes programs dumped by the earlier Vocalists | product page | documented; the format not read |
| M4 | Program change | not stated in the documents read | — | not known |
| M5 | Footswitch song list | a footswitch steps through a song list of chord changes; not a MIDI message, listed for completeness | product page; review | documented |

## Where the unit differs from the documents

Nothing was tried on a unit. Where v1.02's code and DigiTech's page part:

| ID | Documented | In the v1.02 code | Tag |
|---|---|---|---|
| W1 | the unit takes program dumps from a VHM5 or Vocalist II ([M3](#M3)) | dumps with those units' model bytes (`20`, `21`) are recognised and answered with a "dumps not supported" message; the page may describe the EX or a later revision | code; inferred (which revision) |
| W2 | the SysEx frame is not given ([N2](#N2)) | DigiTech's maker ID `00 00 10`, model `24` ([midi-undocumented.md](https://wiki.jamtronix.com/studio-vocalist/midi-undocumented/index.md#messages)) | code |
