# Akai S01: documented MIDI implementation

What Akai documents, restated in our own words. Nothing here was tried on a unit.

## Sources

The S01 operator's manual with its MIDI implementation chart (model S01, dated September 1992), read in the copy on
[ManualsLib](https://www.manualslib.com/manual/3337195/Akai-S01.html); a scan is on the [Internet Archive](https://archive.org/details/synthmanual-akai-S01ownersmanual). Some chart cells are hard to read in the
copy used, and are marked so. Details in [sources.md](https://wiki.jamtronix.com/s01/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | SysEx IDs | Akai `47`, S01 `57` | documented |
| V2 | Device number | in bulk dump mode the display shows the MIDI channel, used as the device number when several S01s are connected; otherwise 1 | documented |
| V3 | Format | not given: the manual sends readers to an Akai dealer for the SysEx data formats | documented |

## Messages

### Channel messages (chart)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D1 | Basic channel | 1 by default, 1–16 | chart | documented |
| D2 | Modes | modes 1 to 4 (omni on or off, poly or mono) recognised; the default is not legible | chart | documented |
| D3 | Note on | notes 0–127, velocity 1–127 | chart | documented |
| D4 | Note off, aftertouch | not legible in the copy read | chart | documented |
| D5 | Pitch bend | recognised, up to ±24 semitones | chart | documented |
| D6 | Control change | 1 modulation, 7 volume, 64 sustain, 67 soft pedal | chart | documented |
| D7 | Program change | 1–128; each sample has a program number and a key range, and the setup page sets the channel program changes are read on | chart; specification | documented |
| D8 | Song position, song select, tune request | not recognised | chart | documented |
| D9 | Clock, start, stop | not recognised | chart | documented |
| D10 | Local, all notes off, active sensing, reset | rows not clearly legible; local and active sensing appear unsupported | chart | documented |

### Bulk dump

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| D11 | STA | the samples of the current bank, as MIDI Sample Dump Standard | manual | documented |
| D12 | SOI, S | the S01's own SysEx: the sample file, with its start and end points and loop | manual | documented |
| D13 | SOI, A | the S01's own SysEx: all other settings, outside the sample files | manual | documented |
| D14 | Receiving | the S01 takes bulk data; a sample dump is received from manual sampling with the trigger level at 100 | manual; reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) | documented |
| D15 | Dump request | on a dump request from another device the S01 sends its bulk data, unless it is using the disk or sampling; the display shows `Trn` while it sends. The request's bytes are not given | manual (p. 47) | documented |

## Where the unit differs from the documents

Nothing measured or read from code. The 1992 reviews add that the per-sample MIDI settings allow up to eight parts on
separate channels or key ranges (reported: [Recording Musician](https://www.muzines.co.uk/articles/steal-of-the-century/3001)).

| ID | The document | Reported | Tag |
|---|---|---|---|
| X1 | velocity | can be switched off for each sample | reported ([Music Technology](https://www.muzines.co.uk/articles/akai-s01-sampler/2362)) |
