# Emulator (Emulator I): undocumented MIDI

## Summary

None found. **A stock Emulator has no MIDI**, and the boot ROM carries no MIDI or SysEx code. E-mu added MIDI near
the end of production, and retrofit kits with MIDI are reported, but no document describing what such a unit sends
or receives was found, and the operating system that would implement it loads from floppy and is not in hand.

## Messages

None found.

| ID | Item | What is known | Tag |
|---|---|---|---|
| U1 | Boot ROM | the descrambled 1 KB boot ROM has no MIDI or SysEx handling: it initialises the hardware and loads the OS from floppy. Any MIDI would be in the disk-loaded OS, not read here | code |
| U2 | MIDI from E-mu | listed as the last of the later additions, after multisampling and the CV/gate interface | reported ([Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| U3 | MIDI retrofit | some units were fitted with MIDI later; a version with MIDI and a filter is said to have been sold as a retrofit kit | reported ([Vintage Synth Explorer](https://www.vintagesynth.com/e-mu/emulator); [sequencer.de](https://sequencer.de/syns/emu/Emulator1_EmulatorI.html)) |

## How it was found

The 1 KB Z80 boot ROM was read off line from public EPROM dumps and descrambled (see
[boot-and-firmware.md](https://wiki.jamtronix.com/emulator/boot-and-firmware/index.md)); it contains no MIDI code. The rest is desk research: the magazine
articles and the sites linked above. No OS disk image was read and no unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | Whose MIDI retrofit it was, and which messages it handles |
| Q2 | What the RS-232 port accepts without E-mu's interface software |
| Q3 | Whether the disk-loaded OS has diagnostics; the boot ROM has none |
