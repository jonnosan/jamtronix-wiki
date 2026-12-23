# Behringer DSP2024P: undocumented MIDI

The DSP2024P answers the **same undocumented SysEx command set as the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)**, confirmed present in this unit's own firmware (version 1.01). The
maker's MIDI implementation chart describes only a bulk dump; these commands are not in it. Everything here is
read from the code, untested on a unit.

## Summary

The DSP2024P carries the Behringer synth-range SysEx surface under model byte `10`: an identify command, two read
commands and a whole-unit dump-on-request, none of which the maker's chart lists. They mirror the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)'s set (model `07`), confirmed present in this unit's own firmware.

## The frame

```
F0  00 20 32  dd  10  cc  F7
   └ maker ┘  │   │   └ command
              │   └ model byte 10 (DSP2024P)
              └ device byte: 7F = all, or the unit's number
```

The frame is the Behringer synth-range shape; the **model byte is `10`** (the DSP1000P uses `07`), and the device
byte `7F` addresses any unit [code].

## Messages

| ID | Cmd | Name | Does | Reply | Tag |
|---|---|---|---|---|---|
| X1 | `40` | identify | asks what the unit is | `.. 10 00 00 00` (the model byte then a version/zero field) | code |
| X2 | `44` | read meters/state | returns a live reading, as the DSP1000P's `44` returns the two input meters | a data reply | code |
| X3 | `45` | read settings | returns the global/MIDI settings flags | a data reply | code |
| X4 | `4F` | whole-unit dump | sends the entire store (all presets and settings) on request, without touching the panel | the packed dump | code |

The field-by-field meaning of `44` and `45` was decoded in detail on the DSP1000P
([../dsp1000p/midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)); the DSP2024P's replies have the same shape
but their individual bytes were not separately mapped here.

## How it was found

The DSP2024P's program EPROM was dumped, the D3/D4 data-line scramble undone ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)), and the
image disassembled as 8051 (Ghidra). The SysEx parser builds and matches the frame above and dispatches on the
command byte; the `40`/`44`/`45`/`4F` handlers are the same design as the DSP1000P's, which were read first and in
more depth.

## Open questions

- Whether a dump **receive over SysEx** (as opposed to the panel's DREN) is implemented — on the DSP1000P the
  incoming-dump path appears absent, and the same looks likely here, but it was not confirmed in this image.
- The exact bytes of the `44`/`45` replies for this model.
- Whether it exposes anything the DSP1000P does not.
