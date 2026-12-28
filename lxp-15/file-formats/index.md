# Lexicon LXP-15 and LXP-15 II: file and filesystem formats

The SysEx frames are in [midi-documented.md](https://wiki.jamtronix.com/lxp-15/midi-documented/index.md#sysex).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Nonvolatile RAM | 128 user registers, global patches, system settings, (II) the MIDI map | the panel; SysEx | documented |
| M2 | ROM | 128 presets and a factory copy for the registers | read only | documented |

## Formats

### Stored program (one register, all user data)

| ID | Data bytes | Contents | Tag |
|---|---|---|---|
| R1 | 0–26 | the algorithm's microcode parameters | documented |
| R2 | 27–33 | general-purpose patch 1: source, threshold, destination, scale (two bytes), offset (two bytes) | documented |
| R3 | 34–40 | patch 2, the same layout | documented |
| R4 | 41–47 | patch 3 | documented |
| R5 | 48–54 | patch 4 | documented |
| R6 | 55–66 | name, 12 characters | documented |

The all-user-data dump is the 128 registers in this layout one after another. The active setup dump carries the same
program parameters followed by the global parameters (documented). The meaning of each microcode parameter per
algorithm is in the manuals' parameter tables.
