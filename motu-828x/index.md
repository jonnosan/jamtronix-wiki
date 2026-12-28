# MOTU 828x

A 1U audio interface, the Thunderbolt generation of MOTU's 828: the 828mk3 platform carried one step on, with
FireWire dropped and Thunderbolt (plus USB 2.0) in its place. This page is our own off-line read of the 828x's
firmware update file; nothing was tried on a unit.

| ID | Item | Value |
|---|---|---|
| I1 | Maker | MOTU (Mark of the Unicorn) |
| I2 | Model(s) covered | 828x; the mk3-generation 828 it descends from is [motu-828mk3](https://wiki.jamtronix.com/motu-828mk3/index.md), and the whole 828 line over time is in [the 828 generations comparison](https://wiki.jamtronix.com/topics/compare-828-generations/index.md) |
| I3 | Firmware studied | an **initial off-line firmware read** of the **v1.03** update (`828x.bin`): the ARM application disassembled and decompiled; the DSP program identified but not disassembled; the FPGA bitstream identified but not decoded [code] |
| I4 | Units examined | none; nothing was sent to a unit and the updater was not run |
| I5 | Findings as of | 27 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 2014 (reported: [CDM, 21 Jan 2014](https://cdm.link/motu-828x-favorite-audio-interface-gets-thunderbolt-treatment/)) |
| I8 | Latest official firmware | v1.03 is the build read here (`828x.bin`); whether a later one exists was not checked [code] |
| I9 | Program storage | ARM flash above a 16 KB boot loader, plus an AT45-class serial flash (code, inferred: [B1](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#B1)); the application sits in the AT91SAM7S256's flash from `0x4000`, the FPGA bitstream and DSP program in the serial flash (code: [M2](https://wiki.jamtronix.com/motu-828x/hardware/index.md#M2), [C4](https://wiki.jamtronix.com/motu-828x/hardware/index.md#C4)) |
| I10 | Update path | MOTU's firmware updater, run on a computer (documented: [U1](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#U1)); one file with ARM, FPGA and DSP sections, each with a byte sum (code: [U2](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | an ARM7TDMI disassembler for the AT91SAM7S256 application (code: [F1](#F1)); a TMS320C6722 disassembler for the DSP program, not yet used here (code: [F2](#F2)); no emulator for the whole unit is listed |
| I12 | Hazards | a gated DEBUG MENU with destructive items is in the ARM code (code: [F6](#F6)); a vendor-HID debug channel is there too (code); whether the boot loader checks more than byte sums, and how to recover, is not known ([Q1](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#Q1), [Q2](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#Q2)) |
| I13 | How a custom build gets in | A rebuilt update file with its byte sums fixed, the likely route as no signature was seen (inferred: [U3](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#U3)); untried; the boot loader is not in the file and was not read ([Q1](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md#Q1)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | MOTU publishes the jacks, not a protocol; the unit carries MIDI IN and OUT on DIN | [midi-documented.md](https://wiki.jamtronix.com/motu-828x/midi-documented/index.md) |
| S2 | Undocumented MIDI | the control processor only transmits MIDI, as on the mk3; no received-MIDI handling found | [midi-undocumented.md](https://wiki.jamtronix.com/motu-828x/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and internal areas from the firmware; block diagrams; the FPGA is a Spartan-6, new for this generation | [hardware.md](https://wiki.jamtronix.com/motu-828x/hardware/index.md) |
| S4 | Boot and firmware update | MOTU's updater; the update file's three sections and checksums; no signature seen; the boot loader not read | [boot-and-firmware.md](https://wiki.jamtronix.com/motu-828x/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | nothing decoded | [file-formats.md](https://wiki.jamtronix.com/motu-828x/file-formats/index.md) |
| S6 | Menu map | not mapped: no manual was read for this write-up | [menu-map.md](https://wiki.jamtronix.com/motu-828x/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The 828x is the mk3-Hybrid platform one generation on: the same Atmel **AT91SAM7S256** ARM7 control processor, the same **TI TMS320C6722** DSP, and the same MOTU update-file container and control/debug surface | code; reported (the ARM and DSP parts, from the [mk3 teardown](https://khronscave.blogspot.com/2021/07/72-motu-828-mk3-teardown.html)) |
| F2 | The DSP program is **byte-identical** to the 828mk3 Hybrid's (same SHA-256) — the same mixer and effects code | code (the bytes) |
| F3 | The FPGA is upgraded from the mk3's Spartan-3E to a **Xilinx Spartan-6 XC6SLX45T** (IDCODE `0x04024093` read from the bitstream). The "T" part has a hard PCIe block and GTP transceivers, which is how Thunderbolt is carried | code (IDCODE); inferred (the Thunderbolt role) |
| F4 | **FireWire is dropped.** The update file holds a single FPGA configuration, not the mk3 Hybrid's two, and the transport strings are USB and Thunderbolt; no FireWire transport manager is in the ARM code | code; inferred |
| F5 | MIDI is **transmit-only**, as on every mk3-family model with MIDI: the ARM writes a send-byte register and reads only activity and status, and nothing reads a received byte | code (the register numbers); inferred (the direction, not re-proven here) |
| F6 | The ARM carries the mk3's service/debug surface, including a gated **DEBUG MENU** with destructive items, and a vendor-HID ASCII debug channel; new in the strings is **"ThunderBolt"** | code |

## Sources

[sources.md](https://wiki.jamtronix.com/motu-828x/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
