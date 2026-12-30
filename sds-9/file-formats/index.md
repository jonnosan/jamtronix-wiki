# Simmons SDS 9: file and filesystem formats

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 6116 SRAM, 2 KB, battery-backed, at `0xE000` (mirrored to `0xFFFF`) | 20 user kits, the footswitch kit sequence, the MIDI settings | panel; tape; MIDI | documented; reported (the chip and its address: [owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| M2 | program EPROM | 20 factory kits | read only | documented (factory kits); inferred (where) |
| M3 | snare and rim EPROMs | 8-bit samples: snare head, rim sounds A and B, cross-stick | swapped by hand; written on an EPROM blower | documented |
| M4 | cassette | all kits, parameters and echo settings | Tape Out, Tape In | documented |

## Formats

| ID | Item | Layout | Tag |
|---|---|---|---|
| R1 | Sound EPROM | raw 8-bit samples read in address order by a counter from 0 and played through a DAC0800; 8 KB or 16 KB by a switch | reported ([owner's schematic](https://archive.org/details/sm_SDS9-schematics)) |
| R2 | Kit | not decoded; the parameters per drum are the knobs listed in [hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#K2) | not known |
| R3 | Tape and MIDI dumps | not decoded; tape in and MIDI in share the serial port, so the tape dump is presumably the same serial bytes ([hardware.md](https://wiki.jamtronix.com/sds-9/hardware/index.md#I3)) | not known; inferred (shared path) |
