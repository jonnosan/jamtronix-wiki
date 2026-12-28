# MOTU 828 (2024, USB-C)

A 1U audio interface, the USB-C generation of MOTU's 828, introduced in 2024. It is a third, newer design again:
not the mk3/828x bare-metal ARM7-plus-FPGA platform, and not the 828es embedded-Linux SoC, but a TI Sitara
application SoC running a bare-metal C++ program, with a colour LCD and a host SysEx "property" control surface.
This page is our own initial off-line read of its firmware update file; **nothing was tried on a unit.**

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | the 2024 USB-C 828, MOTU's "Gen5" USB platform. This is a different unit from the 2001 original, the 828mkII, the [828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md), the [828x](https://wiki.jamtronix.com/motu-828x/index.md) and the [828es](https://wiki.jamtronix.com/motu-828es/index.md); the whole line over time is in [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) |
| I3 | Firmware studied | an **initial off-line firmware read** of the **v1.1.8+2458f7dace00** update (16 Oct 2024): the `MOTU828` container reverse-engineered from scratch and the ARM ELF payload carved and parsed; the SoC, DSP, GPU, FPGA and board topology read from strings and the section map; no code disassembled yet [code] |
| I4 | Units examined | none; nothing was sent to a unit and no vendor program was run |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2024, at NAMM (reported: [Sound On Sound, Jan 2024](https://www.soundonsound.com/news/motu-redesign-828-interface), [KVR Audio](https://www.kvraudio.com/news/motu-ships-redesigned-828-audio-interface-59768)) |
| I8 | Latest official firmware | the build read here is v1.1.8+2458f7dace00, dated 16 Oct 2024, from MOTU's CDN; whether a later one exists was not checked [code] |
| I9 | Program storage | SPI NOR flash, with the FPGA bitstream, part not identified [inferred]; the SoC's boot ROM loads the image from it ([boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md#B1)) [code; inferred] |
| I10 | Update path | A `MOTU828` file over USB, sent by MOTU's host software (documented); one plain ARM ELF payload and a 192-byte trailer not yet decoded ([boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md#U2)) [code] |
| I11 | Tools to start with | An ELF reader and an ARMv7-A disassembler [code]; the payload was built with the Arm GNU Toolchain 13.2 ([hardware.md](https://wiki.jamtronix.com/motu-828-2024/hardware/index.md#H2)) [code]; the container's fields are mapped ([boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md#the-motu828-container)) [code] |
| I12 | Hazards | A factory/diagnostic shell has a factory reset that erases all settings [code]; how it is reached is not known ([menu-map.md](https://wiki.jamtronix.com/motu-828-2024/menu-map/index.md#TC2)); a Recovery Mode is named, entry not known ([boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md#U4)) [code] |
| I13 | How a custom build gets in | not known; whether the trailer is a signature that is checked at install or boot is open ([boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md#U3)) [code] |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MOTU publishes the jacks, not a protocol; the unit carries MIDI IN and OUT on DIN (with Thru) | [midi-documented.md](https://wiki.jamtronix.com/motu-828-2024/midi-documented/index.md) |
| S2 | Undocumented MIDI | a host **SysEx "property" get/set** control surface is present in the strings; the command byte table was not extracted (needs disassembly) | [midi-undocumented.md](https://wiki.jamtronix.com/motu-828-2024/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the SoC family, DSP, GPU, FPGA, converters (by board designator) and I2C topology from the firmware; the full section/memory map; block diagrams | [hardware.md](https://wiki.jamtronix.com/motu-828-2024/hardware/index.md) |
| S4 | Boot and firmware update | the `MOTU828` container; one ARM ELF with its MPU/DSP/GPU/FPGA sections; a 192-byte signature trailer, not decoded; a recovery mode named in the strings | [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828-2024/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the firmware image's own container; the stored user-settings format not decoded | [file-formats.md](https://wiki.jamtronix.com/motu-828-2024/file-formats/index.md) |
| S6 | Menu map | not mapped: no manual was read, and nothing was tried on a unit | [menu-map.md](https://wiki.jamtronix.com/motu-828-2024/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The 2024 USB-C 828 is a **third, distinct architecture** — neither the mk3/828x (ARM7 + Spartan FPGA, bare-metal) nor the 828es (OMAP-L138 embedded Linux + AVB). It is a **TI Sitara DRA7xx/AM57xx** application SoC running a **bare-metal C++** program (no Linux) | code |
| F2 | The SoC carries a **dual Cortex-A15 MPU**, an on-chip **C66x DSP** for the audio engine, a **PowerVR SGX GPU** for the colour-LCD UI, and a **Cortex-M4 "IPU"**. The MPU application, the DSP image, the GPU image and the FPGA bitstream all ship inside one ARM ELF | code |
| F3 | Audio glue is a **Lattice iCE40-Ultra (iCE5LP4K)** FPGA, SPI-programmed at boot — not the Spartan FPGA of the mk3/828x nor the Altera CPLD of the 828es | code |
| F4 | The host connection is **USB-C** (a CDC + HID + WinUSB device). **No AVB networking stack** is present, unlike the 828es: the SoC's Ethernet MAC appears, but no gPTP/AVDECC/1722 strings | code |
| F5 | The firmware image is a brand-new MOTU container, magic **`MOTU828`**: a 64-byte header wrapping one plaintext **ARM ELF32** (entry `0x84000000`) plus a 192-byte signature trailer. The payload is **not encrypted** | code |
| F6 | The control surface is a host **SysEx "property" get/set** protocol (a key/index/value datastore, the same idea as MOTU's AVB Web/OSC model); a rich **factory/diagnostic shell with destructive items** is present. The command bytes and the entry conditions were not extracted this pass | code |
| F7 | The **exact converter part numbers are not in the image** — only board designators (ADC0/1, DAC0/1). Identifying the parts needs a teardown or FCC internal photos | code (the designators); not determined (the parts) |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828-2024/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
