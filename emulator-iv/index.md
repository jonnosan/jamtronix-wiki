# E-mu Emulator IV and e64

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the **Emulator IV** (EIV, "E4") rack of 1994 and the **e64** rack of 1995, the first EOS hardware (digital board SK500; main boards AP413 and AP437-01 in the EIV, AP437-02 and AP500-02 in the e64) [documented: technical documents], and **the operating system before EOS 4** (versions 1.x to 3.x) on any EOS unit. EOS 4 runs on these two units as well, the same Classic EOS as on the E6400 [documented: EOS 4.0 manual]; for EOS 4.x see the [E6400 folder](https://wiki.jamtronix.com/e6400/index.md), which covers the later Classic board (AP524: E6400, E4X, E4XT, E-Synth) and whose findings on EOS 4.62 should also hold here except where the hardware differs [inferred]. The ColdFire Ultras are in [eos-ultra](https://wiki.jamtronix.com/eos-ultra/index.md). The E4K keyboard (1996) is mentioned only |
| I3 | Firmware studied | none read. Versions named in the sources: 1.10f, 1.4, 2.0, 2.1, 2.12, 2.50F, 2.51, 2.8, 3.0, 3.2 |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | EIV 1994; e64 1995 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Emulator); the EIV operation manual is dated 1994, documented) |
| I8 | Latest official firmware | for these units, EOS 4.62 Classic (see [e6400](https://wiki.jamtronix.com/e6400/index.md)); before EOS 4, the latest version named in E-mu's documents is 3.2 (documented: technical documents) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | the EIV manual's MIDI functions (modes, channels, controllers, Sample Dump), restated; no chart in it | [midi-documented.md](https://wiki.jamtronix.com/emulator-iv/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found for versions before 4; E-mu's remote-panel protocol of 1996 is reported for the EIV series | [midi-undocumented.md](https://wiki.jamtronix.com/emulator-iv/midi-undocumented/index.md) |
| S3 | Hardware and memory map | chips and boards from E-mu's parts lists and schematics; no memory map | [hardware.md](https://wiki.jamtronix.com/emulator-iv/hardware/index.md) |
| S4 | Boot and firmware update | flash OS, floppy update, boot diagnostics, version history to 4.10, flash and PAL requirements | [boot-and-firmware.md](https://wiki.jamtronix.com/emulator-iv/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the media and what they hold; formats as in [e6400/file-formats.md](https://wiki.jamtronix.com/e6400/file-formats/index.md) | [file-formats.md](https://wiki.jamtronix.com/emulator-iv/file-formats/index.md) |
| S6 | Menu map | the modules and their first menus, from the 1994 manual's menu maps; no script can navigate it on these versions | [menu-map.md](https://wiki.jamtronix.com/emulator-iv/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The OS is kept in flash and updated from a floppy at power-on**: with an OS disk in the drive the unit offers to copy it into flash; CopySys writes the installed OS back to a floppy. A reviewer called it the first musical instrument he had seen with its OS in flash | documented (EIV manual); reported ([Sound On Sound, April 1995](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html)) |
| F2 | **Diagnostics behind a password**: Master, Utils, Tests asks for one. The owner's manual prints a reversed-text joke in its place; E-mu's technical documents give it as 1358. Some tests erase the hard disk | documented |
| F3 | A PC-AT keyboard on the rear socket reaches every front-panel function: the only documented remote control of the panel | documented; reported ([Sound On Sound, April 1995](https://web.archive.org/web/20150607005839/http://www.soundonsound.com/sos/1995_articles/apr95/emuemulator4.html)) |
| F4 | E-mu wrote a remote-control protocol for the Emulator IV series over MIDI and SMDI in 1996 ("PEPtalk"), never published; on EOS 4 it is the remote front panel described in [e6400](https://wiki.jamtronix.com/e6400/midi-undocumented/index.md) | reported ([lentferj/eosed](https://github.com/lentferj/eosed)) |
| F5 | The software history from 1.4 to 4.10: SMDI and Program Change on/off arrive in 2.1, 17 filters and assignment groups in 3.00, 24 patch cords and WAVE/AIFF in 4.01; EOS 3.0 reached EIV and e64 owners as a paid upgrade, limited by their hardware | documented (technical documents); reported ([Sound On Sound, May 1997](https://www.soundonsound.com/reviews/emu-e4x)) |
| F6 | 68C020 at 25 MHz, two G-chips and four H-chips, a K-chip, a 68901 MFP, 1 MB of SRAM for the CPU, Intel boot-block flash for the OS; EOS 3.2 and later need 2 MB of flash and the Flash Prep disk | documented (parts list, schematic, update checklist) |
| F7 | Identity Reply member codes under EOS 4: `00 05` for the EIV, `01 05` for the e64 | documented (EOS SysEx Draft #30) |

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/emulator-iv/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
