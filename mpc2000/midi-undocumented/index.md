# Akai MPC2000 and MPC2000XL: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

**None found.** The MPC2000XL's OS 1.20 was read (code): it handles Universal SysEx (`7E` and `7F`) and records other SysEx as sequence
events ([how the documented messages are handled](https://wiki.jamtronix.com/mpc2000/midi-documented/index.md#where-the-unit-differs-from-the-documents)); no Akai command set,
remote-panel message or screen dump was found in it. That is "not found in the read", not proven absent. No published source reports
MIDI behaviour beyond the manuals either. The panel processor sends its key and pad events to the V53 on a serial line of its own, while
MIDI IN and OUT are on a separate MB89371A (reported: [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp); the MAME-based [dariuszchynek/mpc2000xl-emulator](https://github.com/dariuszchynek/mpc2000xl-emulator)
also feeds panel events as serial messages), so nothing arriving on MIDI is wired to look like a key press (inferred). The Classic's OS
was not read.

## Messages

None found. What was looked for:

| ID | Looked for | Result | Tag |
|---|---|---|---|
| L1 | An Akai (`47`) command or bulk message | none: the `47` compares in the code are not tied to a MIDI input. The [MPC3000](https://wiki.jamtronix.com/mpc3000/midi-undocumented/index.md) read found an Akai event framer; no counterpart was found here | code (not found in the read) |
| L2 | A screen read or key press over MIDI | none: the V53 only writes the LCD, and the keys are scanned by the µPD78C10 | code (not found in the read); reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp)) |
| L3 | Bulk transfer of programs or sequences | none over MIDI: they move by disk (FAT12 or FAT16 on floppy, SCSI, ATA on the XL); only Sample Dump moves sounds over MIDI | code; documented (Sample Dump) |

## How it was found

The XL manual, the MPC2000 service manual, [MAME's driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc2000.cpp), the emulators' notes and reviews were read; then the XL OS 1.20
image was read in Ghidra ([Ghidra quick start](https://wiki.jamtronix.com/mpc2000/boot-and-firmware/index.md#ghidra-quick-start)). The MIDI routines were found by their use of the serial chip's I/O port
`0x182`, and the Universal SysEx branch from there. No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether any SysEx besides Sample Dump and MMC is acted on |
| Q2 | Whether the [mod pack](https://github.com/dariuszchynek/mpc2000_2000xl_mod_pack)'s changes touch MIDI handling |
| Q3 | Whether the sampler answers a Universal Identity Request |
| Q4 | Whether the Classic's OS handles SysEx the same way |
