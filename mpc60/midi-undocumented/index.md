# Akai MPC60: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

OS 2.14 was read. It has a SysEx receiver that checks for Akai's maker byte, `47`, so it may do more with Akai SysEx
than record it, but what the bytes after `F0 47` select was not decoded. No screen read and no key press over MIDI was
found: the display controller can be read back by the main CPU, but the keys belong to the panel processor, and nothing
found sends the display out. Nothing here was tried on a unit.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | `F0 47 …` (Akai) | the SysEx receiver (`0xDE758`) compares the stored maker byte with `47`; the command bytes after it and what each does were not decoded: present, not decoded. The owner's documents name no SysEx of the unit's own ([F2](https://wiki.jamtronix.com/mpc60/index.md#F2)) | code |
| U2 | MIDI Sample Dump Standard | send and receive screens in 2.14 (MIDI menu, item 6); the reviews of 1.0 and the MPC60-II report it ([E1](https://wiki.jamtronix.com/mpc60/midi-documented/index.md#E1), [E3](https://wiki.jamtronix.com/mpc60/midi-documented/index.md#E3)), and 3.1 removed it ([E4](https://wiki.jamtronix.com/mpc60/midi-documented/index.md#E4)). That it uses the universal non-real-time messages (`F0 7E`) is the standard's own, not traced in the code | code; reported; inferred (`7E`) |
| U3 | Screen read, key press | none found. The LCD controller's display memory can be read back by the 80186 ([H5](https://wiki.jamtronix.com/mpc60/hardware/index.md#H5)), but no message that sends it out was found; the keys and pads are scanned by the panel processor, which reports to the 80186 over its own serial line ([H2](https://wiki.jamtronix.com/mpc60/hardware/index.md#H2)). So one half of a remote panel is there in the hardware (a readable display), not exposed over MIDI. With the Akai command bytes not decoded (U1), the absence is not settled | code; reported ([MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |

Related facts that are not MIDI messages:

| ID | Item | What is known | Tag |
|---|---|---|---|
| R1 | RS-232C port (original MPC60) | on the rear panel, with no function in the software; in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) its receive line shares a serial chip with the panel processor, and the port was removed in favour of the SCSI option | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |
| R2 | Programs from floppy | the stock OS runs an executable `.SYS` file from floppy at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#boot-sequence)); a published example program queues MIDI clock bytes through the OS's own MIDI output routine | reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools)) |
| R3 | ME-35T | 2.14 has setup screens for Akai's ME-35T trigger-to-MIDI interface, beside external drum triggering, the MIDI input filter, soft thru, per-port channels and fixed or normal velocity | code (screen text) |
| R4 | Debug Functions | an engineering screen in 2.14, reached by no documented key: [D1](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#D1) | code |

## How it was found

OS 2.14 was read in Ghidra (image and quick start in [boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#ghidra-quick-start)):
the MIDI routines through the two serial chips' ports, and the SysEx receiver from its compare with `47`. The menu items
are the firmware's own screen text. The rest summarises Roger Linn Design's 3.1 manual and FAQ, two reviews, the
[MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) and the research notes of
[gzproduction95-a11y/mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools). Owners' forums
([mpc-forums.com](https://www.mpc-forums.com/)) answer scripts with 403 and were not read in full.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the command bytes after `F0 47` select (U1), and whether any of them dumps or loads data |
| Q2 | Whether any version answers a MIDI identity request |
| Q3 | Whether the serial channel behind the RS-232C socket was ever used for factory tests |
| Q4 | Which version first followed MIDI Time Code and Song Select |
| Q5 | Whether any SysEx reads the display memory back (U3): a trace of the Akai SysEx dispatch would settle it |
