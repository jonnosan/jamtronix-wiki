# Behringer FCB1010 (MIDI foot controller)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer |
| I2 | Model(s) covered | FCB1010: 10 numbered footswitches, UP and DOWN, two expression pedals, a 3-digit LED display, MIDI IN and OUT, and two relay jacks (SWITCH 1 and 2) |
| I3 | Firmware studied | **2.4.1B**, Behringer's stock firmware, from a public firmware collection ([sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md#firmware-builds-read)): its MIDI receive, SysEx and power-on keys read; addresses are in the 32 KB image. Also Behringer's manual and SysEx-structure document, [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib), and the replacement firmwares' documents |
| I4 | Units examined | none |
| I5 | Findings as of | 31 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2001 (reported: [Thomann](https://www.thomann.co.uk/behringer_fcb_1010.htm)) |
| I8 | Latest official firmware | not found; an online listing for a replacement chip names "2.50.1E", unchecked ([Q1](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#Q1)) |
| I9 | Program storage | A one-time PROM in a socket, outside the 8051 (reported); presets and settings in a 24C16 EEPROM ([boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#B1), [hardware.md](https://wiki.jamtronix.com/fcb1010/hardware/index.md#H3)); 2.4.1B was issued for a 27C256 (32 KB, about 12 KB used) or a 27C512 holding it twice (reported; code) |
| I10 | Update path | A new chip, fitted with the unit open (reported); no update over MIDI; Behringer's own versions are not listed, beyond 1.4 named in its manual ([boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | An 8051 disassembler and SDCC, with the board map of [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) (reported); no emulator known; the stock 2.4.1B image is public ([B3](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#B3)); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | A factory reset (1+6, 1+7 or 1+8) or a received SysEx dump overwrites every preset (documented); pedal calibration by 1+5 also clears the global settings on Behringer firmware ([boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#K4), reported); UnO 1.0.3 and later write a dump to EEPROM with no panel action ([midi-documented.md](https://wiki.jamtronix.com/fcb1010/midi-documented/index.md#where-the-unit-differs-from-the-documents), reported) |
| I13 | How a custom build gets in | A programmed PROM in the socket, as [UnO](https://www.fcb1010.eu/uno.html) and [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom) ship (reported); undone by refitting the stock chip, and presets survive in the EEPROM ([U3](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#U3), documented); for development, a flash-based 8051 in place of the MCU, as [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib) did ([B5](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#B5), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the manual's chart and functions, and Behringer's SysEx dump format, restated | [midi-documented.md](https://wiki.jamtronix.com/fcb1010/midi-documented/index.md) |
| S2 | Undocumented MIDI | 2.4.1B read: a dump request, identity and status requests the document never names | [midi-undocumented.md](https://wiki.jamtronix.com/fcb1010/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the 8051 board's peripheral map, as reported by [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); no schematic | [hardware.md](https://wiki.jamtronix.com/fcb1010/hardware/index.md) |
| S4 | Boot and firmware update | firmware on a one-time PROM; every documented power-on key combination, including a self-test; the replacement firmwares | [boot-and-firmware.md](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the stored memory image (presets, channels) from Behringer's document | [file-formats.md](https://wiki.jamtronix.com/fcb1010/file-formats/index.md) |
| S6 | Menu map | complete for the stock firmware, from the manual; no script can navigate it on stock firmware | [menu-map.md](https://wiki.jamtronix.com/fcb1010/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Behringer documented the SysEx dump**: `F0 00 20 32 <global channel> 0C …`, device ID `0x0C` = FCB1010, then 8-byte packets (seven data bytes with their top bits cleared, then one byte carrying those seven top bits). Decoded, it is an image of the unit's memory: 100 presets × 16 bytes from `0x000`, the per-function channels at `0x7E0`–`0x7E9` | documented |
| F2 | **The two relay states live in the top bits of the two controller-value bytes** of each preset, which a 7-bit MIDI value can't reach; that is why the dump needs the 8th-byte packing | documented |
| F3 | **A factory self-test is documented**: hold 1+3 at power-on; it lights every LED, waits for every switch, clicks the relays, and checks a MIDI OUT→IN loop (`A1` if looped, `F1` if not), then runs the pedal calibration | documented |
| F4 | The board is an 8051 with external program PROM, a 2 KB I²C EEPROM (24C16), an ADC0832 for the pedals, and six latches in external data space at `0x1FF8`–`0x1FFF` that drive the display, the LEDs, the key-matrix columns and the relays | reported ([jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib)) |
| F5 | The dump's 2 KB image is the whole 24C16 | inferred (the document's addresses reach `0x7E9`; the EEPROM holds 2 KB) |
| F6 | **Replacement firmwares from two makers** exist for this board ([UnO, UnO2, UnO4Kemper and FCB-505](https://www.fcb1010.eu/uno.html), and [EurekaPROM](https://sites.google.com/a/eurekasound.com/www/eurekaprom)), besides the unfinished [jspyve/FCB1010-lib](https://github.com/jspyve/FCB1010-lib); UnO2 adds remote footswitch presses over MIDI | reported; documented (UnO2 manual) |
| F7 | No schematic or service manual is public that we could find; Behringer's 2.4.1B image is, and its version numbers appear otherwise only in its manual (calibration by 1+5 from version 1.4) and an unchecked "2.50.1E" in a chip listing ([Q1](https://wiki.jamtronix.com/fcb1010/boot-and-firmware/index.md#Q1)) | documented (1.4); reported (2.4.1B); inferred (searched 20 Dec 2026) |
| F8 | **Stock 2.4.1B answers SysEx requests Behringer's document leaves out**: `F0 00 20 32 01 0C 4F F7` returns the whole memory as a dump, `40` an identity, `45` two status bytes ([X2](https://wiki.jamtronix.com/fcb1010/midi-undocumented/index.md#X2)) | code |

## Sources

[sources.md](https://wiki.jamtronix.com/fcb1010/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
