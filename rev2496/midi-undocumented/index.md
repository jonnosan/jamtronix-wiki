# Behringer REV2496: undocumented MIDI

Everything the firmware accepts or sends that no Behringer document describes.

## Summary

**Not yet written up.** The 1.2 firmware has been disassembled, but its MIDI handling is not described here yet. The
documented set is already
unusually wide: a remote panel (every key and encoder) and a screen dump are in Behringer's own MIDI implementation
([midi-documented.md](https://wiki.jamtronix.com/rev2496/midi-documented/index.md)).

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | (none listed yet) | | — |

## How it was found

Nothing is listed yet. The application is ARM7 code with the DSP's program inside it
([boot-and-firmware.md](https://wiki.jamtronix.com/rev2496/boot-and-firmware/index.md)) [code].

## Open questions

- Does the running application accept `34` flash blocks, as the DEQ2496's does? That would make the update path a
  hazard for any script sending SysEx.
- What does `01` (identify) answer, word for word?
- Are there SysEx commands beyond the documented ones (the DEQ2496 has several more of the same family)?
- Do the effect NRPNs work on 1.2 ([midi-documented.md](https://wiki.jamtronix.com/rev2496/midi-documented/index.md), D1)?
- Does the boot loader answer anything but `34`?
