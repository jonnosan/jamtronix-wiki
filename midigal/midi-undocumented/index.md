# MidiSizer MidiGAL: undocumented MIDI

**No firmware has been read for this device**, so nothing here comes from the code.

## Summary

- The stock MIDIpal firmware is open source ([pichenettes/midipal](https://github.com/pichenettes/midipal)), so for
  that firmware there is nothing hidden to find: its source is the full description (inferred).
- MidiSizer's own firmwares are closed. Their pages describe the musical functions and some CCs, but not whether
  they keep the MIDIpal SysEx protocol, or what else they accept (documented absence).
- Against the usual targets: **test mode**: MidiSizer publishes a test firmware (`midigal_112`) with its source,
  a separate image rather than a mode (documented); **screen read** and **key press over MIDI**: none known.

## Messages

None found: no MidiSizer firmware has been read.

## How it was found

Desk research only (20 Dec 2026): the designer's pages, the MIDIpal manual and its source repository.

## Open questions

| ID | Question |
|---|---|
| Q1 | Do MidiSizer's firmwares answer the MIDIpal SysEx (`00 21 02 00 03`) settings and app-select commands, or a protocol of their own? |
| Q2 | MidiSizer's boot-loader manufacturer ID and packet format (the update files carry it) |
| Q3 | Does any MidiSizer firmware read the LCD or take key presses over MIDI? |
| Q4 | What the published test firmware (`midigal_112`) exercises |
