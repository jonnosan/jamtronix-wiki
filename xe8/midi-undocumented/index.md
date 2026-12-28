# Akai XE8: undocumented MIDI

## Summary

Everything past the chart. Akai published no SysEx format for the XE8: the manual's Utility page sends the program
memory as SysEx and refers owners to Akai for the layout. A reviewer saw only whole-program dumps started from the
panel, with no parameter editing (reported: [Music Technology](https://www.muzines.co.uk/articles/akai-xe8-midi-drum-expander/58)).
Nothing has been decoded.

## Messages

None decoded.

## How it was found

From the operator's manual and a review. No dump was captured and no firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The frame: whether it follows Akai's S-series shape (`F0 47 cc ff 4A …`) with a channel and function byte |
| Q2 | Whether the unit answers any dump request, or sends only from the panel |
| Q3 | Whether a received dump replaces all 32 programs or one, and whether memory protect blocks it |
| Q4 | Whether the dump carries the card sounds' numbers only, or anything from the cards |
