# Roland Alpha Juno-1 and Alpha Juno-2: undocumented MIDI

Everything the firmware accepts or sends that Roland's documents leave out. JU-1 2.6U and JU-2 2.5U were read for their
SysEx receive; nothing was tried on a unit.

## Summary

None. Both programs take only what Roland documents: after `F0 41`, operation `35`, `36`, `37` or `40`–`4F`, the unit
number, then `23`; anything else is dropped, so there is no reply to an Identity Request. IPR parameters from `30` (48)
up are dropped, as Roland says (code). No message presses a key or returns the display.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| R1 | IPR with parameter 48 | the tone-modify buttons send it; on receipt every parameter from 48 up is dropped, as Roland says | documented; code (JU-1 2.6U, JU-2 2.5U) |
| R2 | An APR received with a name | the name is shown but not kept on write | reported ([llamamusic](https://llamamusic.com/mks50/mks-50_info.html#Tone-APR)) |

## How it was found

From JU-1 2.6U and JU-2 2.5U ([sources.md](https://wiki.jamtronix.com/alpha-juno/sources/index.md#firmware-builds-read)), 8051 code. The receiver at `0x2022`
(the same address in both) checks the bytes by position: `41`, then `35`, `36` or `37`, or any of `40`–`4F`; then the
unit number against RAM `0x6B`, then `23`. A parameter number below `24` is a tone value, `24`–`2D` a name character,
and from `30` up the message is dropped.

## Open questions

| ID | Question |
|---|---|
| Q3 | Is there a message that sets the MIDI or tune/function settings, which Roland documents only as panel functions? |
| Q4 | What changed in the SysEx receiver between JU-1 1.4 and 1.5 and JU-2 1.2 and 1.4, which [llamamusic](https://llamamusic.com/mks50/mks-50_info.html#roms) reports as a fix for one unit being disturbed by another's tone-name messages? |
| Q5 | Does the program have a hook for a cartridge (JU-2) like the cartridge hook found in the MKS-70's assigner ([MKS-70 R4](https://wiki.jamtronix.com/mks-70/midi-undocumented/index.md#R4))? |
