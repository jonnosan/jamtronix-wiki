# Strymon BigSky: file and filesystem formats

## Storage

| ID | Medium | What it holds | Tag |
|---|---|---|---|
| S1 | internal non-volatile memory (part not identified) | 300 user presets, a factory set of 100 (restored by power-on A+C), the Globals, and two firmware banks | documented (presets, Globals); code (factory set, two banks) |
| S2 | removable media | none | documented |

The only stored item ever seen off the unit is the preset, as a 650-byte SysEx message: the Preset Dump menu, the
librarian and Strymon's own preset files all use it. A `.syx` preset file is these messages back to back.

## Formats

### Preset message (650 bytes)

| ID | Bytes | Field | Tag |
|---|---|---|---|
| R1 | 0–3 | `F0 00 01 55` | code |
| R2 | 4–5 | `12 03` (family, BigSky) | code |
| R3 | 6 | opcode: `62` user preset, `65` factory preset | code |
| R4 | 7–8 | preset number, two 7-bit bytes high first: 0–299, counting 00A, 00B, 00C, 01A … | code; code (Strymon's 300-preset file runs 0–299 in order) |
| R5 | 9–631 | the preset's parameters, one 7-bit value per byte | code |
| R6 | 9 | the machine, 0–11 | code (all twelve values occur in Strymon's preset file); reported (the mapping below) |
| R7 | 632–647 | name, 16 ASCII characters, space-padded | code |
| R8 | 648 | checksum: the sum of bytes 9–647, each masked to 7 bits, masked to 7 bits | code; code (holds for all 300 presets of Strymon's user-preset file and all 100 of its factory-preset file) |
| R9 | 649 | `F7` | code |

The parameter layout beyond byte 9 has been worked out by
[keithlively1979/Strymon-SysEx-decoder](https://github.com/keithlively1979/Strymon-SysEx-decoder) (reported):
machine at byte 9 in the order Bloom, Cloud, Chorale, Shimmer, Magneto, Nonlinear, Reflections, Room, Hall, Plate, Spring, Swell; Mix, Pre-Delay and Tone at 11–13, Mod at 17, the
decay in three 7-bit bytes at 75–77 (milliseconds); the machine's own parameters from byte 26, followed by a block
of common settings (boost, persist, hold type, expression on, toe and heel, MIDI clock). Its document gives every
machine's offsets and value tables. Its "command" and "preset number" readings of bytes 4–8 are its own guesses;
R2–R4 above are the librarian's.

[gollumsluvslave/StrymonEditors](https://github.com/gollumsluvslave/StrymonEditors) carries its own per-machine
parameter map for the BigSky (`RITS.StrymonEditors.Core/Pedals/BigSky/BigSky.xml`), reported.
