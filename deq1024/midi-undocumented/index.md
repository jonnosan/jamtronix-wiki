# Behringer DEQ1024: undocumented MIDI

## Summary

**None, and none is possible over MIDI: the unit has no MIDI port and no data port at all** ([hardware.md](https://wiki.jamtronix.com/deq1024/hardware/index.md)).
Its only digital connections carry AES/EBU and S/PDIF *audio*. So there is no control surface to probe and no
message, documented or not, for the unit to accept or send.

The control path that *does* exist is internal: the controller PIC18LF6621 scans the faders and switches and boots
and drives the DSP56364. Anything "undocumented" about this unit lives in that controller's flash, to be found by
reading the chip ([boot-and-firmware.md](https://wiki.jamtronix.com/deq1024/boot-and-firmware/index.md)), not on any wire.

## Messages

None: there is no MIDI or other data interface.

## How it was found

Not applicable. The absence of a MIDI port is from the panel and both manuals [documented]; the internal controller
and DSP are from opening one unit [measured 2 Jan 2027].

## Open questions

| ID | Question |
|---|---|
| Q1 | Does the controller's firmware hold anything beyond the EQ — a test or service mode reached by a power-on fader or switch combination? Only a flash read, or watching a unit, would tell |
| Q2 | What exactly passes over the AES/EBU and S/PDIF ports at each sample rate? These are audio interfaces, not control, but the CS8416 receiver's mode is unconfirmed |
