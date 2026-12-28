# Akai S5000 and S6000

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Akai Professional |
| I2 | Model(s) covered | S5000 and S6000 rack samplers. One OS serves both (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)); the S6000 adds a detachable front panel, more outputs, the effects board and 128 voices as standard |
| I3 | Firmware studied | none read. Written from other people's published work and Akai's documents as they report them |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1998 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/akai/s5000)); reviewed in January 1999 with OS 1.00 (reported: [Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000)) |
| I8 | Latest official firmware | OS 2.14 (reported: [nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)); its date was not found |
| I9 | Program storage | OS in flash ROM, a 1,048,576-byte image for both models (reported: [P2](https://wiki.jamtronix.com/s5000/hardware/index.md#P2)); an OS file on a floppy at power-on is booted instead of the flash one (reported: [B1](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#B1)); the chips are not known |
| I10 | Update path | an OS file on a floppy at power-on, then Write Flash OS (reported: [U1](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#U1)); from OS 2.0 also over USB with the IB-S56USB board and ak.Sys (documented: [U2](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#U2)), or a third-party Windows updater (reported: [U3](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#U3)) |
| I11 | Tools to start with | an x86-family disassembler, the OS built with Watcom (reported, inferred: [P1](https://wiki.jamtronix.com/s5000/hardware/index.md#P1)); [MADLABZ](https://github.com/nkrypth/madlabz-os-ak56) rebuilt the source of 2.14 (reported: [A3](https://wiki.jamtronix.com/s5000/sources/index.md#A3)); no emulator for the whole unit is listed; [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools) and [watzo/aksy](https://github.com/watzo/aksy) speak the USB protocol (reported: [A1](https://wiki.jamtronix.com/s5000/sources/index.md#A1), [A2](https://wiki.jamtronix.com/s5000/sources/index.md#A2)) |
| I12 | Hazards | disk command `10 01` restarts the sampler on OS 2.14, which can then hang (reported: [W1](https://wiki.jamtronix.com/s5000/midi-documented/index.md#W1)); SysEx deletes memory, programs or files on disk without asking (reported: [D1](https://wiki.jamtronix.com/s5000/midi-documented/index.md#D1), [D3](https://wiki.jamtronix.com/s5000/midi-documented/index.md#D3)); don't switch off while flash is written, and an update can replace stored settings (reported: [U1](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#U1), [U5](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#U5)) |
| I13 | How a custom build gets in | an OS file on a floppy, run once or written to flash, as two third-party OSes do (reported: [B2](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#B2), [V6](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#V6)); they are MADLABZ OS 2.15 and S56K Expanded Edition ([V7](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#V7)); undone with a stock OS floppy (reported: [U4](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#U4)); what protects the floppy loader is not known ([Q2](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md#Q2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Akai's SysEx specification (version 2.10) is known only through [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), which cites it table by table; no MIDI chart read | [midi-documented.md](https://wiki.jamtronix.com/s5000/midi-documented/index.md) |
| S2 | Undocumented MIDI | reported by others: a screen read and meters over USB, MIDI notes over USB, a disk command that restarts the unit | [midi-undocumented.md](https://wiki.jamtronix.com/s5000/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications and options only; the CPU and DSP are not identified | [hardware.md](https://wiki.jamtronix.com/s5000/hardware/index.md) |
| S4 | Boot and firmware update | the floppy and USB update routes and the image size, reported | [boot-and-firmware.md](https://wiki.jamtronix.com/s5000/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | `.akp`, `.akm` and `.wav` on FAT disks, reported by [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md) | [file-formats.md](https://wiki.jamtronix.com/s5000/file-formats/index.md) |
| S6 | Menu map | the mode keys only; a script can press every key and read the screen (reported) | [menu-map.md](https://wiki.jamtronix.com/s5000/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A remote front panel over SysEx**: Akai's specification has key press, key release, data wheel and typed characters (section `20`); over the USB board the screen (320 × 240, 1 bit a pixel) and the level meters can be read too, by commands the specification leaves out | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md), citing Akai's specification for the key presses and capturing the screen and meters) |
| F2 | **Don't send the disk command `10 01`**: the specification calls it a refresh of the disk list, but on OS 2.14 it restarts the sampler, which can then hang until switched off | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| F3 | **Two third-party operating systems exist**, both built on OS 2.14: MADLABZ OS 2.15 (bug fixes, from a rebuilt source of the whole OS) and S56K Expanded Edition (auto sampling and auto looping) | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56), [Tubbritt/S56K-Expanded-Edition](https://github.com/Tubbritt/S56K-Expanded-Edition)) |
| F4 | The OS was compiled with the Watcom tools, which points to an x86-family processor; the part itself was not named in any source found | reported ([nkrypth/madlabz-os-ak56](https://github.com/nkrypth/madlabz-os-ak56)); inferred (the CPU family) |
| F5 | Ordinary MIDI channel messages sent inside the USB framing play the sampler as if they had come in at MIDI IN | reported ([tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/protocol.md)) |
| F6 | User data is stored on PC FAT disks as RIFF-style `.akp` programs, `.akm` multis and `.wav` samples | reported ([Sound On Sound](https://www.soundonsound.com/reviews/akai-s6000-s5000), [tbxx/s5000-tools](https://github.com/tbxx/s5000-tools/blob/main/docs/file-formats.md)) |

Across models: [Akai samplers compared](https://wiki.jamtronix.com/topics/compare-akai-s-series/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/s5000/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
