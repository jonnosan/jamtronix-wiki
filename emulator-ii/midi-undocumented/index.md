# Emulator II: undocumented MIDI

## Summary

**Scope: the board ROMs only, not the operating system.** The operating system that implements MIDI loads from
floppy at every start, and no OS disk image was read, so the MIDI surface the unit offers is still unknown: what
follows says only that the board ROMs carry none.

None found. No SysEx document for the Emulator II was found, and E-mu's 1985 service manual describes none; no one
else's report of an undocumented message was found either. The board ROM images in hand — main boot 2.1, the
hard-disk boot, scanner 2.1 and 3.1, the IP341 debug ROM and the hard-disk/SCSI ROM — were read off line, and none
of them carries any MIDI or SysEx handling: those ROMs are a floppy loader, the panel scanner, a service monitor and
Adaptec SCSI bridge code (code). What the computer port carries is the more likely place for more: it is RS-422 on
most units, and editors use it.

## Messages

None found. Related facts:

| ID | Item | What is known | Tag |
|---|---|---|---|
| U1 | Computer port | RS-232 on early units, RS-422 on most; Digidesign's Sound Designer used it, first from an Apple II | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |
| U2 | Modern editor | an EII editor for Mac OS X by [Wolfram Niessen](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/) changes presets over RS-422, through a USB adapter | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |
| U3 | CD-ROM | a CD-ROM drive and library made with Optical Media; one owner reports it connected by the RS-422 port, a review says SCSI | reported ([synth-diy.org EII list archive](https://synth-diy.org/yg-archives2/group/emulatorII-list/thread/11); [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |
| U4 | Debug ROM | the IP341 service EPROM gives a terminal monitor on the RS-232 port (memory, ports, disk tracks, tests); it runs from reset in the boot socket — a chip swap — so it is not a remote channel on a working unit, and it drives a plain serial terminal, not MIDI ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#e-mus-debug-rom)) | documented ([service manual](https://archive.org/details/e-mu_Emulator_II_Service_Manual)); code (dispatch, chip swap) |
| U5 | Board ROMs | boot 2.1, hard-disk boot, scanner 2.1 and 3.1, debug IP341 and the hard-disk/SCSI ROM were read off line; none carries MIDI or SysEx handling. The MIDI-capable OS loads from floppy and no disk image was read | code |

## How it was found

Desk research (the owner's manual online, E-mu's service manual, reviews, and the links above) plus an off-line
read of the board ROM images with a disassembler. Nothing was tried on a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the operating system accepts any SysEx |
| Q2 | The RS-422 protocol: which commands Sound Designer and the newer editors send |
| Q3 | What the OS on disk does with MIDI and SysEx: needs an OS disk image |
