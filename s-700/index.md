# Roland S-770, S-750 and S-760

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the **S-770** (1990), **S-750** (1991) and **S-760** (1993–94): Roland's 16-bit stereo rack samplers of the "S-700" series, which load their OS from disk and share one sound format on disk and CD-ROM. The SP-700 and DJ-70 use the same format and are mentioned only in passing |
| I3 | Firmware studied | none read. OS versions come from Roland's documents and downloads and from published tools; no addresses in this folder are from a program image |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | S-770 1990, S-750 1991 (reported: [Roland](https://articles.roland.com/a-history-of-roland-samplers/)); S-760: its MIDI implementation is dated 18 Nov 1993 (documented) and [Sound On Sound](https://www.soundonsound.com/reviews/roland-s760) reviewed it in February 1994 (reported) |
| I8 | Latest official firmware | S-770 and S-750: system 2.25; S-760: system 2.24 (documented: Roland's [Digital Sampler Compatibility Guide, 1997](https://www.sgroup.ca/archive/docs/Sampler_Compatibility_Guide.pdf)); both still offered by Roland ([S-770/750 2.25](https://www.roland.com/us/support/by_product/all/general_apps_tools/fd5600e0-0f34-4b85-acec-f2d7e7aa2abd/), [S-760 2.24](https://www.roland.com/global/support/by_product/s-760/updates_drivers/71a5ebcf-820a-446c-ace9-91c98b5b11a1/)) |
| I9 | Program storage | OS loaded from floppy or hard disk at each start by a small boot EPROM (documented); S-770 128 Kbit, S-760 32 KB at IC15 (reported: [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)); system settings sit in an EEPROM ([V1, V2](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#V1), [B1](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#B1), [U5](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#U5)) |
| I10 | Update path | A new system disk, written from Roland's floppy image with SDISK (documented); Roland still offers 2.25 and 2.24; owners boot from SCSI2SD or ZuluSCSI images too (reported, [U1](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#U1), [V6](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#V6), [U3](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#U3)) |
| I11 | Tools to start with | [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator): a MAME-based S-760 emulator and a C compiler for the CPU (reported); disk images: [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc), [NutsoSix/sector9](https://github.com/NutsoSix/sector9) ([A1 to A3](https://wiki.jamtronix.com/s-700/sources/index.md#A1)) |
| I12 | Hazards | Parameter SysEx (DT1, DAT) overwrites sounds in memory (documented); an S-760 message makes it load samples from its drive, and MIDI may not answer meanwhile ([X2](https://wiki.jamtronix.com/s-700/midi-documented/index.md#X2), [A8](https://wiki.jamtronix.com/s-700/midi-documented/index.md#A8)); the S-770 Hacker Menu holds EEPROM Initialise (documented, [B3](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#B3)) |
| I13 | How a custom build gets in | A system disk of your own, undone by booting another (inferred); the boot EPROM is not written by an OS update ([U4](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#U4)); [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) publishes S-760 OS Next, S-760FX and a clean-room boot ROM it says boot on real units (reported, [F6](#F6)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the S-760's MIDI implementation (Roland SysEx, model `34`, its address map, sample dump standard) and the S-770's, which shares the model ID | [midi-documented.md](https://wiki.jamtronix.com/s-700/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/s-700/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the S-770's chips from its service notes, the S-760's as an emulator project reports them; no memory map | [hardware.md](https://wiki.jamtronix.com/s-700/hardware/index.md) |
| S4 | Boot and firmware update | boot EPROM plus OS from floppy, hard disk or CD; OS versions; the S-770's **"Hacker Menu" test mode**; the S-760's power-on keys | [boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the `S770 MR25A` disk and CD filesystem, decoded by [bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc); Akai S1000 reading on the S-760 | [file-formats.md](https://wiki.jamtronix.com/s-700/file-formats/index.md) |
| S6 | Menu map | the modes, from the S-770 manual's mode chart; no script navigation | [menu-map.md](https://wiki.jamtronix.com/s-700/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The S-770 has a factory test mode, the "Hacker Menu"**: with F2 held at power-on, a sample named "Dragon" and a double right-click in a corner of a Performance Monitor page, it opens Tools (EEPROM initialise, wave memory check) and Analog Check | documented ([S-770 service notes, March 1990](https://archive.org/details/roland_S-770_SERVICE_NOTES)) |
| F2 | **All three share Roland model ID `34`**, 4-byte addresses and nibble data; the S-760's map covers volume, performance, patch, partial and sample parameters, and adds a message that makes the unit load samples from its current drive | documented ([S-760 MIDI implementation](https://cdn.roland.com/assets/media/pdf/S-760_MI.pdf), [S-770 manual](https://cdn.roland.com/assets/media/pdf/S-770_OM.pdf)) |
| F3 | **The OS is loaded from disk at every start**; the boot EPROM is small (128 Kbit on the S-770). The S-770/750 and the S-760 OS images are still on Roland's site | documented |
| F4 | **The disk and CD-ROM filesystem is public**: a fixed block map, a FAT of 9,216-byte clusters and five directories, checked on nine CDs from OS 1.04 to the S-760's 2.24 | reported ([bmxcode/samplerdisc](https://github.com/bmxcode/samplerdisc/blob/main/docs/formats/roland-s7xx.md)) |
| F5 | **The CPU is an Intel 80C196KB** (MCS-96), on the S-770 by its service notes and on the S-760 by an emulator project | documented ([S-770 service notes](https://archive.org/details/roland_S-770_SERVICE_NOTES)); reported ([JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)) |
| F6 | **Third-party OS for the S-760**: [JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator) publishes a replacement OS ("OS Next"), an effects OS ("S-760FX"), a clean-room boot ROM, a C compiler for the CPU and a MAME-based emulator; it says they boot on real units | reported ([JefroB/s760-Emulator](https://github.com/JefroB/s760-Emulator)) |
| F7 | The S-760 reads Akai S1000 sounds from SCSI media (not from floppy), which its manual does not say | reported ([Sound On Sound](https://www.soundonsound.com/reviews/roland-s760)); documented ([Roland's product page](https://www.roland.com/us/products/s-760/)) |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s-700/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
