# Behringer Virtualizer 3D FX2000: file and filesystem formats

The FX2000 has no removable media. Its 100 user presets and its settings are kept inside the unit, and leave it only
as the panel's SysEx dump ([midi-documented.md](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#M4)). Nothing it stores has been decoded.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | not identified: the controller's on-chip flash, or the unread 8-pin IC14, which may be a serial EEPROM ([hardware.md](https://wiki.jamtronix.com/fx2000/hardware/index.md#C5)) | the 100 user presets, the SETUP settings and the last preset used, which is recalled at power-on | documented (what is kept); inferred (where) |
| S2 | the program memory, wherever it is | the 100 factory presets (the I. bank, "ROM" in the controller table) | documented; inferred (where) |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | the **whole-unit dump** (SETUP → MIDI → DUMP) | all presets and settings, as SysEx; the bytes are not published and no dump has been decoded | documented |
| F2 | a **preset** | an algorithm (1–71), Edit A–F, EQ low and high and the mix, as the controllers set them; the stored layout is not known | documented (the parameters) |

The [DSP2024P](https://wiki.jamtronix.com/dsp2024p/file-formats/index.md)'s presets are 10 bytes each in a 1 KB EEPROM, and its dump is 1,184 bytes
[code, on the DSP2024P]. With a different controller and DSP in the FX2000 seen here, that layout can't be assumed
[inferred].
