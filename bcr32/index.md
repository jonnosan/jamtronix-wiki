# Behringer BCR32 (controller and Zaquencer step sequencer)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Behringer (Music Tribe); model code BE 0715-AAW |
| I2 | Model(s) covered | BCR32 (2026): a desktop unit with 32 push-encoders in LED rings, 20 keys and a 128 × 32 display, running either as a programmable MIDI controller (**CTRL**) or as the **Zaquencer**, a 4-track step sequencer (**ZAQ**) with 4 CV/gate outputs and analog sync |
| I3 | Firmware studied | **official firmware: none read**, no image of it being found as a file. Read instead: the maker's open-source release [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW), its firmware-update protocol and MCU interface documents and every C source of its demo application 0.0.1 (commit `464ba16`, 27 Nov 2026), a source read, not a disassembly. Facts on the official firmware come from the user manual (Rev1, 6 Apr 2026) and the 1.0.5 release notes (27 Nov 2026) |
| I4 | Units examined | none: no unit was examined, and nothing has been sent to one |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 2026 (reported); the user manual's first revision is dated 6 Apr 2026 (documented) |
| I8 | Latest official firmware | 1.0.5 (27 Nov 2026) (documented: [behringer.com](https://www.behringer.com/en/products/0715-AAW)); installed through the Control Tribe app, no image found as a file |
| I9 | Program storage | On-chip flash of the GD32F405, 512 KB, behind a 64 KB boot loader (documented); the application starts at `0x08010000`; a separate 512 KB SPI flash holds data ([hardware.md](https://wiki.jamtronix.com/bcr32/hardware/index.md#H2)) (documented) |
| I10 | Update path | Over USB, by Behringer's Control Tribe app (documented); an update replaces the application, never the boot loader ([boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#U2)) (documented) |
| I11 | Tools to start with | The maker's own open-source repository (documented); [MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW): MCU interface and update-protocol documents, schematic, demo sources (GCC or Keil) and update tools; the boot loader's receive protocol and its encryption are not published ([boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#F5)) |
| I12 | Hazards | Custom firmware put on before official 1.0.5 may leave the unit unusable (documented); with 1.0.5 or later, four encoders held at power-on keep the boot loader for recovery ([boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#B3)) (documented); going back below 1.0.5 resets the device settings ([U4](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#U4)) (documented) |
| I13 | How a custom build gets in | A `.bin` update file through the boot loader, with the maker's update tool (documented); from official 1.0.5 on, reinstalling official firmware undoes it ([boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#B3)) (documented); SWD with the case open is another route ([U8](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md#U8)) (documented; inferred) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: the manual gives the controller's message types and the sequencer's outputs but no MIDI implementation chart; transport (Start/Stop/Continue) and Song Position Pointer are not stated; the SysEx dump and host protocol are named but not specified | [midi-documented.md](https://wiki.jamtronix.com/bcr32/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the official firmware not read; the maker's demo sources answer only the three documented hand-over commands; no service mode and no remote panel documented | [midi-undocumented.md](https://wiki.jamtronix.com/bcr32/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the CPU, full pin map, peripherals and flash layout from the maker's open-source documents and demo sources; nothing seen on a unit | [hardware.md](https://wiki.jamtronix.com/bcr32/hardware/index.md) |
| S4 | Boot and firmware update | updates through the maker's app; a boot loader that updates don't overwrite, with a power-on encoder hold to stay in it; the application image's header and the hand-over to the boot loader from the demo sources; the image transfer itself, encrypted, unpublished | [boot-and-firmware.md](https://wiki.jamtronix.com/bcr32/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | internal flash only; SysEx dumps exist but their layout is not documented | [file-formats.md](https://wiki.jamtronix.com/bcr32/file-formats/index.md) |
| S6 | Menu map | complete at the level of modes and key pages, from the manual; no message presses a key or reads the screen | [menu-map.md](https://wiki.jamtronix.com/bcr32/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | Two modes, one at a time: **CTRL**, 64 presets of assignable encoders and keys (CC, NRPN, program change, pitch bend, note, aftertouch, GS-style parameters, MMC), and **ZAQ**, 4 tracks of up to 32 steps each (Chord or Drum, a drum track having 16 voices), 192 pattern slots, MIDI on DIN A, DIN B and USB, 4 CV (1 V/oct, 0–10 V) and 4 gate outputs | documented |
| F2 | The maker published the **schematic, the microcontroller's pinout and a bare-metal demo firmware** under AGPL-3.0 ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)). It is a starting point for new firmware, not the shipping controller and sequencer firmware | documented |
| F3 | The CPU is a **GigaDevice GD32F405RE** (Arm Cortex-M4F, 120 MHz, 512 KB flash), with a 512 KB SPI NOR flash beside it ([MusicTribeOpenSource/0715-AAW](https://github.com/MusicTribeOpenSource/0715-AAW)) | documented |
| F4 | The first 64 KB of the internal flash hold a **boot loader that updates don't overwrite**. Holding encoders 17, 18, 25 and 26 (by the 1–32 numbers printed on the panel) at power-on keeps the unit in it, so a failed application can be reinstalled; the maker ties this to official firmware 1.0.5 or later | documented |
| F5 | The firmware 1.0.5 release notes name parts of a **host protocol** (per-step read and write, settings, the boot loader's version) and a block type of the **SysEx dump**, by number only. Neither is specified in any published document | documented (the names); inferred (that a full protocol exists behind them) |
| F6 | The manual is silent on **MIDI Start, Stop, Continue and Song Position Pointer** in both directions; how the unit follows a MIDI clock's transport is unknown | documented (not stated) |
| F7 | Patterns and presets live in internal memory and travel as SysEx dumps; there is no card, no file import and no MIDI file support | documented |
| F8 | The hand-over to the boot loader is a **three-command SysEx protocol** on USB only, `F0 00 20 32 7F 64 cmd F7`: `74` mode query, `00` version query, `77` start the boot loader. The demo answers nothing else; the official application's own host protocol (`0x44`, `0x45`, `0x47`, `0x7B`) is separate and unpublished | documented (update protocol); code (demo `App/sysex.c`) |
| F9 | An application image starts with a pointer and a 16-byte information block (entry, validity marker `0x0B0C3204`, checksum, revision, device bytes) that the boot loader checks; the maker's update tool **encrypts the image while sending it** | code (demo `Board/startup_bcr32.s`, `tools/update/generate_BCR.bat`) |
| F10 | No service or test mode is documented, and nothing in the documented protocol reads the display or presses a key | documented; code (demo sources) |

## Sources

[sources.md](https://wiki.jamtronix.com/bcr32/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
