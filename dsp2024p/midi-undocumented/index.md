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
| X1 | `40` | identify | asks what the unit is | `F0 00 20 32 ch 10 00 00 00 F7`; the DSP1000P has `00 01 01` in the last three places. What they mean is not known | code |
| X2 | `44` | read meters | the two level meters, read live from the DSP | the two meter words and three zero bytes, packed 7 into 8, as on the DSP1000P | code |
| X3 | `45` | read settings | the settings as bits | two bytes. First: bit 0 effect in, bit 1 internal mix, bits 2–3 `SER1` / `SER2` / `PARA`, bit 4 stereo in. Second: bits 0–1 program-change mode, 2–3 controller mode (the DSP1000P has these two the other way round), bit 4 Omni, bit 5 store enabled, bit 6 the bank for incoming program changes (1 = user) | code |
| X4 | `4F` | whole-unit dump | sends the entire store (all presets and settings) on request, without touching the panel | 1,184 bytes, ending in `AllOK` | code |

A model byte of `7F` is accepted for any model, on the DSP1000P too, so by the code `F0 00 20 32 7F 7F 40 F7` is answered by
both [code].

There is no fifth command, and a dump can only be received after starting it on the panel (the DREN page). The unit then
checks the header but no checksum, writes the whole store and restarts [code].

## How it was found

The DSP2024P's program EPROM was dumped, the D3/D4 data-line scramble undone ([hardware.md](https://wiki.jamtronix.com/dsp2024p/hardware/index.md)), and the
image disassembled as 8051 (Ghidra). The SysEx parser builds and matches the frame above and dispatches on the
command byte; the `40`/`44`/`45`/`4F` handlers are the same design as the DSP1000P's, which were read first and in
more depth.

## Open questions

- What the last three bytes of the `40` reply stand for.
- Everything here is read from the code; none of it was tried on a unit.
