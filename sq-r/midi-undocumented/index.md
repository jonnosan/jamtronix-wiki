# Ensoniq SQ-R: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for the SQ-R describes.

## Summary

None found. No firmware was read. On Ensoniq's samplers of the same years the external specification included a
virtual button press (see the [ASR-10](https://wiki.jamtronix.com/asr-10/menu-map/index.md) and
[mikewolak/epstool](https://github.com/mikewolak/epstool/blob/main/eps_sysex.md)); whether the SQ family's has one is
not known.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 0F …` | Ensoniq's maker ID; the SQ family's product byte is not known here | inferred (Ensoniq's ID) |

## How it was found

From the manuals and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esq5505.cpp), whose driver
routes MIDI through the DUART but does not decode SysEx. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SQ family's SysEx header and product byte |
| Q2 | Whether the SQ-R accepts virtual button presses or panel commands over SysEx, as the EPS and ASR do |
| Q3 | Whether it answers a Universal Identity Request |
