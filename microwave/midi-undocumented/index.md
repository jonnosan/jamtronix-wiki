# Waldorf Microwave: undocumented MIDI

## Summary

None found. No firmware was read for this folder, and both models' remote-control messages are in Waldorf's own
documents ([midi-documented.md](https://wiki.jamtronix.com/microwave/midi-documented/index.md#microwave-ii-remote-panel-and-display)). The Microwave II's OS update file is the one format Waldorf
never described; [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition) builds patched copies of it, and
[Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/waldi/xt/xtLib) loads an image made from it.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | the Microwave II update file | SysEx in a MIDI file that carries the 68331 OS; its packet layout is not described in any source found, though [Tallent Edition](https://github.com/brandon-tallent/microwave-xt-tallent-edition)'s patcher writes it | reported |

## How it was found

From Waldorf's documents and the two projects named above. No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | The Microwave II update packet format and how the OS checks it |
| Q2 | Whether the Microwave I answers any SysEx beyond Waldorf's list (a version, memory or test message) |
| Q3 | Whether the Microwave II's remote control (R2) reaches every page, and how it behaves with the power button |
| Q4 | Whether either model answers a Universal Identity Request |
