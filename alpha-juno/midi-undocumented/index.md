# Roland Alpha Juno-1 and Alpha Juno-2: undocumented MIDI

Everything the firmware accepts or sends that Roland's documents leave out. No firmware has been read for this folder and
nothing was tried on a unit, so this page holds only what others report and the questions a read should answer.

## Summary

None found by us. Roland documents a complete tone surface (APR, IPR, BLD and a handshake set); no message that presses
a key or returns the display is documented, and none is reported.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | IPR with parameter 48 | the tone-modify buttons send it; Roland says it is ignored on receipt. Whether any build acts on it is not known ([Q2](#Q2)) | documented (sent); not known (received) |
| R2 | An APR received with a name | the name is shown but not kept on write | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#Tone-APR)) |

## How it was found

From the documents and the reports linked above; no code was read. The images [MAME](https://github.com/mamedev/mame/blob/master/src/mame/roland/alphajuno.cpp)
names are the place to start ([boot-and-firmware.md](https://wiki.jamtronix.com/alpha-juno/boot-and-firmware/index.md#firmware-images)).

## Open questions

| ID | Question |
|---|---|
| Q1 | Does any build answer an Identity Request (`F0 7E 7F 06 01 F7`) or take operation codes beyond `35`–`37` and `40`–`4F`? |
| Q2 | Is IPR parameter 48 really ignored on receipt, or does it step the tone-modify values as the buttons do? |
| Q3 | Is there a message that sets the MIDI or tune/function settings, which Roland documents only as panel functions? |
| Q4 | What changed in the SysEx receiver between JU-1 1.4 and 1.5 and JU-2 1.2 and 1.4, which [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms) reports as a fix for one unit being disturbed by another's tone-name messages? |
| Q5 | Does the program have a hook for a cartridge (JU-2) like the cartridge hook found in the MKS-70's assigner ([MKS-70 R4](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md#R4))? |
