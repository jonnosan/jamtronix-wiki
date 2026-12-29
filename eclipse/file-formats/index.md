# Eventide Eclipse: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal memory, battery-backed, checksummed | user programs 0–99, saved setups, the current SETUP and LEVELS values, user group names | panel; MIDI or serial dump | documented |
| M2 | system memory | the operating system and factory programs 100–499 (800 and up from 4.01) | software update only | documented (what is updated); inferred (a separate area) |
| M3 | CompactFlash card | programs 500–999 and setups; also an upgrade card's files | the card slot; a PC card reader | documented |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Card filesystem | FAT; FAT32 from 4.01; programs can be copied with a PC card reader | documented |
| R2 | Program | not decoded; holds one or two algorithms, their parameters and routing, hot keys, modulation patches, the tempo, and database flags (source, effect type, user groups) | documented (the contents) |
| R3 | Setup | not decoded; all machine settings except the program; tagged with the software version that saved it | documented (the contents) |
| R4 | Dumps | SysEx: current program, internal programs, system setup; not decoded | documented (that they exist) |
| R5 | Upgrade card | the files from Eventide's card upgrade zip; not decoded | documented (that it exists) |
