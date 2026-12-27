# Akai S950: undocumented MIDI

Everything the firmware accepts or sends that no Akai document read here describes. No firmware was read and no unit
tried.

## Summary

None found. The S900's stock OS is reported to answer three service messages, peek, poke and call
([S900 page](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#messages); reported by [SuperOS303](https://superos303.com/doc/s900)).
The S950 descends from it, so it may answer them too (inferred), but no one has reported it.

## Messages

None found.

## How it was found

Searched: the manual, reviews, [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/s900.cpp),
the [S950FX](https://s950fx.com) and [polynominal.com](https://polynominal.com/akai-s950) pages, owners' forums. None
describes a message beyond the documented ones.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether `F0 47 cc 0E 40 00 00 …` (the S900's PEEK, [U1](https://wiki.jamtronix.com/s900/midi-undocumented/index.md#messages)) reads memory on an S950 |
| Q2 | The S950's model byte and how its SysEx numbers samples above 31 |
| Q3 | How double-speed dumps are negotiated, and at what rate the port runs then |
| Q4 | Whether the S950 also has the S900's service memory monitor after a fault |
