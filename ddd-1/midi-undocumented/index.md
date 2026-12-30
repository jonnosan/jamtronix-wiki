# Korg DDD-1: undocumented MIDI

## Summary

No message beyond Korg's own list. The DDD-1 program (read off line, [sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md#R1)) reads SysEx only
while DATA TRANSFER f-3 MIDI is shown, and the bytes it acts on there are the documented ones: the device inquiry,
the dump request, sequence blocks and the end block. What the code adds is how it behaves: its header check is looser
than Korg's tables, it answers no universal inquiry, it has no sample transfer, and there is no remote panel. How the
documented messages behave is in [midi-documented.md](https://wiki.jamtronix.com/ddd-1/midi-documented/index.md#where-the-unit-differs-from-the-documents)
(W3 to W8). Nothing was tried on a unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | `F0 xx 40 F7`, any second byte, on the MIDI page | answered with the device ID `F0 42 30 12 F7`; Korg documents only `F0 42 40 F7` | code (`1414`, `1299`) |
| X2 | `F0 xx yy 12 10 …`, any second and third byte, on the MIDI page | taken as the dump request, down the same path as choosing SAVE; Korg documents `F0 42 30 12 10 F7` | code (`1414`–`1476`, `1147`) |
| X3 | Universal Identity Request (`F0 7E … 06 01 F7`) | not answered: the handler looks for none of its bytes | code |
| X4 | DDD-5: the DDD-1's frames with model byte `16` | the same grammar as the DDD-1 | code (DDD-5 image, `155A`) |

## How it was found

The DDD-1 program image was disassembled in Ghidra with a µPD78C10 language ([sources.md](https://wiki.jamtronix.com/ddd-1/sources/index.md#T1)); the
DATA TRANSFER code, which auto-analysis leaves as data, was disassembled by hand. The serial interrupt (`0783`), the
MIDI parser (`1E2A`) and the DATA TRANSFER MIDI page with its SysEx handler (`1410`–`1483`) were traced, and every
reference to the receive ring was followed. The DDD-5 image was searched for the same templates.

## Practical notes

| ID | Note | Tag |
|---|---|---|
| N1 | Send SysEx only with DATA TRANSFER f-3 MIDI on screen; elsewhere the parser passes it over | code |
| N2 | A LOAD stops with PROTECT ON! when an analogue input reads high at its start; that the input is the memory-protect switch is inferred | code; the switch inferred |
| N3 | No remote panel: the display text is in RAM (near `86C2`), but no message sends it out, and incoming MIDI only plays voices, moves the transport and sets song position and song select, never a key | code |
| N4 | No sample transfer: the handler knows no message other than those above, so DSB-1 samples can't go out over SysEx | code |

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of the sequence data inside the `48` blocks: the packing routines are located (`644C` and `6454`), the layout not decoded |
| Q2 | Whether a LOAD started by an incoming block (W6) asks for confirmation on the panel first |
