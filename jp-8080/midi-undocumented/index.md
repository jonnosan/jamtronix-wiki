# Roland JP-8080: undocumented MIDI

## Summary

None found. No firmware was read for this folder, and the projects that run the JP-8080's program report no SysEx beyond
Roland's. One fact from [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp) ties the documented map to memory: the rack
firmware keeps its system parameters in SRAM in the same order as the system dump.

## Messages

| ID | Message | Function | Tag |
|---|---|---|---|
| X1 | system area (`00 00 00 00`) | held at SRAM `217010` in system-dump order; the remote keyboard channel (offset `18`) at `217028` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp)) |
| X2 | a rack patch dump | arrives in two DT1 messages, the second at address offset `01 72` | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp)) |

## How it was found

From Gearmulator's JE-8086 source, which models the JP-8080's MIDI inputs around the firmware. No unit was tried.

## Open questions

| ID | Question |
|---|---|
| Q1 | The JP-8000 update SMF's packet format, and whether a JP-8080 update loader exists in its program |
| Q2 | Whether either model has a test mode, and its keys |
| Q3 | Whether the Identity Reply's software revision bytes change with the OS version |
