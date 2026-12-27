# Emulator II: undocumented MIDI

## Summary

None found. No firmware was read and no SysEx document for the Emulator II was found; no one else's report of an
undocumented message was found either. What the computer port carries is the more likely place for more: it is
RS-422 on most units, and editors use it.

## Messages

None found. Related facts:

| ID | Item | What is known | Tag |
|---|---|---|---|
| U1 | Computer port | RS-232 on early units, RS-422 on most; Digidesign's Sound Designer used it, first from an Apple II | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |
| U2 | Modern editor | an EII editor for Mac OS X by Wolfram Niessen changes presets over RS-422, through a USB adapter | reported ([gearnews, Nov 2023](https://www.gearnews.com/emu-emulator-ii-how-i-upgraded-a-1984-sampler-for-modern-production/)) |
| U3 | CD-ROM | a CD-ROM drive and library made with Optical Media; one owner reports it connected by the RS-422 port, a review says SCSI | reported ([synth-diy.org EII list archive](https://synth-diy.org/yg-archives2/group/emulatorII-list/thread/11); [Sound On Sound, Sep 2000](https://www.soundonsound.com/reviews/emu-systems-emulator-ii)) |

## How it was found

Desk research only: the owner's manual online, reviews, and the links above.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whether the operating system accepts any SysEx |
| Q2 | The RS-422 protocol: which commands Sound Designer and the newer editors send |
| Q3 | What the 1986 debug ROM offers ([boot-and-firmware.md](https://wiki.jamtronix.com/emulator-ii/boot-and-firmware/index.md#firmware-images)) |
