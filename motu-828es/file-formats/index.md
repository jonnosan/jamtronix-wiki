# MOTU 828es: file and filesystem formats

What user data the device stores and how. The firmware image's container and the flash layout are in
[boot-and-firmware.md](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | SPI NOR flash, `User_Data` partition | the unit's saved settings | the web app, OSC, and the front panel | code (the partition exists); inferred (that settings live there) |
| M2 | ext2 RAM disk (at run time) | the root filesystem: the control daemon, the CPLD `.jbc` files, the AVB stream config (JSON), scripts | carved from the firmware image | code |

## Formats

| ID | Item | Detail | Tag |
|---|---|---|---|
| FF1 | AVB stream configuration | JSON files in the root filesystem; up to 16 in / 16 out AVB streams | code |
| FF2 | CPLD images | Altera Jam STAPL `.jbc` files (`Avb828ES.jbc`, `Avb8PreES.jbc`), played at boot by `ssjt` | code |
| FF3 | stored user settings | the `User_Data` partition's format was not decoded | — |
