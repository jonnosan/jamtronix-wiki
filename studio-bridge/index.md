# TASCAM Studio Bridge

A 24-track SD-card recorder and 24 × 24 USB audio interface. Its firmware (a variant of the Model 24 recorder's)
was de-substituted and disassembled, so its USB control channel, power-on service modes and memory map are mapped.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | TASCAM (TEAC) |
| I2 | Model(s) covered | the Studio Bridge, one of a family (US-16x08, Model 12 / 16 / 24 / 2400) that shares a USB control channel; its firmware is a `M24R_A` Model 24 recorder variant |
| I3 | Firmware studied | the unit runs **V1.00** (build 17, 19 Aug 2024); the official **V1.01** image (2 Apr 2026) was de-substituted and disassembled, not installed. The USB control channel was also read from TASCAM's own Mac apps (ModelMixer Settings Panel, Update Manager) |
| I4 | Units examined | one Studio Bridge on V1.00, probed over USB and at the panel 14–15 Dec 2026 |
| I5 | Findings as of | 17 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2024 (reported: [recordingmag.com](https://www.recordingmag.com/tascam-introduces-studio-bridge-interface/)) |
| I8 | Latest official firmware | V1.01 (2 April 2026) (documented: [tascam.jp](https://tascam.jp/int/product/studio_bridge/download)) |
| I9 | Program storage | Flash, by the commands that write it, the part not identified (code, inferred); an external boot loader, not in the update file, loads the LDR blocks into SRAM and SDRAM ([boot sequence](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#boot-sequence), [memory map](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#memory-map-from-the-ldr-block-targets)); settings in an EEPROM ([C4](https://wiki.jamtronix.com/studio-bridge/hardware/index.md#C4)) |
| I10 | Update path | An update file on the SD card, with STOP + REW at power-on (code, documented); or TASCAM's Update Manager over the USB control channel ([U1](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#U1), [U2](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#U2)); STOP + REC + REW downgrades ([K3](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#K3)) |
| I11 | Tools to start with | Ghidra with a Blackfin module, after undoing the byte substitution (code); the module is from [aleph-void/Ghidra-Rare](https://github.com/aleph-void/Ghidra-Rare); `bfin-elf` objdump for what the decompiler misses ([sources.md](https://wiki.jamtronix.com/studio-bridge/sources/index.md)); the image is a Blackfin LDR boot stream ([F4](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#F4), [F5](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#F5)); no emulator known |
| I12 | Hazards | USB update commands write flash, and command `3A` rewrites the serial number (code); never send control ids `21`, `25`, `26` ([C4](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md#C4), [X6](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md#X6)), nor `29`, which reboots the unit ([C6](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md#C6)) (code); long runs of USB probes froze a unit ([H14](https://wiki.jamtronix.com/studio-bridge/menu-map/index.md#H14), measured 14 Dec 2026); the factory test's ROM and CARD tests write the EEPROM and the card ([factory test mode](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#the-factory-test-mode-k1)) |
| I13 | How a custom build gets in | A rebuilt image, substituted again, through the STOP + REW card update (inferred); checks beyond the LDR header checksums are not known ([F3](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#F3), [F5](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#F5)); the STOP + REC + REW downgrade is a way back ([K3](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md#K3), code) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's and DAW-control manuals; the chart is wrong about Start/Stop | [midi-documented.md](https://wiki.jamtronix.com/studio-bridge/midi-documented/index.md) |
| S2 | Undocumented MIDI / USB control | the USB vendor channel's command dispatch mapped from the firmware; the virtual key press proven on a unit; no record-arm setter exists | [midi-undocumented.md](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU is a Blackfin; USB identity and interfaces measured; memory map from the image | [hardware.md](https://wiki.jamtronix.com/studio-bridge/hardware/index.md) |
| S4 | Boot and firmware | image format (Blackfin LDR, byte-substituted), memory map, **power-on service combos** and the factory test mode | [boot-and-firmware.md](https://wiki.jamtronix.com/studio-bridge/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the files the unit writes to the card: system file, song file, track WAVs | [file-formats.md](https://wiki.jamtronix.com/studio-bridge/file-formats/index.md) |
| S6 | Menu map | complete except the factory test's own pages, from the code and the manual; **a script can press the keys but can't read the screen** | [menu-map.md](https://wiki.jamtronix.com/studio-bridge/menu-map/index.md) |

## Main findings

1. **An undocumented USB control channel** (vendor requests `1D` out / `1E` in on the ordinary USB cable), the same
   one [the Linux kernel's US-16x08 mixer driver](https://github.com/torvalds/linux/blob/master/sound/usb/mixer_us16x08.c) uses. Its command dispatch is **fully mapped from the de-substituted
   firmware**: each id has a handler or is logged-and-ignored [code].
2. **A virtual front-panel key press** (command `1C`, a key code → one panel key): transport, MENU, ENTER, F1–F4
   and the dial — **proven on a unit**. So a computer can drive the transport and the menus [code; measured 15 Dec 2026].
   But **no key code reaches a track-REC, SHIFT or CLICK key**, and there is **no record-arm setter**, so
   per-track arming over USB is impossible [code].
3. **The channel can freeze the unit.** Probing beyond the safe reads hung it completely, and a MIDI Start left its
   MIDI OUT shortly before; a power cycle restored it unharmed [measured 14 Dec 2026]. Read the hazard note in
   [midi-undocumented.md](https://wiki.jamtronix.com/studio-bridge/midi-undocumented/index.md) first.
4. **The firmware image is obfuscated by a fixed byte-substitution table** (not encryption, not a character set):
   de-substituted it is an ordinary Blackfin LDR boot stream, which disassembles whole and gives the memory map,
   the command handler and the service modes [code].
5. **Power-on key combinations** enter hidden modes: **track 1 + track 2 REC → factory test mode** (a 12-item
   production-test menu, entered on a unit); **STOP + REW → firmware update**; **STOP + REC + REW → downgrade**
   [code; test mode measured 15 Dec 2026].
6. **It is a MIDI master only** — it sends clock/SPP/MTC/transport and acts on no received MIDI (the chart's one
   error is that it *does* send Start/Stop) [code; documented; measured 26 Nov 2026].
7. Command `3A` **sets the serial number**, gated by a `TEAC` magic, and writes flash [code].

## Sources

[sources.md](https://wiki.jamtronix.com/studio-bridge/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
