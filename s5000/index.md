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
