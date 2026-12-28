# TC-Helicon VoicePrism Plus: undocumented MIDI

## Summary

None found by reading firmware: no image was read. What TC never published is the byte layout of the upload files
and dumps, and the groups its own SysEx document marks reserved. The facts below come from TC's service documents and
are tagged as such.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | the internal `Upload` SysEx file | opens the upload screen on every unit that receives it, without the panel code; for technicians only | documented (TC's upgrade guide); bytes not published |
| X2 | the `ClearFlash` SysEx file | erases the host program flash, with every preset and setting; takes several seconds | documented; bytes not published |
| X3 | the `VPxxx` SysEx file | the host program, sent after the erase; the unit restarts when it ends | documented; bytes not published |
| X5 | Groups 10 and 12–19, and group 7 parameter 0, of the parameter-edit message | marked reserved, not to be used | documented (as reserved); what they do not known |
| X6 | the `02 00 01 05 01 01` and `01 00 00` around the group, voice and parameter bytes | fixed bytes whose meaning TC does not give; very probably a command, a device or address prefix and a value-size field | inferred |
| X7 | Universal Identity Request | not in the chart; whether the unit answers not known | not known |

## How it was found

From TC's [VoicePrism upgrade guide](https://web.archive.org/web/2024/https://service-tcgroup.tcelectronic.com/files/Tech_Service/VoicePrism/Guides/How-To-Upgrade.pdf)
and the [VP+ SysEx document](https://web.archive.org/web/20101231170845/http://www.tc-helicon.com/download/manuals/voiceprismplus/Voice_Prism_Plus_Sysex_Manual.pdf).
No firmware was read and nothing was sent to a unit.

## Open questions

| ID | Question |
|---|---|
| Q1 | The layout of the upload files: header, block size, checksum, where each block is written |
| Q2 | Where the loader that survives a flash erase lives (the host processor's own ROM, a protected flash block, or elsewhere) |
| Q3 | What the reserved parameter groups do, and whether a parameter request exists |
| Q4 | The dump and group-edit message layouts |
| Q5 | Whether the panel can be read or pressed over MIDI |
| Q6 | How the VoiceCraft card's software is sent to it |
