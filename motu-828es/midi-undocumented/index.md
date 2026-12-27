# MOTU 828es: undocumented MIDI

## Summary

**Not traced yet.** This was an initial container-and-identity read. The 828es has DIN MIDI, and the AVB platform
can tunnel MIDI over the network or USB, but whether and where MIDI is read or acted on lives in the
`MOTUAVBController` daemon (an ordinary ARM-Linux userland ELF) and in the kernel, neither disassembled in this
pass. The device's own **web/OSC API** is the documented control surface; any undocumented endpoint would be in
that daemon. Nothing was sent to a unit. [code (what was located); not yet traced (the behaviour)]

## Messages

None listed.

## How it was found

Not applicable yet. The daemon and the AVB stream configuration were located in the ext2 root filesystem; the MIDI
and control code was not read.

## Open questions

| ID | Question |
|---|---|
| Q1 | Where and how MIDI is read, and whether it is tunnelled to the host over AVB or USB |
| Q2 | Any undocumented endpoint in `MOTUAVBController` beyond MOTU's published Web and OSC APIs |
| Q3 | Anything the unit answers on real hardware (nothing was tried) |
