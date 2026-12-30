# Behringer Virtualizer 3D FX2000: undocumented MIDI

From the controller's flash, read from a unit and decompiled off line ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)). Nothing here was sent
to a unit.

## Summary

Very little: the FX2000's program has **no SysEx command set**. It never parses an incoming SysEx by command byte
and never replies to one, so there is no identify, no parameter request and no remote panel. The SysEx it has is the
panel's dump, whose bytes the manual leaves out (decoded below), and the update loader's packet stream. The two
Virtualizer relatives that have been read, the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md) and the
[DSP2024P](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md), answer an undocumented set in the frame `F0 00 20 32 dd mm cc F7`
[code, on those units]; the FX2000's program has nothing of the kind [code].

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | any SysEx other than a dump | ignored: there is no dispatcher by command byte, so a stray SysEx does nothing; DR.EN takes a dump only while that page is armed | code |
| X2 | `F0 00 20 32 00 1E 0F <1160 bytes> F7`, 1,168 bytes | the **dump** (SETUP → MIDI → DUMP out, DR.EN in): one preset and the settings ([file-formats.md](https://wiki.jamtronix.com/fx2000/file-formats/index.md#F1)). The `00` after the maker ID is fixed, not the MIDI channel; `1E` is shared with the loader's stream, `0F` is the dump's type. No checksum, and no acknowledge either way | code; not tried on a unit |
| X3 | `F0 00 20 32 00 1E 34 00 …`, 321 bytes | the **update loader's** firmware packet, received only by the loader ([U4](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#U4)); the application ignores it | code |
| X4 | none | **no remote panel**: nothing over MIDI reads the display or presses a key. The display buffer and the key and knob variables are used only by the panel scan, the menus and the test mode, never by a MIDI handler, in the application or the loader | code |

## How it was found

The application's receive parser, its controller and program-change handler and its dump routines were read in
Ghidra, and every reference to the display and key variables was followed ([Ghidra quick start](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#ghidra-quick-start)).
The loader was read separately for its update stream.

## Open questions

- Does a captured DUMP have 1,168 bytes, as the code has it, and does a DR.EN of one frame restore that preset?
- Does the test mode's version screen, held at power-on by EFFECT + COMPARE, read `V1.02`? It erases the user presets
  when it ends ([B2](https://wiki.jamtronix.com/fx2000/boot-and-firmware/index.md#B2)).
