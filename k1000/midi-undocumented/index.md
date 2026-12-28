# Kurzweil 1000 series: undocumented MIDI

## Summary

None found; no SysEx format is published or reported. One lead: Kurzweil's ObjectMover (Mac and Atari ST) can show a
module's front panel on the computer's screen (reported:
[Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)), so the OS very probably answers a
panel or display message over SysEx (inferred).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | ObjectMover's front-panel view | shows a module's panel on screen; the messages behind it not known | reported ([Sound On Sound](https://www.soundonsound.com/reviews/kurzweil-10001200-series)) |

## How it was found

From a review. No firmware was read here and nothing was sent to a unit. The OS's code is partly disassembled by
[yuyoi/Kurzweil-1000-Rosetta](https://github.com/yuyoi/Kurzweil-1000-Rosetta/blob/main/docs/FINDINGS.md), which does
not cover its MIDI handler.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SysEx header, maker and product bytes, and the message set ObjectMover uses |
| Q2 | Whether the front-panel view presses buttons as well as reading the display |
| Q3 | Whether the Test Supervisor's MIDI loop test can be started over MIDI |
