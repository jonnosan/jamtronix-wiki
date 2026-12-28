# E-mu Procussion: file and filesystem formats

The SysEx frames are in [midi-documented.md](https://wiki.jamtronix.com/procussion/midi-documented/index.md); the parameter tables are in E-mu's
[operation manual](https://manualshive.com/en/manual/emu/procussion/2405024).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | battery-backed RAM | 64 user kits, the master settings (with the 16 channels' kit, volume and pan), the program/kit map, two user zone maps | panel; SysEx | documented |
| M2 | ROM | 64 factory kits, the factory stacks, the instruments and samples | read only | documented |
| M3 | none removable | no card or disk; MIDI SysEx is the only backup | — | documented |

## Formats

### Kit (command `01`)

| ID | Part | Contents | Tag |
|---|---|---|---|
| R1 | kit number | two bytes, low first | documented |
| R2 | general kit parameters | in parameter order, 1 or 2 bytes each by their size ([P1](https://wiki.jamtronix.com/procussion/midi-documented/index.md#P1)) | documented |
| R3 | zone parameters | zones 0–23 in turn ([P2](https://wiki.jamtronix.com/procussion/midi-documented/index.md#P2)) | documented |
| R4 | stack parameters | stacks 0–7; within each, its own parameters then layers 0–3 ([P3](https://wiki.jamtronix.com/procussion/midi-documented/index.md#P3), [P4](https://wiki.jamtronix.com/procussion/midi-documented/index.md#P4)) | documented |
| R5 | checksum | one byte, modulo 128 sum of everything after the kit number | documented |

### Others

| ID | Item | Layout | Tag |
|---|---|---|---|
| R6 | Master settings (`09`) | the global parameters, then the parameters of channels 0–15, 1 or 2 bytes each | documented |
| R7 | Program/kit map (`07`) | one 14-bit word per program number | documented |
| R8 | User zone map (`05`) | a 7-bit low key and high key per zone: 48 bytes | documented |
| R9 | Name list (`0D`) | 13-byte entries: 12 ASCII characters and a zero | documented |
| R10 | Instrument number | bits 9–11 the sound set (0–7), bits 0–8 the instrument (0–511, 0 = none); the first Procussion has sound set 0 | documented |
