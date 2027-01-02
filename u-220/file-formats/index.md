# Roland U-220 and U-110: file and filesystem formats

What the units store and how. The SysEx dumps are in [midi-documented.md](https://wiki.jamtronix.com/u-220/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | Battery RAM (32 KB on the U-220) | patches (64), timbres (128 on the U-220), rhythm setup, setup | panel; SysEx | reported ([Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md)) |
| M2 | SN-U110 PCM cards | tones and samples | the card slots, read only | reported |
| M3 | Wave ROMs | the internal tones | the PCM chip | reported |

## Formats

### SN-U110 card

From [Helge666/ostrich220](https://github.com/Helge666/ostrich220/blob/main/analysis/U220-HARDWARE.md) and
[u110-romhex-studio](https://github.com/yuyoi/u110-romhex-studio) (reported):

All rows: reported (the two projects above), unless a row says otherwise.

| ID | Field | Value |
|---|---|---|
| C1 | Size | 512 KB |
| C2 | Header | the text `RolandU-110 N` and three bytes, the card's name at `0x10`, its ID (the catalogue number) at `0x20` |
| C3 | Tone records | from `0x1000`, `0x50` bytes each, names readable when descrambled |
| C4 | Scrambling | address and data lines are permuted on the card's wiring; the firmware holds the tables (U-220 at EPROM `0x1B100` and `0x1B200`) |
| C5 | Two dump orders | dumps circulate with address lines A8–A15 reversed; put back in order they match MAME's list |
| C6 | Name rule | the D-70 reads only cards named `SN-U110-…` |
| C8 | Demo song | the SN-U110-01 card holds one, "Cantata147", the only card of the fifteen that does; the U-110's own four demo songs are still in the U-220's wave ROMs, which doesn't play them: reported ([dtech.lv, Roland wave cards](https://www.dtech.lv/techarticles_roland_exp.html)) |
| C7 | Samples | 8-bit delta "float" coding; the [R-8](https://wiki.jamtronix.com/r-8/index.md)'s cards use the same data format on the same wiring |

### Patches

A U-110 patch is 128 bytes, sent as 256 nibbles in two DT1 packets ([U1](https://wiki.jamtronix.com/u-220/midi-undocumented/index.md#U1)); its field order is
in [Edisyn's notes](https://github.com/eclab/edisyn/tree/master/edisyn/synth/rolandu110) (reported).
