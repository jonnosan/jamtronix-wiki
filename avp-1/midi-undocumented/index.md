# Antares AVP-1 Vocal Producer: undocumented MIDI

## Summary

None known. No firmware image is public and no owner's report of an undocumented message was found. Unlike the
[ATR-1a](https://wiki.jamtronix.com/atr-1a/midi-undocumented/index.md), the AVP-1 has a MIDI Out, so its own dumps show the SysEx frame and record
layout without opening the unit (inferred).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 00 01 26` … | very probably the frame of the dumps, with Antares's ID; the model byte, any device number and the layout are not known | inferred |

## How it was found

Nothing was read or sent. The leads to try first, in order (inferred):

All rows: inferred (leads to try; nothing was read or sent).

| ID | Lead | Why |
|---|---|---|
| L1 | Record each of the four dumps and compare them | one preset against all presets gives the record size; changing one value and dumping again places it |
| L2 | Send the [ATR-1a's](https://wiki.jamtronix.com/atr-1a/midi-documented/index.md#sysex) message numbers `00` to `03` (mode, bypass) with reception on | the same maker and the same Auto-Tune line; whether the AVP shares any of the set is not known |
| L3 | Look in a dump for a request or identity message | none is documented, and the unit has a MIDI Out to answer with |

## Open questions

| ID | Question |
|---|---|
| Q1 | The dump frame: the model byte, whether there is a device number, and the checksum the "bad SysEx data" screen implies |
| Q2 | Whether any message requests a dump or an identity reply |
| Q3 | Whether the ATR-1a's mode and bypass messages, or anything like them, are understood |
| Q4 | How controller values map to each of the 32 parameters' ranges |
