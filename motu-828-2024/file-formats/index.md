# MOTU 828 (2024, USB-C): file and filesystem formats

What user data the device stores and how. The firmware image's container and the section map are in
[boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md) and [hardware.md](https://wiki.jamtronix.com/motu-828-2024/hardware/index.md#memory-map).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | SPI NOR flash | the firmware image, the FPGA bitstream, and the unit's saved settings | MOTU's host/web app and the front panel | code (the image and bitstream live there); inferred (that settings do too) |

The strings name a "Factory Reset" that erases all settings, which implies a stored settings region, but its on-flash
format was not decoded [code (the reset); inferred (the region)].

## Formats

| ID | Item | Detail | Tag |
|---|---|---|---|
| FF1 | firmware image | the `MOTU828` container: a 64-byte header, one ARM ELF32 payload, a 192-byte signature trailer — decoded in [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md#the-motu828-container) | code |
| FF2 | FPGA bitstream | a Lattice iCE40 Ultra (iCEcube2) bitstream, carried inside the ELF as `.fpgaimage`; header ASCII names the part and build date | code |
| FF3 | stored user settings | not decoded | — |
