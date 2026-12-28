# E-mu Morpheus and UltraProteus: documented MIDI implementation

What E-mu documents, restated in our own words. Nothing was tried on a unit.

## Sources

The MIDI specification chapter of the Morpheus operation manual (FI420 Rev. C, 1993;
[audiofanzine.com](https://medias.audiofanzine.com/files/e-mu-morph-om-480525.pdf), also
[manualslib.com](https://www.manualslib.com/manual/642073/E-Mu-Morpheus.html)). Only some of its pages were read for this
folder; the rest is from editors that implement it, [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus)
and [emorphed](https://github.com/lentferj/emorphed). Details in [sources.md](https://wiki.jamtronix.com/morpheus/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| V1 | Header | `F0 18 0C dd cc … F7`: E-mu `18`, product `0C`, device ID 0–15, command | documented |
| V2 | Values | 14 bits as two bytes, low seven bits first, signed two's complement sign-extended to bit 13, whatever the parameter's range | reported ([emorphed](https://github.com/lentferj/emorphed)); the family's rule documented for the [Proteus](https://wiki.jamtronix.com/proteus/midi-documented/index.md#conventions) |
| V3 | Models | Morpheus and UltraProteus share the SysEx; the layers' instrument and filter numbers differ | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus)) |
| V4 | Proteus presets | with the unit's Proteus SysEx option on, presets in the [Proteus](https://wiki.jamtronix.com/proteus/index.md) format (product `04`) are accepted | documented (operation manual: the unit also answers ID `04`); also reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus)) |
| V5 | Bank select | CC 32 with CC 0 at 0, then a program change, as found on a unit: RAM presets 0, ROM 1, RAM hyperpresets 2, card presets 3, card hyperpresets 4. Midimaps have no bank and are chosen by SysEx | reported ([emorphed](https://github.com/lentferj/emorphed), tried there on a unit) |

## Messages

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| X1 | `F0 18 0C dd 03 pl pm vl vm F7` | parameter value: sets one parameter; the edit buffer's parameters are 8192–8469 | editors | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus), [emorphed](https://github.com/lentferj/emorphed)) |
| X2 | `F0 18 0C dd 04 bb F7`, `05 …` | tuning table request and data: one table, 128 entries of two bytes | manual | documented |
| X3 | `F0 18 0C dd 06 bb F7` | program map request, maps 0–3 | manual | documented |
| X4 | `F0 18 0C dd 0C F7` → `0D …` | configuration: counts of presets, instruments in ranks A and B and their sound sets, hyperpresets, filters, midimaps, A and B effects. Some values change, such as whether a card is in | manual | documented |
| X5 | Preset List Request | all preset names in one reply | editors | reported ([emorphed](https://github.com/lentferj/emorphed)) |
| X6 | Version Request | answered quickly (about 0.1 s); used by editors to find the unit | editors | reported ([emorphed](https://github.com/lentferj/emorphed)) |
| X7 | `F0 18 0C dd 22 00 nn F7` | used by [Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus) when writing a patch; the Proteus SoundEngine document calls `22` Save Edit Buffer | editors | reported; its meaning on the Morpheus inferred |
| X8 | a midimap sent to a stored location | replaces the map there | manual | documented (reported: [emorphed](https://github.com/lentferj/emorphed), citing the manual) |

## Where the unit differs from the documents

| ID | Item | Tag |
|---|---|---|
| W1 | the current preset cannot be requested or sent as a whole; editors send it parameter by parameter | reported ([Edisyn](https://github.com/eclab/edisyn/tree/master/edisyn/synth/emumorpheus)) |
| W2 | some versions apply editor changes only after the panel's PRESET button is pressed | reported ([Morphedit](https://github.com/SaintFlipper/morphedit)) |
| W3 | writing a midimap's parameters changes only the live (scratch) map, lost at power-off; verified on a unit | reported ([emorphed](https://github.com/lentferj/emorphed)) |
