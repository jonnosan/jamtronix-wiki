# iConnectivity mio4 and iConnectMIDI4+: file and filesystem formats

What user data the device stores and how. The firmware file format is in [boot-and-firmware.md](https://wiki.jamtronix.com/iconnectivity/boot-and-firmware/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | internal non-volatile memory (flash) | one setup: routes, filters, remaps, port names and enables, network settings | the protocol only: SaveRestore `0x11` writes it (ID 1), reloads it (ID 2) or erases it to factory defaults (ID 3); it is loaded at power-up | documented |

There is no removable medium and no dump of the stored setup as a block: a setup is read and written field by field
with the Get/Set commands ([midi-documented.md](https://wiki.jamtronix.com/iconnectivity/midi-documented/index.md)). The maker's app can keep a setup as a file on
the computer; that file's format is not studied here.

## Formats

Not decoded: the on-chip layout of the stored setup is not visible from outside, and no firmware has been read.
