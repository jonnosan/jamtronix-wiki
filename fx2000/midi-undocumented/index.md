# Behringer Virtualizer 3D FX2000: undocumented MIDI

Nothing undocumented is known yet. No FX2000 firmware has been read, and no message outside the manual has been sent
to a unit.

## Summary

None found, and not yet looked for on a unit. The two Virtualizer relatives that have been read, the
[DSP1000P](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md) and the [DSP2024P](https://wiki.jamtronix.com/dsp2024p/midi-undocumented/index.md), answer an
undocumented SysEx set in the frame `F0 00 20 32 dd mm cc F7` (identify, meter and settings reads, a whole-unit
dump on request) [code, on those units]. The FX2000 seen here has a different controller and DSP
([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md)), so whether it shares that set is an open question [inferred].

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | none known | — | not tried; no firmware read (inferred) |

## How it was found

Not yet studied. No image of the FX2000's program exists in public, and its controller's flash has not been read.

## Open questions

- Does the unit answer the relatives' identify command, with the DSP2024P's model byte `10`, the DSP1000P's `07` or
  `7F` for any model: `F0 00 20 32 7F 10 40 F7`?
- What header and model byte does the panel's DUMP carry? A captured dump would answer it without opening anything.
- Is there a power-on key that shows the firmware version, as STORE + COMPARE does on the DSP2024P?
