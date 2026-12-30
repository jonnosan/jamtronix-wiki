# Simmons SDS 9: undocumented MIDI

## Summary

None found. The 6.0 program was read off line: its MIDI handling is the serial-port handler at `0x3571`, which drops
real-time bytes and plays notes (code; [midi-documented.md](https://wiki.jamtronix.com/sds-9/midi-documented/index.md#W1)). No SysEx handler was found in
the read, though the user guide documents MIDI dumps of kits and settings, so the dump code is still to be located.
Nothing reads the panel or presses its buttons over MIDI: the buttons, LEDs and display are driven only from the 8255
and the output latch (code; provisional until the dump code is read).

## Messages

None.

## How it was found

The program was disassembled in Ghidra (8051) and its memory accesses were matched to an
[owner's redrawn schematic](https://archive.org/details/sm_SDS9-schematics) (reported), which gives the address of every
converter, latch and the RAM ([hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#memory-map)). The image could not be re-checked byte by byte for
this page.

## Open questions

| ID | Question |
|---|---|
| Q1 | The kit-dump format: SysEx or plain bytes, its header and layout, and whether a single kit can be requested |
| Q2 | Whether the unit receives a dump while in play mode, or only from MIDI mode |
| Q3 | Whether anything besides notes, programs and the dumps is accepted |
| Q4 | Whether the tape dump is the same byte stream as the MIDI dump, at another speed or the same |
