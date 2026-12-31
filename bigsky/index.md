# Strymon BigSky

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Strymon (Damage Control Engineering) |
| I2 | Model(s) covered | BigSky (2013), the original stereo reverb pedal: 12 reverb machines, 300 presets, MIDI IN and OUT on 5-pin DIN. **Not** the BigSky MX (2023), which is a different platform |
| I3 | Firmware studied | the update files for **1.11, 1.15, 1.19, 1.23, 1.44 and 1.49** (all issued by Strymon), read **for their SysEx framing and packets**: the image inside has not been fully unpacked or disassembled, so this folder has no addresses. The command set comes from Strymon's own open-source librarian, [strymon/spl](https://github.com/strymon/spl) |
| I4 | Units examined | one unit: panel (Globals menu items seen, 30 Nov 2026; program change from a sequencer confirmed) and its board (chips read, 31 Dec 2026). No SysEx sent to it yet |
| I5 | Findings as of | 20 Dec 2026 |
| I6 | Study level | tried on a unit |
| I7 | Released | 2013 (reported) |
| I8 | Latest official firmware | 1.49 (March 2019) (documented: [strymon.net](https://www.strymon.net/faq/bigsky-firmware-download-revision-release-notes/)) |
| I9 | Program storage | Two firmware banks (code, [boot-and-firmware.md](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#F2)), very likely in the SPI flash at U4 beside the ADSP-21369 (measured position; inferred role; [CH3](https://wiki.jamtronix.com/bigsky/hardware/index.md#chips)) |
| I10 | Update path | A SysEx update file sent to MIDI IN (documented); Strymon Update or any SysEx sender ([F1](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#F1)); each file replays the boot-loader protocol: private reset, enable recovery, then firmware packets (code, [W1](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#W1)); all six releases are still downloadable ([sources.md](https://wiki.jamtronix.com/bigsky/sources/index.md)) |
| I11 | Tools to start with | Strymon's own librarian source, [strymon/spl](https://github.com/strymon/spl), for the SysEx set (code); the [roblg/ghidra-sharc](https://github.com/roblg/ghidra-sharc) Ghidra module and loader, whose boot-stream format covers the ADSP-2126x/2136x/214xx (reported), once the image is unpacked ([Q1](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#Q1)); no emulator known |
| I12 | Hazards | Boot-loader messages activate firmware banks and write firmware packets (code); private commands restart the pedal, overwrite presets and factory presets, and write the serial number, known by name only and untried ([midi-undocumented.md](https://wiki.jamtronix.com/bigsky/midi-undocumented/index.md#U4)); A + C at power-on replaces all 300 presets ([P2](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#P2), documented) |
| I13 | How a custom build gets in | Firmware packets through the boot loader, as Strymon's files send them (inferred); the packet format, checksum and any encryption are not known ([Q1](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#Q1)); the two banks and the recovery path suggest a failed load can be sent again (code, [F4](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md#F4); inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the user manual's MIDI specification (CCs, program change, banks), restated | [midi-documented.md](https://wiki.jamtronix.com/bigsky/midi-documented/index.md) |
| S2 | Undocumented MIDI | the whole Strymon SysEx set, from Strymon's own librarian source: preset read and write, private commands (reset, re-initialise, serial number) and the boot loader's update protocol. Nothing tried on a unit | [midi-undocumented.md](https://wiki.jamtronix.com/bigsky/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the maker's specifications, and the chips read on a board: ADSP-21369 DSP, SDRAM, a likely SPI boot flash, an unpopulated JTAG header; no memory map | [hardware.md](https://wiki.jamtronix.com/bigsky/hardware/index.md) |
| S4 | Boot and firmware update | the update file format at message level, the boot-loader protocol with its two firmware banks, power-on keys, every release and what it changed; a test mode exists, entry unknown; the image itself not unpacked | [boot-and-firmware.md](https://wiki.jamtronix.com/bigsky/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the 650-byte preset message (the only stored item seen off the unit) | [file-formats.md](https://wiki.jamtronix.com/bigsky/file-formats/index.md) |
| S6 | Menu map | complete at the level of pages, from the manual, with the Globals labels seen on a unit; a script can't see the screen, but presets, footswitches and knobs have MIDI | [menu-map.md](https://wiki.jamtronix.com/bigsky/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Strymon published the source of its own librarian ([strymon/spl](https://github.com/strymon/spl), 2013–2020): it names every SysEx opcode the TimeLine, Mobius and BigSky use, including ones no manual mentions | code |
| F2 | **Preset read and write over SysEx**: request `F0 00 01 55 12 03 63 hi lo F7`, write with `62`, a 650-byte message with the name at bytes 632–647 and a checksum at 648 | code |
| F3 | **Private commands** in the pedal's namespace: private reset `1B`, boot option `1C`, replace factory presets from RAM `1D`, re-initialise presets `1F`, write and read the serial number `20`/`21`, current state `22`, write a factory preset `65` | code (names; not tried) |
| F4 | **A boot loader with its own SysEx address (`42`) and two firmware banks**: bank info, activate and deactivate a bank, enable recovery, write a firmware packet, leave boot code | code |
| F5 | Every update file is a recording of that protocol: private reset, 1,279 × enable recovery, then 1,199 firmware packets of 319 bytes (1.49) and leave boot code | code (the files) |
| F6 | **A test mode exists** (the 1.15 release notes add a level test to it), but how to enter it is not known. No screen read or key press is known. The documented power-on keys are A+C (restore factory presets) and TYPE (reset Globals) | documented; entry not known |
| F7 | All six releases are still published by Strymon in a public file store, beside the TimeLine's and Mobius's; the current updater ships the same 1.49 file byte for byte | inferred (compared 20 Dec 2026) |

## Sources

[sources.md](https://wiki.jamtronix.com/bigsky/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
