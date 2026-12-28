# Alesis SR-16: undocumented MIDI

## Summary

None found. Alesis publishes no SysEx bytes for the SR-16; its dumps are documented only as things the panel sends.
No firmware was read, and no one is reported to have decoded the SR-16's dump or found other messages.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 00 00 0E` … | very probably the header of the SR-16's dumps: `00 00 0E` is Alesis's maker ID on the [HR-16](https://wiki.jamtronix.com/hr-16/midi-documented/index.md) and [MMT-8](https://gist.github.com/redconfetti/e10078eaf437b59d5c876bb1cd75deed); the model byte that follows is not known | inferred |

## How it was found

From the reference manual, the [MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp), which
does not emulate MIDI, and the HR-16's service manual for comparison. No firmware was read.

## Open questions

| ID | Question |
|---|---|
| Q1 | The SR-16's model byte and dump layout |
| Q2 | Whether the SR-16 keeps the HR-16's command set (select, RECORD, step edit, request dump, ping): the program was written for the same CPU and sound chip, but nothing documents it. On the HR-16, `0A` erases |
| Q3 | Whether the SR-16 answers a Universal Identity Request |
| Q4 | What changed between 1.00 and 1.04 |
