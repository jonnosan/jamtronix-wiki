# Roland JV-880: undocumented MIDI

Everything the firmware accepts or sends that no Roland document read here describes. The 1.01 firmware was read for
this folder (both ROMs); nothing was tried on a unit.

## Summary

Almost nothing beyond Roland's documented set was found in the 1.01 receive code. The one exception is a second model
check that takes three model bytes the documents don't name; what it does with them is not known. There is no message
that reads the screen or presses a key: the LCD is driven write-only and its contents are never sent, and the panel is
scanned locally with no message that writes its state (code). The documented RQ1/DT1 map is the remote editor.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 41 dev mm …` with `mm` = `3F`, `40` or `41` | after the check for model `46` (at `0x6ECD`), a block gated by bit 1 of a flag in external RAM (`0xA2038`) also takes model bytes `42`, `41`, `40` and `3F`, through a table at `0x6F3E`: `46` goes to `0xEE06`, `42` (GS, documented as scale tune only) to `0xF7DE`, the other three to `0xF870`. What those three are for, and when the flag is set, are not known | code; purpose open |

## How it was found

By reading the internal ROM and IC17 in Ghidra: the receive buffer and parse loop (`0x6AA5`), the status router
(`0x6B04`), the header check (`0x6EB3`) and the end-of-exclusive handler (`0x6F5C`), then the DT1 sender (`0x7111`).
The panel scan (`0x3513`) and the LCD writer (`0x3492`, through a write queue at `0x6338`) were followed to see whether
any message reaches them; none does. The results were checked against Roland's MIDI implementation, MAME's driver and
[giulioz/jv880_juce](https://github.com/giulioz/jv880_juce) before anything was called undocumented.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the model bytes `3F`, `40` and `41` select (another Roland model's messages, or nothing), and what sets the flag at `0xA2038` |
| Q2 | Whether the unit answers the universal identity inquiry (`F0 7E 7F 06 01 F7`); the documents list no reply |
| Q3 | What the DT1 handler does with addresses outside the published map |
