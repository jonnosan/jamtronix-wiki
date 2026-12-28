# Sony DPS-V55 and DPS-V77: undocumented MIDI

## Summary

None found. No firmware was read; the SysEx layout is in a Sony MIDI guide that was not found online.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 4C` … | very probably the header of the bulk transfers: `4C` is Sony's maker ID ([midi.org](https://midi.org/sysexidtable)); the rest is not known | inferred |

## How it was found

From the manuals and [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/sony/dpsv55.cpp), which does
not emulate the MIDI port.

## Open questions

| ID | Question |
|---|---|
| Q1 | The bulk-transfer layout, and whether a received bulk transfer is loaded at once |
| Q2 | Whether either unit answers a Universal Identity Request or a dump request |
| Q3 | Whether the V77's Tx-Sw exclusive messages include parameter changes a computer could follow |
