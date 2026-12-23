# DSP2024P: file and filesystem formats

What the DSP2024P stores for the user, from the version 1.01 firmware. It has no removable media; the program is in
the EPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md)), and the user data is in a small non-volatile store.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | a serial EEPROM | the 100 user presets and the global/MIDI settings | inferred (the DSP1000P uses an I²C EEPROM for this; very likely the same here, not separately confirmed) |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **whole-unit dump** (`4F` reply / SETUP → DUMP → GO) | the entire store, sent as a 7-into-8 packed bitstream, the same K3-style packing as the DSP1000P ([../dsp1000p/file-formats.md](https://wiki.jamtronix.com/dsp1000p/file-formats/index.md)); the display shows `GO` while sending and `DONE` at the end | code; inferred (the exact packing matches the sibling) |
| C2 | a **preset** | one of 100 slots: the algorithm, its variation, the edit parameters, the EQ and the engine/mix configuration (`SER1`/`SER2`/`PARA` routing of the two engines). The per-slot byte layout was not decoded | inferred |
| C3 | the **settings** | the MIDI channel, Omni, PRGM and CONT modes, store-enable, input mode (`STER`/`MONO`) and output mix (`EXTN`/`INTN`) — the fields the SETUP menu exposes ([menu-map.md](https://wiki.jamtronix.com/dsp2024p/menu-map/index.md)) | code (the labels); inferred (the byte layout) |

How the two engines are connected (`SER1` = in series, `SER2` = in series the other way, `PARA` = parallel) is
part of a preset.
