# Behringer FCB1010: file and filesystem formats

What user data the device stores and how. The firmware's location is in [boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md);
how the dump travels over MIDI (header and packing) is in [midi-documented.md](https://wiki.jamtronix.com/fcb1010/midi-documented/index.md).

## Storage

| ID | Medium | Holds | Reached by | Tag |
|---|---|---|---|---|
| M1 | 24C16 I²C EEPROM, 2 KB | the 100 presets, the per-function MIDI channels, the global settings | the panel; a SysEx dump out and in (CONFIG page) | documented (contents, dump); reported (the chip, [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |

A decoded dump is a byte-for-byte image of this memory (documented: Behringer's SysEx document calls it an exact
image of the unit's memory; inferred: that the image is the whole EEPROM).

## Formats

### Preset (16 bytes)

Preset *n* (0–99; bank *n* div 10, switch *n* mod 10 + 1) starts at `n × 0x10`, so presets fill `0x000`–`0x63F`
(documented).

| ID | Offset | Contents | Tag |
|---|---|---|---|
| P1 | `0x0`–`0x4` | program change 1–5 | documented |
| P2 | `0x5` | control change 1: controller number | documented |
| P3 | `0x6` | control change 1: value; **top bit = SWITCH 1 relay** | documented |
| P4 | `0x7` | control change 2: controller number | documented |
| P5 | `0x8` | control change 2: value; **top bit = SWITCH 2 relay** | documented |
| P6 | `0x9`–`0xB` | expression pedal A: controller, lower value, upper value | documented |
| P7 | `0xC`–`0xE` | expression pedal B: controller, lower value, upper value | documented |
| P8 | `0xF` | note | documented |

How a preset marks which of its functions are switched on is not in the document (not decoded).

### Global area

| ID | Address | Contents | Tag |
|---|---|---|---|
| G1 | `0x640`–`0x7DF` | not described | — |
| G2 | `0x7E0`–`0x7E9` | the MIDI channel of each function, in footswitch order: PRG CHG 1–5, CNT 1, CNT 2, EXP A, EXP B, NOTE | documented (the range); inferred (the order, from the manual's MIDI FUNCTION page) |
| G3 | `0x7EA`–`0x7FF` | not described (likely the global switches and pedal calibration) | inferred |

The UnO firmwares use memory the stock firmware leaves unused and keep their own dump format (reported,
[UnO changelog](https://www.fcb1010.eu/downloads/uno_changelog.txt)); not decoded here.
