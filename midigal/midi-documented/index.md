# MidiSizer MidiGAL: documented MIDI implementation

The MidiGAL has no MIDI implementation chart of its own. What is documented comes from two places: the
[MIDIpal manual](https://pichenettes.github.io/mutable-instruments-diy-archive/midipal/manual) for the stock
firmware, and MidiSizer's pages for each of its own firmwares. Restated here in our own words.

## Sources

The MIDIpal manual (HTML, firmware v1.4 era); the [MidiGAL page](https://midisizer.com/midigal/) and its comment
thread; the per-firmware pages such as [MidiDisp](https://midisizer.com/midigal/mididisp/) and
[MidiSeq](https://midisizer.com/midigal/midiseq-sequencer/). Details in [sources.md](https://wiki.jamtronix.com/midigal/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| C1 | SysEx header (MIDIpal firmware) | `F0 00 21 02 00 03 <command> <argument> <payload> <checksum> F7`: Mutable Instruments' ID, product `00 03` | documented |
| C2 | Payload encoding | each byte sent as two nibbles, high first | documented |
| C3 | Checksum | the sum of the payload bytes, modulo 256, sent as two nibbles | documented |
| C4 | Channels | each app has one output channel setting; some apps also listen on it | documented |

## Messages

### SysEx (MIDIpal firmware)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M1 | command `01`, argument = size (≤ 32) | write a block into the settings EEPROM; the payload starts with the 2-byte address | MIDIpal manual | documented |
| M2 | command `02`, argument = app number | switch to that app; the unit reboots into it | MIDIpal manual | documented |
| M3 | command `11`, argument = size | request a block; payload = 2-byte address. Argument 0 dumps the whole EEPROM; sizes over 32 come back in 32-byte chunks about 150 ms apart | MIDIpal manual | documented |
| M4 | `sysxdump` (menu item) | sends a SysEx backup of all settings | MIDIpal manual | documented |

### Clock and transport (MIDIpal firmware)

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| M5 | Clock, Start, Stop | each clocked app has an internal or external clock setting; on external it needs Start, clock and Stop to run | MIDIpal manual | documented |
| M6 | Continue, Song Position | not mentioned | MIDIpal manual | documented (absence) |
| M7 | pass-through | the monitor and BPM apps forward everything; the clock-source app forwards everything except clock; the generator apps' behaviour is not stated | MIDIpal manual | documented |

### MidiSizer's own firmwares (outline)

| ID | Firmware | MIDI it documents | Source | Tag |
|---|---|---|---|---|
| M8 | all | every MidiSizer firmware syncs to MIDI clock or runs on its own clock; no audio or trigger sync | MidiGAL page comments | documented |
| M9 | MidiDisp | notes on one input channel spread over up to 8 output channels (cyclic, voice-stealing, random, by velocity, or stacked), other channels passed through; 100 programs, chosen by Program Change after Bank Select MSB/LSB = 7F | [MidiDisp page](https://midisizer.com/midigal/mididisp/) | documented |
| M10 | MidiArp | an arpeggiator; auto-start on a note, on MIDI Start (then also Stop and Continue), or both; learnable CC control of its parameters; Program Change selects one of 100 memories | MidiArp page | documented |
| M11 | MidiSeq | a polyphonic step sequencer; clock `int`, `ext`, `intOut`, `extOut` (the last two also pass Start/Stop on) | [MidiSeq page](https://midisizer.com/midigal/midiseq-sequencer/) | documented |
| M12 | MidiGrids | Mutable Grids as a MIDI drum generator; CCs 14–21 for fills, map X/Y, chaos and accent | MidiGAL page comments | documented |

## Where the unit differs from the documents

Not studied: nothing has been tried on a unit for this write-up.
