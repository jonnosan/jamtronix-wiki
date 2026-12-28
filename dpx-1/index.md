# Oberheim DPX-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Oberheim, a division of ECC Development Corporation |
| I2 | Model(s) covered | the DPX-1 Digital Sample Player (2U rack, 1987): it does not sample, it plays sounds loaded from other makers' sampler disks. The HDX-20 hard disk and the CD-ROM / individual-outputs kit are covered as options |
| I3 | Firmware studied | none read. Software versions 1.0 to 2.2 are known from Oberheim's addendum and engineering change orders; no addresses in this folder |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1987 (reported: reviewed by [Sound On Sound in July 1987](https://www.muzines.co.uk/articles/oberheim-dpx1-sample-player/2478)) |
| I8 | Latest official firmware | 2.2, released to service centres with ECO 1117, January 1988 (documented: [service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf), [2.1/2.2 addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)) |
| I9 | Program storage | Two 28-pin EPROMs, H and L, in sockets U413 and U310 (documented); the whole program, with no loader ([hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md#P2)); ROM test tones play with no disk loaded ([B2](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#B2)) |
| I10 | Update path | EPROM swap by a service centre, versions 1.0 to 2.2 (documented); going from 1.x to 2.2 also moves a jumper by C409 ([boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | A 68000 disassembler, the H and L EPROMs interleaved as high and low bytes (documented: the CPU, inferred: the byte order); no emulator or disk tool known; no image has been read here ([hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md#P2)) |
| I12 | Hazards | A sample dump header clears all of memory as the dump starts (documented); no other hazard is known, as no firmware was read ([midi-documented.md](https://wiki.jamtronix.com/dpx-1/midi-documented/index.md#D8)) |
| I13 | How a custom build gets in | New EPROMs in sockets U413 and U310, the maker's own route (documented); undone by refitting the old pair (inferred); no third-party firmware is known ([boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md#U4), reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | channels, modes, controllers, MIDI echo, the sample dump standard, from the manual and addendum; no SysEx of its own | [midi-documented.md](https://wiki.jamtronix.com/dpx-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/dpx-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | 68000 processor, program EPROM sockets and a few parts from the service manual's change orders; no memory map | [hardware.md](https://wiki.jamtronix.com/dpx-1/hardware/index.md) |
| S4 | Boot and firmware update | EPROM swaps by service centres, every version from 1.0 to 2.2; ROM test tones | [boot-and-firmware.md](https://wiki.jamtronix.com/dpx-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | which disks it reads (Emulator II, Prophet 2000 series, Mirage, Akai S900) and its own backup format; none decoded | [file-formats.md](https://wiki.jamtronix.com/dpx-1/file-formats/index.md) |
| S6 | Menu map | complete from the manual and addendum: six functions on a two-digit display; no script navigation | [menu-map.md](https://wiki.jamtronix.com/dpx-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **It reads five disk formats and converts each to 12-bit linear on loading**: [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md) (5.25", performance disks, not library disks), Sequential [Prophet 2000/2002/2002+](https://wiki.jamtronix.com/prophet-2002/index.md), Ensoniq Mirage, [Akai S900](https://wiki.jamtronix.com/s900/index.md) (from 2.1), and its own backups (from 2.2) | documented ([owner's manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Owner%20Manual.pdf), [addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)) |
| F2 | **Seven software versions**: 1.0, 1.1, 1.3, 1.4, 1.5, 2.1 and 2.2, each a pair of 28-pin EPROMs (H and L) for a 68000; changing from 1.x to 2.x moves a jumper | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf)) |
| F3 | **2.2 lets it write disks**, in Oberheim's own format only: a backup of whatever is in memory, from any source disk, a CD-ROM or a MIDI sample dump, which loads faster than the original and can carry the front-panel settings | documented ([addendum](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20OS%20Firmware%202.1%20%26%202.2%20Addendum.pdf)) |
| F4 | **The sample dump standard is the only data path over MIDI**; 2.2 can start sends and requests itself, of one recording or all, so a disk of chosen sounds can be built from several samplers | documented |
| F5 | **Test tones in ROM**: with no disk loaded, patch 01 plays a sawtooth and patches 02–04 sine waves | documented ([service manual](https://audiopro.r-massive.com/Oberheim/DPX/Oberheim%20DPX-1%20Service%20Manual.pdf)) |
| F6 | **Upgrades from Oberheim**: a CD-ROM interface (for Optical Media International's CDS3 drive) and eight individual voice outputs on one back-panel kit; support for the HDX-20 SCSI hard disk from 2.1 | documented |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/dpx-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
