# Roland S-770, S-750 and S-760: menu map

The S-770's modes and their pages with system 1.x, from the mode chart at the front of its owner's manual and the key
names its service notes use; the S-750 runs the same system with more pages in 2.x, and the S-760 has six modes on a
smaller panel. Complete at the level of modes and pages; fields are not mapped. The S-760's service pages (its boot
monitor's Setup Menu and Self Check, and its OS's Hacker Mode and checks) are added from the code of the boot monitor
and System 2.24; its six ordinary modes are not mapped. Nothing was watched on a unit. The monitor and mouse show the
same pages in fuller form.

## Panel

| ID | Control | What it does | Remote | Tag |
|---|---|---|---|---|
| C1 | PERFORMANCE, SOUND, SYSTEM | choose a mode | none | documented |
| C2 | F1–F5 | the page functions shown along the bottom of the screen | none | documented |
| C3 | S1, S2 | choose and confirm, or step a value | none | documented |
| C4 | Cursor keys | move on a page | none | documented |
| C5 | Value dial | change a value | none | documented |
| C6 | EXIT | back one level | none | documented |
| C7 | Mouse (MU-1), RC-100 | the same on a monitor; the RC-100 has an overlay for this model | none | documented |
| C8 | F2 held at power-on | with the further steps in [boot-and-firmware.md](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md), the Hacker Menu (S-770) | none | documented (service notes) |
| C9 | Keys held at power-on (S-760) | read by the boot monitor from the key matrix; lead to its Setup Menu, EEPROM Initialize and other boot paths ([B13](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#B13)); which held-key bit leads to which is not traced. [llamamusic.com](https://llamamusic.com/s50s550/sinfo.html) reports PREVIEW (push) + F1 for the boot version and MODE held about 15 s for a setup mode ([B6, B7](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#B6)) | none | code; reported (the keys) |

## Overview

```mermaid
stateDiagram-v2
    off --> perf: power
    off --> hacker: power with F2, then the steps
    off --> monitor: S-760, keys held at power-on
    monitor --> perf: EXIT, the system loads
    perf --> sound: SOUND
    perf --> system: SYSTEM
    sound --> perf: PERFORMANCE
    sound --> system: SYSTEM
    system --> perf: PERFORMANCE
    system --> sound: SOUND
```

## States

| ID | State | You see | Path | Set here | Tag |
|---|---|---|---|---|---|
| S1 | `perf.play` | Play pages 1–4 | (home) | performance in use | documented |
| S2 | `perf.edit` | Edit Performance: Common pages 1–4; Disk, Delete, Initialize, Set Volume ID, Select | F1 | parts, levels, zones | documented |
| S3 | `perf.midi` | MIDI Filter 1 and 2, Patch Map | F2 | receive switches, program map | documented |
| S4 | `perf.monitor` | Monitor: MIDI, Module | F3 | — | documented |
| S5 | `sound.patch` | Edit Patch: Common, Split, Control | SOUND | patches | documented |
| S6 | `sound.partial` | Edit Partial: Common, SMT, TVF, TVA, LFO | SOUND, F2 | partials | documented |
| S7 | `sound.sample` | Edit Sample: Sampling, Loop, Truncate, Smoothing, Normalize, Set Stereo/Mono | SOUND, F3 | samples | documented |
| S8 | `sound.resample` | Resampling: Common, TVF, TVA, Execute | SOUND, F4 | — | documented |
| S9 | `system.prm` | System PRM pages 1 and 2 | SYSTEM | master tune, control channel, master clock, outputs | documented |
| S10 | `system.disk` | Disk Tools: Load, Save, Copy, Delete, Utility, Drive Select, Save Sys | SYSTEM, F2 | load and save | documented |
| S11 | `system.scsi` | SCSI Config, Drive Select, Save Sys | SYSTEM, F3 | SCSI IDs | documented |
| S12 | `system.midi` | MIDI Config, Dump | SYSTEM, F4 | device ID, volume dump | documented |
| S13 | `hacker` | Hacker Menu: Tools, Analog Check | unknown | EEPROM initialise, wave memory check | documented (S-770 service notes) |
| S14 | `monitor.setup` | S-760 boot monitor: `>>Setup Menu<<` with Self SCSI ID, Boot Drive, Controller, LCD Contrast and `Press [EXIT] for Booting` | power-on: MODE held about 15 s | the unit's SCSI ID, boot drive, controller (panel and LCD, mouse and monitor, RC-100 and monitor), LCD contrast, kept in the EEPROM | code; reported (the keys, llamamusic.com) |
| S15 | `monitor.selfcheck` | S-760 boot monitor: Self Check Mode with RAM Check, Peripheral Check, `waiting for MIDI`, `Now Initializing` | unknown | — | code |
| S16 | `s760.hacker` | S-760 OS: `!! Hacker Mode Enable !!` and an alternate main screen with the full Perform, Patch, Partial, Sample, Disk and System menu | unknown | — | code |
| S17 | `s760.midi-monitor` | S-760 OS: MIDI Monitor, read-only | unknown | — | code (strings) |
| S18 | `s760.module-monitor` | S-760 OS: Module Monitor, read-only | unknown | — | code (strings) |
| S19 | `s760.analog-monitor` | S-760 OS: Analog Input Monitor, read-only | unknown | — | code (strings) |
| S20 | `s760.scsi-check` | S-760 OS: SCSI Device check, read-only | unknown | — | code (strings) |
| S21 | `s760.tape-check` | S-760 OS: Tape Streamer Check, read-only | unknown | — | code (strings) |

## Moves

| ID | From | Do | To | When | Remote | Tag |
|---|---|---|---|---|---|---|
| M1 | `off` | power | `perf.play` | after the system loads | none | documented |
| M2 | `off` | power-on: F2 | `perf.play` | then the Hacker Menu steps open `hacker` | none | documented |
| M3 | `perf.play` | F1 | `perf.edit` | | none | documented |
| M4 | `perf.play` | F2 | `perf.midi` | | none | documented |
| M5 | `perf.play` | F3 | `perf.monitor` | | none | documented |
| M6 | `perf.*` | EXIT | `perf.play` | | none | documented |
| M7 | `perf.*`, `system.*` | SOUND | `sound.patch` | | none | documented |
| M8 | `sound.patch` | F2 | `sound.partial` | | none | documented |
| M9 | `sound.patch` | F3 | `sound.sample` | | none | documented |
| M10 | `sound.patch` | F4 | `sound.resample` | | none | documented |
| M11 | `perf.*`, `sound.*` | SYSTEM | `system.prm` | | none | documented |
| M12 | `system.prm` | F2 | `system.disk` | | none | documented |
| M13 | `system.prm` | F3 | `system.scsi` | | none | documented |
| M14 | `system.prm` | F4 | `system.midi` | | none | documented |
| M15 | `sound.*`, `system.*` | PERFORMANCE | `perf.play` | | none | documented |
| M16 | `perf.monitor` | type the name, then right-button double-click in the lower right corner | `hacker` | after power-on with F2 and a sample named "Dragon" | none | documented (S-770 service notes) |
| M17 | `off` | power-on: MODE held about 15 s | `monitor.setup` | S-760; the code branches on held keys; MODE held about 15 s is reported to open a setup mode with the same controller and LCD contrast settings ([llamamusic.com](https://llamamusic.com/s50s550/sinfo.html), [B7](https://wiki.jamtronix.com/s-700/boot-and-firmware/index.md#B7)); which held-key bit leads to which is not traced | none | code (the branch); reported (the keys, llamamusic.com) |
| M18 | `monitor.setup` | EXIT | `perf.play` | the monitor boots the system from the chosen drive; `perf.play` stands for the S-760's first page, whose modes are not mapped | none | code |

The F-key assignments above are the order of the manual's mode chart; which key opens which page is inferred from it.

## Tasks

| ID | To do this | Go to | Then | Tag |
|---|---|---|---|---|
| T1 | Load a volume | `system.disk` | Load | documented |
| T2 | Send a volume by SysEx | `system.midi` | Dump | documented |
| T3 | Read an S-550 disk | `system.disk` | Convert Load | documented |
| T4 | Install a new system on the hard disk | `system.disk` | boot from the floppy, then Save Sys | documented |

## Take care

| ID | Where | What happens | Tag |
|---|---|---|---|
| K1 | `system.disk` Save, Delete, Utility (format) | data on the drive is replaced or erased | documented |
| K2 | `hacker` | factory tools; EEPROM Initialize resets the system parameters | documented |
| K3 | `off` | switching off loses memory | documented |
| K4 | `monitor.setup` | the S-760 monitor's EEPROM Initialize flow rewrites the stored settings | code |
| K5 | `s760.hacker` | the S-760 OS's Clear Internal Memory, disk Format and EEPROM Initialize (on which pages is not traced) | code |

## Remote navigation

No. MIDI moves parameters and samples by SysEx and the sample dump standard ([midi-documented.md](https://wiki.jamtronix.com/s-700/midi-documented/index.md));
no message presses a key or reads the screen. On the S-760 this is a complete enumeration of the OS's SysEx command
table: the key path is fed only by the key-matrix scan and the screen is drawn through local registers with no dump
command [code]. Its `Remote Mode (MIDI/SCSI)` takes messages not traced ([midi-undocumented.md](https://wiki.jamtronix.com/s-700/midi-undocumented/index.md#U4)),
and the mouse or RC-100 with a monitor drive the same pages over their own cable.

## Open questions

| ID | Question |
|---|---|
| Q1 | The S-760's six modes and their pages |
| Q2 | Which F key opens which page, checked on a unit |
| Q3 | The pages system 2.x added (Edit Sample 2, Patchwork and others) |
| Q4 | Which S-760 keys at power-on reach the Setup Menu and Self Check, checked on a unit |
| Q5 | How the S-760's Hacker Mode and its check pages are reached |
