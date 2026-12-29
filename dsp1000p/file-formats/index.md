# DSP1000P: file and filesystem formats

What the DSP1000P stores for the user, read from the REV 1.0a firmware. It has no removable media. The program is
in the EPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/dsp1000p/boot-and-firmware/index.md)); everything the user can change lives in one small
serial EEPROM.

## Storage

| ID | Medium | Holds | Tag |
|---|---|---|---|
| M1 | 1 KB I²C serial EEPROM | the **100 user presets** and the **global/MIDI settings**, `0x000`–`0x3FF` | code |

The CPU reads and writes it over two bit-banged GPIO lines (I²C), seven bytes at a time; there is no file system,
just a flat 1 KB array.

## Formats

| ID | Item | What is known | Tag |
|---|---|---|---|
| C1 | the **whole-unit dump** (`4F` reply / panel page `d` = 2) | the entire 1 KB EEPROM, sent as **147 blocks of 7 bytes packed into 8** (a continuous MSB-first bitstream), the last block ending with the ASCII marker `AllOK`. Unpacking the stream gives the raw 1 KB back. The panel's receive mode (page `d` = 1) loads such a dump back whole, from any unit once its device byte is `7F` ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md#loading-a-dump-back)) | code |
| C2 | a **preset** | ten bytes in two tables, not side by side: **2 bytes** (the algorithm number and its variation) at `0x000` + 2 n, up to `0x0C7`, and **8 bytes** (the other parameters: the Edit and EQ values, the mix and flags) at `0x0C8` + 8 n, up to `0x3E7`, n = 0–99. The order inside the 8 bytes was not separately decoded | code; inferred (which parameter is which) |
| C3 | the **settings** | the MIDI channel, Omni, and the controller and program-change modes; the `45` state reply exposes these and the store-enable flag (which is off at every power-on) ([midi-undocumented.md](https://wiki.jamtronix.com/dsp1000p/midi-undocumented/index.md)) | code |
| C4 | unused bytes | `0x3EC`–`0x3EF` and `0x3F2`–`0x3FD` are never read or written by the stock program. On the unit we have, bytes never written read `0x66`, not `0xFF`. [Firmware 2.0](https://wiki.jamtronix.com/dsp1000p/firmware-2.0/index.md) keeps its MIDI-menu page t at `0x3EC` and the tempo at `0x3ED`–`0x3EE` (the beat in 32 µs units, little-endian); [VP303 3.03](https://wiki.jamtronix.com/dsp1000p/vp303-3.03/index.md) uses the whole EEPROM in its own layout (its E1–E7) | code; measured 19 Dec 2026 (`0x66`); documented (VP303) |

Note the marker is `AllOK` as five ASCII bytes at the very end of the dump; it is the one printable string in the
whole image, and a way to tell a complete dump from a truncated one. The unit's own receiver does not check it,
so check it before loading a dump back.
