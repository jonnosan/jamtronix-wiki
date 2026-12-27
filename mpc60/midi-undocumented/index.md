# Akai MPC60: undocumented MIDI

Everything the firmware accepts or sends that no maker's document for this device describes.

## Summary

None found. No source read for this page reports a SysEx command set of the MPC60's own (dumps, a remote front panel, a
screen read, an identity reply), and no test or service mode reached over MIDI. The firmware was not read here.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| U1 | none found | the sources checked describe only the documented messages and SysEx recorded as sequence data | documented; reported |

Related facts that are not MIDI messages:

| ID | Item | What is known | Tag |
|---|---|---|---|
| R1 | RS-232C port (original MPC60) | on the rear panel, with no function in the software; in [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) its receive line shares a serial chip with the panel processor, and the port was removed in favour of the SCSI option | reported ([Music Technology, April 1988](https://www.muzines.co.uk/articles/akai-mpc60/1079), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp)) |
| R2 | Programs from floppy | the stock OS runs an executable `.SYS` file from floppy at power-on ([boot-and-firmware.md](https://wiki.jamtronix.com/mpc60/boot-and-firmware/index.md#boot-sequence)); a published example program queues MIDI clock bytes through the OS's own MIDI output routine | reported ([mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools)) |

## How it was found

Not by reading firmware. This page summarises Roger Linn Design's 3.1 manual and FAQ, two reviews, the
[MAME driver](https://github.com/mamedev/mame/blob/master/src/mame/akai/mpc60.cpp) and the research notes of
[gzproduction95-a11y/mpc60-dev-tools](https://github.com/gzproduction95-a11y/mpc60-dev-tools). Owners' forums
([mpc-forums.com](https://www.mpc-forums.com/)) answer scripts with 403 and were not read in full.

## Open questions

| ID | Question |
|---|---|
| Q1 | What the OS does with SysEx addressed to Akai (`47`) or to the universal IDs, beyond recording it |
| Q2 | Whether any version answers a MIDI identity request |
| Q3 | Whether the serial channel behind the RS-232C socket was ever used for factory tests |
| Q4 | Which version first followed MIDI Time Code and Song Select |
