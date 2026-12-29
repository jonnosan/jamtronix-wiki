# Roland S-220, MKS-100 and S-10: undocumented MIDI

Everything the firmware accepts or sends that no Roland document for these models describes.

## Summary

None found. The S-220 1.04 code accepts fewer addresses than Roland documents, not more ([where it differs](https://wiki.jamtronix.com/s-220/midi-documented/index.md#where-the-unit-differs-from-the-documents)):
its receiver takes RQ1 (`11`) and DT1 (`12`) for a fixed list of address ranges and rejects every other address. The
MKS-100 1.04 and S-10 2.07 take fewer still. Roland's documented remote panel ([midi-documented.md](https://wiki.jamtronix.com/s-220/midi-documented/index.md#edit-control-00-11-00-s-220))
works in 1.04 for the edit mode and the cursor and value keys; the LCD buffers do not.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none | every address outside the accepted list is rejected; the list holds only documented addresses | code |

## How it was found

The three programs were read off line for their receivers; nothing was sent. The MAME driver for the family is a skeleton that maps the chips but runs no code
(reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/roland_s10.cpp)).

## Open questions

| ID | Question |
|---|---|
| Q2 | Whether a received write-request (ENTER) message acts: the address table says it is ignored, the MIDI chapter says it acts as the key ([X13](https://wiki.jamtronix.com/s-220/midi-documented/index.md#X13)) |
| Q4 | Whether the wave-data addresses (`02 00 00` up) go through the same address check ([F4](https://wiki.jamtronix.com/s-220/index.md#F4)) |
| Q5 | Whether the utility edit mode (11) holds anything the manual does not list, such as a test page |
