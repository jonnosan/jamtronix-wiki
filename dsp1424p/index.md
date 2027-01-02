# Behringer Ultramizer Pro DSP1424P

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer Spezielle Studiotechnik GmbH (now Music Tribe) |
| I2 | Model(s) covered | the **Ultramizer Pro DSP1424P** (2002), a 1U two-band digital dynamics processor (loudness maximiser, limiter, exciter, super bass, 3D width, denoiser) with 50 presets and MIDI. It is not a Virtualizer, but it comes from the same Behringer family of 8-bit-controller DSP boxes as the [DSP1000P](https://wiki.jamtronix.com/dsp1000p/index.md) and [DSP2024P](https://wiki.jamtronix.com/dsp2024p/index.md): **its MIDI menu is the DSP1000P's, page for page**, and it runs at the same 46.875 kHz |
| I3 | Firmware studied | version 1.3, the 32 KB program EPROM of a community dump ([B1](https://wiki.jamtronix.com/dsp1424p/sources/index.md#firmware-builds-read)) |
| I4 | Units examined | none |
| I5 | Findings as of | 2 Jan 2027 |
| I6 | Study level | firmware read |
| I7 | Released | 2002: the user's manual is version 1.0 of September 2002 and the preset list is dated 2002 (documented) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | a socketed 32 KB HT27C256 EPROM with data bits 3 and 4 crossed, as on the DSP1000P ([V1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#V1)) (code; reported: the chip and socket); presets in a 1 KB serial EEPROM (code) |
| I10 | Update path | none: a chip change ([U1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#U1)) (code) |
| I11 | Tools to start with | swap bits 3 and 4 of every byte, then Ghidra's 8051 processor on the result (code); a TMS57002 core for the DSP side, as in the [DSP1000P folder](https://wiki.jamtronix.com/dsp1000p/index.md#I11) (inferred); labels for Ghidra in the [quick start](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#ghidra-quick-start) |
| I12 | Hazards | Store enable lets CC 86 overwrite presets (documented); a received bulk dump replaces memory unchecked ([L4](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#L4)); MAX. OUT LEVEL + PRESET at power-on erases every preset ([K1](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#K1)) (code) |
| I13 | How a custom build gets in | a replacement program EPROM, scrambled the same way; keep the original; see [U2](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#U2) (code; inferred: that no checksum is checked) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Behringer documents: channel, omni, controller and program-change modes, CCs 70–87, store enable, bulk dump send and receive | [midi-documented.md](https://wiki.jamtronix.com/dsp1424p/midi-documented/index.md) |
| S2 | Undocumented MIDI | the DSP1000P family's SysEx set with model byte `05`: identify, state, meters, whole-unit dump, and what the receiver checks; all fields decoded from the code | [midi-undocumented.md](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips from the dump's notes; vectors, DSP port, display, keys, RAM and EEPROM from the code | [hardware.md](https://wiki.jamtronix.com/dsp1424p/hardware/index.md) |
| S4 | Boot and firmware update | start-up, factory reset and version display from the code; no update path | [boot-and-firmware.md](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the whole 1 KB memory and the 20-byte preset decoded from the code | [file-formats.md](https://wiki.jamtronix.com/dsp1424p/file-formats/index.md) |
| S6 | Menu map | complete from the manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/dsp1424p/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The MIDI menu matches the [DSP1000P's](https://wiki.jamtronix.com/dsp1000p/menu-map/index.md) page for page**: channel `c`, omni `O`, controller mode `C` 0–3, program-change mode `P` 0–3, store enable `S`, dump `d` 0/1/2, with IN/OUT stepping the pages; only the entry key differs (IN/OUT + PRESET instead of IN/OUT + STORE) and the store controller is CC 86 instead of CC 28 | documented; that the firmware shares code inferred |
| F2 | Audio runs at **46.875 kHz**, the DSP1000P's rate (its TMS57002 clocked for that rate), with 24-bit sigma-delta converters | documented; the relation inferred |
| F3 | Every parameter is a controller, 70–87, sent and received; program changes 0–49 pick presets 1–50; with store enable on, CC 86 stores the current settings to the preset its value names | documented |
| F4 | A bulk dump is sent from the `d` page with 2 and PRESET, and loaded with 1 and PRESET; the audio stops during a dump. The manual's own chart marks SysEx as neither sent nor received | documented |
| F5 | No custom firmware or emulator is known; the unit is not on [altstrument](https://altstrument.org) or [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) (checked 28 Dec 2026) | reported |
| F6 | **The firmware is the DSP1000P family's**: a Philips 80C32 with a TI TMS57002, a program EPROM with data bits 3 and 4 crossed, and the same undocumented SysEx set (`40` identify, `44`, `45` state, `4F` whole-unit dump), here with model byte `05` | code; reported (the chips) |
| F7 | **A whole-unit backup over MIDI without the panel**: `F0 00 20 32 7F 05 4F F7` returns all 1 KB of presets and settings ([X4](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#X4)) | code |
| F9 | **Two power-on key holds**: MAX. OUT LEVEL + PRESET restores the factory presets; MAX. OUT LEVEL alone shows the firmware version, `1.3`, which the manual does not mention ([K1, K2](https://wiki.jamtronix.com/dsp1424p/boot-and-firmware/index.md#power-on-keys)) | code |
| F10 | **The preset format is decoded**: 50 records of 20 bytes, a plain bitstream in parameter order ([file-formats.md](https://wiki.jamtronix.com/dsp1424p/file-formats/index.md#a-preset)) | code |
| F11 | **A dump loads back unchecked**, but only once it has arrived whole ([Loading a dump back](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#loading-a-dump-back)) | code |
| F12 | **SysEx `44` reads all eight front-panel meters** ([G1–G4](https://wiki.jamtronix.com/dsp1424p/midi-undocumented/index.md#the-44-meter-reply)) | code |
| F8 | No test or service mode was found in the start-up code | code (looked for, not proven absent) |

## Sources

[sources.md](https://wiki.jamtronix.com/dsp1424p/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
