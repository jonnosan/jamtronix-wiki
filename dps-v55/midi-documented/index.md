# Sony DPS-V55 and DPS-V77: documented MIDI implementation

What Sony documents, restated in our own words. Nothing was tried on a unit.

## Sources

The [DPS-V55M operating instructions](https://www.manualsdir.com/manuals/151933/sony-dps-v55m.html) (System
operations and the chart) and the [DPS-V77 chart](https://www.manualslib.fr/manual/81327/Sony-Dps-V77.html?page=92).
Sony's MIDI guide with the SysEx bytes was not found. Details in [sources.md](https://wiki.jamtronix.com/dps-v55/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Channel | 1–16, remembered; omni on or off | documented |
| N2 | MIDI Out/Thru | one socket, set to Thru (a copy of In) or Out (the unit's bulk data); it must be Out for a bulk transfer | documented |
| N3 | SysEx header | not in the manual; Sony's maker ID is `4C` ([midi.org](https://midi.org/sysexidtable)) | inferred |

## Messages

### DPS-V55

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | Program change | selects a program through the MIDI program table (any program change to any of programs 1–400) | System, MIDI Tabl | documented |
| M2 | Control change 7 | master level; play mode only | chart note 1, 3 | documented |
| M3 | Control change 4 | the TAP key; play mode only | chart note 2, 3 | documented |
| M4 | Control changes 0–31, 64–120 | recognised | chart | documented |
| M5 | Bulk transfer | System, MIDI Bulk: Sys (system settings) or a range of user programs from #201 to #400, sent with ENTER | System, MIDI Bulk | documented |

### DPS-V77

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| V1 | Control sources | up to six per patch: controllers 0–31 and 64–120, note number, velocity, pitch bend, channel aftertouch, pedals 1 and 2, MIDI clock (30–250 BPM) | chart; review | documented; reported ([Sound On Sound](https://www.soundonsound.com/reviews/sony-dpsv77)) |
| V2 | Notes | recognised (0–127) as control sources; they make no sound | chart | documented |
| V3 | Exclusive output | a Tx-Sw setting says which SysEx the unit sends, apart from bulk transfers (Bulk-Tx); Rx-Sw sets what it receives | the manual's MIDI setup pages | reported ([ManualsLib](https://manualslib.fr/manual/81327/Sony-Dps-V77.html?page=27)) |

## Where the unit differs from the documents

Nothing was tried on a unit.
