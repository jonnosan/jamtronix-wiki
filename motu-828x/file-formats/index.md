# MOTU 828x: file and filesystem formats

What user data the device stores and how. The firmware's location is in [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | serial flash (AT45-series DataFlash) | the FPGA and DSP images and the unit's saved settings | the front panel and the maker's computer software | code (the images are addressed there); inferred (where settings live) |

## Formats

The stored settings format was not decoded. The update file's own container is in
[boot-and-firmware.md](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#firmware-update).
