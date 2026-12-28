# MOTU 828es

A 1U audio interface, the AVB-networked generation of MOTU's 828. Unlike the earlier 828s it is not a bare-metal
design: it runs **embedded Linux** on a TI OMAP-L138 SoC, mixes on the SoC's own DSP core, and is controlled by a
web app it serves itself. This page is our own initial off-line read of its firmware update file; nothing was tried
on a unit.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | 828es; its firmware image is shared with the 8PreES and the UltraLite AVB (ES). The whole 828 line over time is in [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) |
| I3 | Firmware studied | an **initial off-line firmware read** of the **MOTU AVB 1.3.4+157** update for 828ES/8PreES: the container mapped, the kernel and the ext2 root filesystem carved, the chips, boot and memory map read from strings and the U-Boot environment. The control daemon and the DSP mixer code were **not** disassembled [code] |
| I4 | Units examined | none; nothing was sent to a unit and no vendor program was run |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2017 (reported: [KVR Audio, 27 Sep 2017](https://www.kvraudio.com/news/38634)) |
| I8 | Latest official firmware | the build read here is 1.3.4+157 (2018) [code]; the current firmware (~1.4.x) is delivered through MOTU Pro Audio Control and was not captured [documented: [MOTU 828es specs](https://motu.com/products/proaudio/828es/specs.html)] |
| I9 | Program storage | A 32 MB SPI NOR flash, Spansion S25FL256S (code); partitions Boot, Linux, RootFs and User_Data ([B1](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#B1), [memory map](https://wiki.jamtronix.com/motu-828es/hardware/index.md#memory-map)); the root filesystem runs as a RAM disk ([S3](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#S3)) |
| I10 | Update path | MOTU Pro Audio Control or the Discovery app (documented); the `.update` container wraps a U-Boot uImage and a gzip'd ext2 root filesystem ([U2](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#U2), code); U-Boot also has a TFTP update-script path ([U3](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#U3), code) |
| I11 | Tools to start with | `strings`, zlib and a signature sweep to carve the update file (code); Ghidra's ARM setting for the ARM926 programs such as `MOTUAVBController` (inferred); the kernel is Linux 2.6.32 on DaVinci ([S2](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#S2)); the C674x DSP code was not read; no emulator known |
| I12 | Hazards | not known: nothing was sent to a unit, and no hazard is recorded; whether anything checks the update image is not decoded ([U4](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#U4)) |
| I13 | How a custom build gets in | not known: whether the unit accepts a modified image; the leading header block is not decoded ([U4](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#U4), [Q1](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#Q1)); U-Boot's TFTP script path and the serial console `ttyS0` are bring-up routes (code, [U3](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md#U3)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MOTU publishes the jacks; the unit carries MIDI IN and OUT on DIN, and the AVB platform can tunnel MIDI to the host | [midi-documented.md](https://wiki.jamtronix.com/motu-828es/midi-documented/index.md) |
| S2 | Undocumented MIDI | not traced: the MIDI path is in the control daemon and the kernel, which were not disassembled in this pass | [midi-undocumented.md](https://wiki.jamtronix.com/motu-828es/midi-undocumented/index.md) |
| S3 | Hardware and memory map | SoC, CPLD, flash, converters and PHY read from the firmware; block diagrams; the flash and memory map from U-Boot | [hardware.md](https://wiki.jamtronix.com/motu-828es/hardware/index.md) |
| S4 | Boot and firmware update | U-Boot → Linux 2.6.32 with an ext2 RAM disk; the flash partition map; a TFTP network-recovery path; no signature decoded | [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828es/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the firmware's own container and filesystems; stored user-settings format not decoded | [file-formats.md](https://wiki.jamtronix.com/motu-828es/file-formats/index.md) |
| S6 | Menu map | not mapped: the control surface is the device's web/OSC app, not a front-panel SysEx menu | [menu-map.md](https://wiki.jamtronix.com/motu-828es/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The 828es is **not** the mk3/828x family. It is a networked embedded-Linux SoC design: a **TI DaVinci OMAP-L138** (ARM926EJ-S running Linux + an on-chip TMS320C674x DSP running the mixer), a small Altera MAX CPLD for glue, 32 MB SPI NOR flash, AVB Ethernet, and a web-server control daemon | code |
| F2 | One firmware image serves the **828ES, 8PreES and UltraLite AVB (ES)** — the model strings are all in the root filesystem. This is MOTU's shared "AVB / Pro Audio" platform | code |
| F3 | The container is U-Boot's `uImage` wrapping **Linux 2.6.32** and a gzip'd **ext2 RAM-disk** root filesystem; the SoC, flash and memory map come straight from the embedded U-Boot environment | code |
| F4 | The control surface is **`/opt/motu/MOTUAVBController`**, the daemon that serves MOTU Pro Audio Control (the device-hosted web app) and drives the mixer and routing; MOTU also publish a Web API and an OSC API for it | code (the daemon); documented (the APIs) |
| F5 | The Altera MAX CPLD is programmed **at boot from Linux** over soft-JTAG by a Jam STAPL player (`ssjt`), using `Avb828ES.jbc` / `Avb8PreES.jbc` | code |
| F6 | The converters named in the drivers are **Cirrus** parts (CS4265 codec; CS5381/CS5346/CS5368 ADCs); MOTU's own specs for the 828es list ESS Sabre32 DACs, which the firmware strings do not name | code (the driver classes); documented (MOTU's spec, for the ESS DAC) |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828es/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
