# Korg DSM-1: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. No firmware image was read and no unit was tried, and no published report of undocumented DSM-1 messages was found.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | — | — |

## How it was found

Searched owners' forums, the floppy-emulator threads ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)), [polynominal.com](https://www.polynominal.com/Korg-DSM-1/index.html), the [R-Massive DSS-1 and DSM-1 archive](https://zine.r-massive.com/?p=6555) and MAME, which has a driver for the DSS-1 ([korgdss1.cpp](https://github.com/mamedev/mame/blob/master/src/mame/korg/korgdss1.cpp)) but none for the DSM-1.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the HSI socket carries: the manual names it as a second way into remote edit mode but gives no protocol |
| Q2 | Whether the Mode Data message's unused mode numbers (1–A) do anything when received |
| Q3 | Whether there is a key press or display read message, as on some later Korg units |
