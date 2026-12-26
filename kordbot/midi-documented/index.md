# ISLA KordBot: documented MIDI implementation

What the maker documents for the KordBot+ firmware, restated. ISLA publishes no MIDI implementation chart and no
SysEx document; everything here is from the manual's MIDI, sequencer and setup sections.

## Sources

The KordBot+ user manual (firmware build of 30 Sep 2026), and the first-generation user guide (2017) where it
differs. Details in [sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md).

## Conventions

| ID | Item | Value | Tag |
|---|---|---|---|
| N1 | Ports | USB (power, MIDI and SD-card mass storage), 5-pin DIN in and out, Bluetooth (BLE) MIDI | documented |
| N2 | Per-port switches | MIDI In, MIDI Out and Clock Out are each switched on or off per port (USB, DIN, BLE); a port that is off sends nothing; MIDI Thru copies all input to the other ports | documented |
| N3 | Channels | the play modes send on the F1 Play Channel (1–16, default 1); each sequencer track has its own channel (default: the track number) and its own port choice; the metronome has its own channel | documented |
| N4 | SysEx | none documented | documented (absence) |

## Messages

### Sent

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| T1 | Note on/off | keys, chords, arpeggiator, strums, sequencer; velocity from a set value (default 100) plus random spread | manual | documented |
| T2 | Control change | encoders E2–E8 (any CC, assignable); sequencer lanes (defaults CC 7, 74, 73, 72); the touch strip (CC, CC 1); the footswitch (default CC 64) | manual | documented |
| T3 | Pitch bend | the touch strip, in its bend mode | manual | documented |
| T4 | Program change | the "Prog" encoder (0–127); each track can also send a program change, bank and volume every time the sequencer starts | manual | documented |
| T5 | Start, Stop | Start when the sequencer starts; Stop and all notes off when it stops | manual | documented |
| T6 | Clock | when Clock Out is on: free-running, or only while the sequencer plays | manual | documented |

### Received

| ID | Message | Function | Source | Tag |
|---|---|---|---|---|
| R1 | Note on/off | external control: **Shared** (one channel; notes in the pad octave play mem pads M1–M12, the rest are keyboard notes) or **Split** (a mem-pad channel and a keyboard channel); in Key+Mod a keyboard note plays the selected chord shape on that root | manual | documented |
| R2 | Pitch bend, CC, channel aftertouch | passed on to the play channel | manual | documented |
| R3 | Clock | source Internal, DIN or USB; the arpeggiator and sequencer follow it; if it stops for more than half a second the unit falls back to its own clock | manual | documented |

The first-generation firmware ran an internal timebase of 240 ppq and synced at 24 ppq (documented, 2017 guide).

## Where the unit differs from the documents

The documented messages have not been checked one by one on a unit; what the firmware does beyond them is in
[midi-undocumented.md](https://wiki.jamtronix.com/kordbot/midi-undocumented/index.md). The manual does not say whether a received Start starts the sequencer, or
whether Continue and Song Position Pointer are used; treat them as unsupported until tried.
