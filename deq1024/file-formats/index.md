# Behringer DEQ1024: file and filesystem formats

What user data the device stores and how. The firmware image format is in
[boot-and-firmware.md](https://wiki.jamtronix.com/deq1024/boot-and-firmware/index.md). This file is the data once it is off the chip.

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| S1 | the controller's on-chip data EEPROM (1 KB in the PIC18LF6621) | the unit's settings — the fader curve, the FADER RANGE, CONFIG, the dynamics, the filters and the master controls — stored about 2 s after a change and restored at power-on | the panel only; no dump is documented, and there is no data port | documented (that settings are stored and restored); measured 2 Jan 2027 (the part has 1 KB EEPROM); inferred (that the EEPROM is where they live) |

There are no user presets or programs to recall, no memory card or other removable medium, and no documented dump
[documented]. Nothing has been decoded: no firmware was read, and the unit has no port to carry data off it.

## Formats

Not decoded.
