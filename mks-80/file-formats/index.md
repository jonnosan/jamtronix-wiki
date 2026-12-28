# Roland MKS-80: file and filesystem formats

What user data the MKS-80 stores and how. The messages are in [midi-documented.md](https://wiki.jamtronix.com/mks-80/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM on the CPU board: TC5517 static RAMs of 2 KB each (the parts list names a TC5517APL and a TC5517AP; for IC6 service asks for a low-current TC5517APL or MB8416); battery 3 V, data lost below 2 V | 64 tone memories and 64 patch presets (8 banks of 8, numbered 11–88) | panel, MIDI | documented |
| M2 | M-64C cartridge, 8 KB | two blocks, A and B, each 64 tones and 64 patches; its own protect switch | Save/Load to cartridge | documented |
| M3 | MIDI | all or chosen banks, by the panel's SAVE and LOAD or by the handshake | function switch III | documented; handshake reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |

## Formats

### Patch and tone

| ID | Item | Value | Tag |
|---|---|---|---|
| F1 | Tone | the VCO, VCF, VCA, envelope and LFO settings of one section | documented |
| F2 | Patch | one or two tone numbers, key mode (whole, split 1, split 2, dual), balance, hold and other performance settings; a patch does not contain the tone itself | documented |
| F3 | DAT record | 62 bytes for each of the four patches in a block: one tone block and one patch block | reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |
| F4 | APR | one message for each of upper patch, lower patch, upper tone and lower tone | reported ([MidiKraft-roland-mks80](https://github.com/christofmuc/MidiKraft-roland-mks80)) |

The field order is not decoded here; the MidiKraft code carries it. Rev 4 and Rev 5 units read the same data but sound
slightly different with it (documented: [service notes](https://archive.org/details/roland_MKS-80_MPG-80_SERVICE_NOTES_2nd)).
