# Arturia MiniBrute 2S

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Arturia |
| I2 | Model(s) covered | MiniBrute 2S, and the MiniBrute 2 (one firmware serves both) |
| I3 | Firmware studied | update `1.0.18.73` read in full; `1.0.12.37` compared. Addresses in this folder are for the `1.0.18.73` build |
| I4 | Units examined | none — this is an off-line firmware read; nothing was sent to a unit. Items needing hardware are marked as such |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2018 (reported: [recordingmag.com](https://www.recordingmag.com/arturia-minibrute-2-ecosystem-now-available/)) |
| I8 | Latest official firmware | 1.0.18.73 (21 Feb 2018) (documented: [arturia.com](https://www.arturia.com/products/hardware-synths/minibrute-2s/resources)) |
| I9 | Program storage | Internal flash of the STM32F1-class MCU, the application from `0x08004000` (code, inferred: the MCU family); the 16 KB below it, likely a resident bootloader, are not in the update file ([hardware.md](https://wiki.jamtronix.com/minibrute-2s/hardware/index.md#memory-map), inferred); patterns in a serial flash on SPI2 ([C9](https://wiki.jamtronix.com/minibrute-2s/hardware/index.md#C9)) |
| I10 | Update path | A `.led` file sent over USB by Arturia's MIDI Control Center (documented); 80 checked records and an image checksum ([boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md#firmware-images), code); a SysEx marks the unit for an update, likely for the bootloader (inferred) |
| I11 | Tools to start with | ARM Cortex-M3 (Thumb) code at `0x08004000`, once the `.led` records are decoded (code); no emulator known; the control ids of [soyersoyer/sysex-controls](https://github.com/soyersoyer/sysex-controls) (reported) |
| I12 | Hazards | SysEx command `26` erases a program flash page (code); others erase pattern D-01 or a calibration (code); never sweep it with unknown commands ([midi-undocumented.md](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md#U11)); two power-on key combinations erase without asking ([P1](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md#P1), code, untried) |
| I13 | How a custom build gets in | not known: the bootloader that takes a `.led` file was not read (code); a modified file would need its record and image checksums redone, which is known ([boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md#firmware-images)); no signature check was found in the application |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial (the maker ships no MIDI implementation chart and no SysEx spec; what is documented is prose) | [midi-documented.md](https://wiki.jamtronix.com/minibrute-2s/midi-documented/index.md) |
| S2 | Undocumented MIDI | the SysEx control protocol enumerated from the firmware | [midi-undocumented.md](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md) |
| S3 | Hardware and memory map | from the code (no schematic) | [hardware.md](https://wiki.jamtronix.com/minibrute-2s/hardware/index.md) |
| S4 | Boot and firmware update | image format, checksums and power-on combinations read; the updater itself is outside the image | [boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | pattern, chain and settings areas located; byte layout of a pattern not published | [file-formats.md](https://wiki.jamtronix.com/minibrute-2s/file-formats/index.md) |
| S6 | Menu map | complete for the 2S, from the manual and the code: 36 states, display texts, power-on combinations, the hidden demo list | [menu-map.md](https://wiki.jamtronix.com/minibrute-2s/menu-map/index.md) |

## Main findings

- **Some SysEx messages erase or write flash**, among them one that erases pattern D-01 and one that marks the unit for a firmware
  update. **Never sweep this device with unknown commands**; see [midi-undocumented.md](https://wiki.jamtronix.com/minibrute-2s/midi-undocumented/index.md). (code)
- **Two power-on key combinations erase without asking**: SAVE+COPY+PASTE+ERASE (all patterns, chain, settings) and 16+32+48+64 (pad
  calibration). See [boot-and-firmware.md](https://wiki.jamtronix.com/minibrute-2s/boot-and-firmware/index.md). (code; not tried on a unit)
- Arturia distribute **one `.led` file for both the MiniBrute 2 and the 2S**. A strap on the board tells the firmware which model it
  is in, and it then uses a USB name and product ID of its own for each: `0404` for the 2S, `0405` for the MiniBrute 2. (code)
- The file is ASCII hex holding **80 checked records**, not a bare image. The application runs at `0x08004000`; the 16 KB below it are
  not in the file. (code)
- A **hidden list of demo patterns** opens with three quick presses of LOAD. See [menu-map.md](https://wiki.jamtronix.com/minibrute-2s/menu-map/index.md). (code; not tried on a unit)
- The device speaks Arturia's **"MCC v2" SysEx protocol**, `F0 00 20 6B <dev> 42 <cmd> <pr> <p> <c> [value…] F7`, which no Arturia
  document for these models describes. (code)
- Besides the 56 control ids published by [soyersoyer/sysex-controls](https://github.com/soyersoyer/sysex-controls), the settings
  block holds **five more** (`0x16 0x18 0x24 0x3A 0x51`) and a **panel lock** (`0x7D`). (code)
- **Single LEDs, LED groups and all display segments can be set** over SysEx. No message writes a text or injects a key press. (code;
  not tried on a unit)
- A **factory test** makes the unit send its buttons, encoders, knobs and pads as MIDI on USB. (code; not tried on a unit)
- The **Identity Reply** is `F0 7E 7F 06 02 00 20 6B 04 00 04 01 49 12 00 01 F7`. (code)

## Sources

[sources.md](https://wiki.jamtronix.com/minibrute-2s/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
