# Behringer Virtualizer 3D FX2000: file and filesystem formats

The FX2000 has no removable media. Its 100 user presets and its settings are kept in the controller's flash, and
leave the unit only as the panel's SysEx dump ([midi-documented.md](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#M4)). The dump frame is from
the code ([B1](https://wiki.jamtronix.com/fx2000/sources/index.md#B1)); no dump has been captured from a unit.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | the controller's flash, `0x0803C800`–`0x0803FFFF`, seven 2 KB pages ([M6](https://wiki.jamtronix.com/fx2000/hardware/index.md#M6)) | the 100 user presets, the SETUP settings and the last preset used, which is recalled at power-on: two preset slots at `0x0803C800` and `0x0803D000`, the settings at `0x0803F000`, a table of 16-bit values at `0x0803F800` | documented (what is kept); code (where) |
| S2 | the application's part of the flash | the 100 factory presets (the I. bank, "ROM" in the controller table) | documented; inferred (where) |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| F1 | the **dump** (SETUP → MIDI → DUMP, and DR.EN) | one frame, 1,168 bytes: `F0 00 20 32 00 1E 0F`, 1,160 packed bytes, `F7`. Packing: 145 groups of 7 data bytes and one byte holding their top bits (data byte *k*'s in bit 6 − *k*), giving 1,015 bytes: the working preset (1,000 bytes, copied word for word from and to the working preset in RAM), then 15 bytes holding the preset number and the SETUP values (CHAN, OMNI, CONT, PRGM, STOR, INPUT, OUTPUT, CONFIG, a flag, then `FF 00 FF 00 FF`). No checksum. One frame per preset: the manual's dump of the whole memory is not what the code sends ([D6](https://wiki.jamtronix.com/fx2000/midi-documented/index.md#D6)) | code; not tried on a unit |
| F2 | a **preset** | an algorithm (1–71), Edit A–F, EQ low and high and the mix, as the controllers set them; within the 1,000 bytes, the layout is not decoded | documented (the parameters); code (the size) |

The [DSP2024P](https://wiki.jamtronix.com/dsp2024p/file-formats/index.md)'s presets are 10 bytes each in a 1 KB EEPROM, and its dump is 1,184 bytes
[code, on the DSP2024P]; the FX2000's are not laid out the same way [code].
