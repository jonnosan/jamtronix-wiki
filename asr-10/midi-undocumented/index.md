# Ensoniq ASR-10 and EPS-16 Plus: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**A serial monitor on the MIDI port, in the boot ROM**: ASCII commands in, ASCII replies out, reading and writing memory and showing the CPU's registers; it backs the hidden register and instruction monitor pages, and the unit falls into it on any unhandled CPU exception (code: [B11](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#B11)). No unit was tried, and its command syntax is not decoded. No SysEx message beyond Ensoniq's specification was found in the boot ROM 1.50B or OS 3.53; the read also did not find where the documented SysEx commands are parsed (Q4). What owners report about the documented messages (the virtual button press, floppy reads during SysEx) is under [where the unit differs](https://wiki.jamtronix.com/asr-10/midi-documented/index.md#where-the-unit-differs-from-the-documents). The ASR-X, a later and different machine, has its own reverse-engineering project, [the ASR-X hack page](http://www.gweep.net/~shifty/music/asrxhack/) cited by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/ensoniq/esqasr.cpp); it is not covered here.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | ASCII text on MIDI IN and OUT, when the monitor runs | memory read and write, register display (`0xFFF89D46`, on DUART channel B); reached from the GPR and INSTRUCTION MONITOR pages and on any unhandled CPU exception | code |

## How it was found

Searched the [Ensoniq EPS/ASR knowledge base](https://ensoniqsamplers.com/epsasr/020.html), the SysEx tools ([summitt/EnsoniqEPS16Plus](https://github.com/summitt/EnsoniqEPS16Plus), [alextalan/EPS16plusSmasher](https://github.com/alextalan/EPS16plusSmasher), [martincurkovic/AKAISDS](https://github.com/martincurkovic/AKAISDS)), the emulators ([dudumil/Ensoniq-ASR-10-Emulator](https://github.com/dudumil/Ensoniq-ASR-10-Emulator), [peroberg/OpenASR](https://github.com/peroberg/OpenASR)) and MAME.

Then the boot ROM 1.50B and OS 3.53 were read in Ghidra ([R1 to R3](https://wiki.jamtronix.com/asr-10/sources/index.md#firmware-builds-read)): the MIDI port's interrupt and the monitor are in the ROM; the OS holds no MIDI interrupt, and byte-by-byte scans of both images found no test of a received byte against `F0`, `F7` or Ensoniq's `0F`.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the jump to the Edit screen on a virtual button press can be avoided (a particular page, an OS version before 3.53) |
| Q2 | The monitor's command syntax, and whether a host can drive the register and instruction monitors over MIDI without a crash ([B11](https://wiki.jamtronix.com/asr-10/boot-and-firmware/index.md#B11)) |
| Q3 | Whether the ASR-10 answers a Universal Identity Request |
| Q4 | Where the documented SysEx commands ([midi-documented.md](https://wiki.jamtronix.com/asr-10/midi-documented/index.md)) are parsed: owners' tools use them on real units, but neither image shows a compare of a received byte with `F0` or `0F`, and the MIDI interrupt's RAM pointer `0xDE` is not set by any literal store in either image; table-driven or computed dispatch would hide it from such scans |
