# ISLA KordBot (KordBot+ firmware)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | ISLA Instruments (2017), now ISLA Electronics |
| I2 | Model(s) covered | KordBot: a chord, arpeggiator and (with KordBot+) 6-track sequencer controller with no sound of its own; 24 keys, a 4 × 8 grid of mod keys, 12 mem pads, 8 encoders, a touch strip, USB, DIN MIDI in/out, Bluetooth MIDI, an SD card |
| I3 | Firmware studied | KordBot+ of 5 Oct 2026, the whole image, read off line; the maker's web updater's JavaScript |
| I4 | Units examined | one |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2017 (reported) |
| I8 | Latest official firmware | KordBot+ build of 5 Oct 2026 (documented: [islaelectronics.com](https://islaelectronics.com/support/kordbot-firmware-updater)) |
| I9 | Program storage | Internal flash of the STM32F405, a 32 KB loader then the application at `0x08008000` (code, measured 25 Dec 2026); not read protected ([B6](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#B6)); ST's DFU loader is in the chip's ROM ([K2](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#K2)) |
| I10 | Update path | USB DFU from the maker's web updater, or a `.upf` file from the SD card (documented); the pinhole button at plug-in, or the SysEx `F0 7D 42 4F F7`, enters the ROM loader ([K2](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#K2), [K7](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#K7)); the `.upf` scrambling is not identified ([B4](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#B4)) |
| I11 | Tools to start with | ARM Cortex-M (Thumb) code from `0x08000000` in the raw image (code); [dfu-util](https://dfu-util.sourceforge.net/) or [devanlai/webdfu](https://github.com/devanlai/webdfu) to read and write the flash ([U3](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#U3), measured 25 Dec 2026); no emulator known |
| I12 | Hazards | Some SD cards hang the boot loader at a black screen (measured 25 Dec 2026); start without the card ([S5](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#S5)); `F0 7D 42 4F F7` on USB drops it into update mode until the power is cycled ([M1](https://wiki.jamtronix.com/kordbot/midi-undocumented/index.md#M1), measured 25 Dec 2026); a bad write is recoverable, as the loader is in ROM ([U3](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#U3)); a write broken off part way leaves the unit dark and not on USB, because the boot loader jumps into the half-written application without a check: only the pinhole start gets it back ([U7](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#U7), measured 27 Dec 2026) |
| I13 | How a custom build gets in | A patched image written over DFU, with no signature or checksum to satisfy (measured 25 Dec 2026); [disk0rd](https://jtx-disk0rd.jamtronix.com) does this in the browser ([U5](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#U5), [U6](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md#U6)); writing the maker's file again undoes it (measured 27 Dec 2026: read back byte for byte afterwards) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the KordBot+ manual's MIDI pages restated; no chart or SysEx document is published | [midi-documented.md](https://wiki.jamtronix.com/kordbot/midi-documented/index.md) |
| S2 | Undocumented MIDI | **one hidden SysEx message, which resets it into update mode**; no other. A script runner on the SD card | [midi-undocumented.md](https://wiki.jamtronix.com/kordbot/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the chip, memory, display and libraries | [hardware.md](https://wiki.jamtronix.com/kordbot/hardware/index.md) |
| S4 | Boot and firmware update | the image, the update mode, what the boot loader checks, and why some SD cards stop the unit | [boot-and-firmware.md](https://wiki.jamtronix.com/kordbot/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | banks and sequences decoded, projects in part | [file-formats.md](https://wiki.jamtronix.com/kordbot/file-formats/index.md) |
| S6 | Menu map | the top-level pages, Setup rows and sequencer views, from the manual | [menu-map.md](https://wiki.jamtronix.com/kordbot/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **`F0 7D 42 4F F7` on USB resets the unit into the chip's update mode**: dark screen until the power is cycled. No other SysEx is recognised | code; measured 25 Dec 2026 |
| F2 | **The firmware can be read, changed and written back**: a plain image, no signature or checksum, no read protection, and a loader in ROM that can't be overwritten | code; measured 25 Dec 2026 |
| F3 | **Some SD cards stop the unit at the start (black screen)**: the boot loader waits without end for the card, before the application runs. Start without the card and put it in afterwards | measured 25 Dec 2026; code; inferred (which wait) |
| F4 | **A script on the SD card can press its keys, turn its knobs and save its screens** (`/shots/autorun`, `/shots/tour.txt`) | code; measured 25 Dec 2026 |
| F5 | **Sequence files can be made on a computer**, and make the unit a CC controller with the knobs' names on its screen, on the maker's own firmware | code; measured 25 Dec 2026 |
| F6 | The updater writes over WebUSB with [devanlai/webdfu](https://github.com/devanlai/webdfu) to ST's DFU loader (VID `0x0483`, PID `0xDF11`) | code (the updater's JavaScript) |
| F7 | [disk0rd](https://jtx-disk0rd.jamtronix.com), by the author of these pages, is a firmware addition with a browser panel: live screen, keys, knob banks and SysEx files; v1.0 is the public release. A 40,000-byte dump went out and came back over the DIN sockets, every byte | measured 25 and 27 Dec 2026 |

## Sources

[sources.md](https://wiki.jamtronix.com/kordbot/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
