# Korg DSM-1

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Korg |
| I2 | Model(s) covered | the DSM-1 rack sampler. The DSS-1 keyboard, its predecessor, is related and mentioned where its disks and design bear on the DSM-1 |
| I3 | Firmware studied | none: no firmware image was read. Facts are from Korg's owner's manual and other people's published work |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1987 (reported: [Vintage Synth Explorer](https://www.vintagesynth.com/korg/dss-1), [Wikipedia](https://en.wikipedia.org/wiki/Korg_DSS-1)) |
| I8 | Latest official firmware | not found; no Korg version list |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete from the owner's manual: channel messages and the whole SysEx set (function IDs, formats, data encoding) | [midi-documented.md](https://wiki.jamtronix.com/dsm-1/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/dsm-1/midi-undocumented/index.md) |
| S3 | Hardware and memory map | specifications and sockets from the manual; CPU reported, two sources disagree; no memory map | [hardware.md](https://wiki.jamtronix.com/dsm-1/hardware/index.md) |
| S4 | Boot and firmware update | start-up from the manual; no Korg version list found; update by EPROM swap | [boot-and-firmware.md](https://wiki.jamtronix.com/dsm-1/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | disk geometry reported; the two disk kinds, their directories and the protect flag documented; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/dsm-1/file-formats/index.md) |
| S6 | Menu map | the eleven modes and their numbered functions, from the manual; a script can read and set the mode only | [menu-map.md](https://wiki.jamtronix.com/dsm-1/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The SysEx set is fully documented**: Korg ID `42`, format `3n`, device ID `15`, with list, parameter and PCM dumps, parameter change, write requests and in-memory PCM edits (move, fill, reverse) | documented |
| F2 | **A Mode Data message reports the current mode and can switch the unit into a Remote Edit mode** that locks the panel (all but PLAY) and ignores non-SysEx MIDI; it also selects a combination and the program being edited | documented |
| F3 | Sample memory is 4 banks addressed by 19-bit word addresses over SysEx; PCM words are 12-bit, sent as two 7-bit bytes | documented |
| F4 | Disks are 3.5-inch HD, 80 cylinders × 2 sides × 10 sectors of 1,024 bytes (1,600 KB); it reads DSS-1 disks (5 sectors a track, DD) but writes HD only | reported ([HxC forum](https://hxc2001.com/floppy/forum/viewtopic.php?p=14899)); documented (DSS-1 loading) |
| F5 | The rear panel has an **HSI** (high-speed interface) socket, through which a host can also use the remote edit mode; its protocol is not documented | documented |
| F6 | No Korg version list, update procedure or test mode was found | — |

Across models: [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/dsm-1/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
