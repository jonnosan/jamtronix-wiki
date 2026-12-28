# Yamaha TG77: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the TG77 describes.

## Summary

None found. No firmware was read and no one is reported to have read the TG77's or the SY77's.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none | — | — |

## How it was found

From Yamaha's MIDI data format and the editors that implement it ([nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77),
[chriswareham/sy77](https://github.com/chriswareham/sy77)). No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the parameter-change groups have members beyond those Yamaha lists, e.g. panel or display |
| Q2 | Whether the TG77 answers a Universal Identity Request |
| Q3 | Whether the service test mode reports anything over MIDI |
