# MidiSizer MidiGAL: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/midigal/boot-and-firmware/index.md); how a dump travels over MIDI is in the midi-* files.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| T1 | ATmega328P EEPROM | app settings; written as soon as a value is edited (no save step) | MIDIpal SysEx block read/write ([midi-documented.md](https://wiki.jamtronix.com/midigal/midi-documented/index.md)) | documented |
| T2 | external I²C EEPROM (optional) | MidiSizer firmwares' memories (for example 100 MidiArp memories, 64 MidiSeq sequences) | not described | inferred (which firmware uses it) |

## Formats

**MIDIpal firmware:** the settings are raw EEPROM blocks, addressed by the SysEx block commands; their layout is
the firmware's own source, [pichenettes/midipal](https://github.com/pichenettes/midipal) (documented; not
restated here). **MidiSizer firmwares:** not decoded.
