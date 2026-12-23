# DSP2024P: file and filesystem formats

What the DSP2024P stores for the user, from the version 1.01 firmware. It has no removable media; the program is in
the EPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp2024p/boot-and-firmware/index.md)), and the user data is in a small non-volatile store.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| S1 | a 1 KB I²C serial EEPROM | the 100 user presets and the global and MIDI settings | code |

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **whole-unit dump** (`4F` reply / SETUP → DUMP → GO) | the entire store, sent as a 7-into-8 packed bitstream, the same K3-style packing as the DSP1000P ([../dsp1000p/file-formats.md](https://wiki.jamtronix.com/dsp1000p/file-formats/index.md)); the display shows `GO` while sending and `DONE` at the end | code; inferred (the exact packing matches the sibling) |
| C2 | a **preset** | 10 bytes, at 10 × *n* (*n* from 0): effect (0–70), edits 1 to 6, EQ LO, EQ HI, mix, one byte each. A value out of range is replaced by the effect's default when the preset is loaded | code |
| C3 | the **settings** | `0x3F0` current preset, `0x3F1` MIDI channel, `0x3F2` Omni, `0x3F3` program-change mode, `0x3F4` controller mode, `0x3F5` effect in, output mix, engine configuration and input mode as bits | code |

How the two engines are connected (`SER1` = in series, `SER2` = in series the other way, `PARA` = parallel) is one setting
for the whole unit, not part of a preset [code].

The EPROM also holds two sets of 100 presets: the factory bank, which uses all 71 effects, and the defaults a factory reset
writes to the user bank [code].

**A dump from a [DSP1000P](https://wiki.jamtronix.com/dsp1000p/file-formats/index.md) can't be loaded.** Its model byte is refused, and its presets are laid
out differently [code].
