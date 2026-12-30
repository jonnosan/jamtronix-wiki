# Lexicon JamMan: undocumented MIDI

## Summary

One: in the image read (start-up text "JamManEnhanced"; see [V2](https://wiki.jamtronix.com/jamman/boot-and-firmware/index.md#V2)), control changes 0–11 on
the unit's channel are acted on, which the user guide does not describe (code). There is no SysEx parser, as the chart
says: SysEx and other system common bytes only clear running status (code). Diagnostics items 11
(MIDI loop-back test) and 12 (MIDI troubleshooting tool) test the port but are not MIDI commands (reported:
[Looper's Delight](https://loopersdelight.com/tools/jamman/jamman_diagnostics.html)).

## Messages

| ID | Message | What happens | Tag |
|---|---|---|---|
| U1 | Control change 0–11 on the unit's channel | each of the twelve numbers has its own handler (table at 0x19DA, reached from 0x1879); what each one does was not traced | code |
| U2 | SysEx, system common | running status cleared; nothing else (0x0E24) | code |

## How it was found

From the user guide and owners' copies of the service manual's diagnostics, and a read of one 32 KB image in Ghidra (Z80).

## Open questions

| ID | Question |
|---|---|
| Q1 | What control changes 0–11 do, and whether Lexicon's stock program has them |
| Q2 | What the MIDI troubleshooting tool (diagnostics item 12) shows |
| Q3 | Whether "JamMan Special" added SysEx; its change list mentions none ([Stec's change list](https://web.archive.org/web/20070904163557/http://www.stecrecords.com/gear/jamman/_04Manual/Changes.htm)) |
