# Drumulator

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the Drumulator digital drum machine, with E-mu's Pad Programmer and factory MIDI retrofit, and the [HKA Design D8KM](https://hkadesign.org.uk/d8km.html) board (eight kits and MIDI) more briefly |
| I3 | Firmware studied | OS 3.00 (one 8 KB program image, its file named 3.0 and 840917), read off line in Ghidra: reset, boot entry, restart routines and tables, about a fifth of it disassembled. Software P1.05 (label 830405) and P2.00 (831006) from E-mu's service manual |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | 1983, at US$995 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_Drumulator)); reviewed in June 1983 ([Electronics & Music Maker](https://www.muzines.co.uk/articles/e-mu-drumulator/6047)) |
| I8 | Latest official firmware | P3.00, described as the final version (reported: [HKA Design](https://hkadesign.org.uk/d8km.html)); the image read here is named 3.0 and 840917, 17 September 1984 (reported: the image's file name) |
| I9 | Program storage | One 2764 EPROM (8 KB) in socket 12K (documented: service manual); sounds in four socketed 93128 mask ROMs ([P2](https://wiki.jamtronix.com/drumulator/hardware/index.md#P2), [P5](https://wiki.jamtronix.com/drumulator/hardware/index.md#P5)) |
| I10 | Update path | EPROM swap in socket 12K, no loader (documented: [U1](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#U1)); E-mu made P2.00 kits for service centres |
| I11 | Tools to start with | Ghidra Z80, raw binary at base 0 (code: [J1–J6](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#ghidra-quick-start)); labels in [ghidra-labels.csv](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/drumulator/ghidra-labels.csv); [Lemus's firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md) give OS 3.00's MIDI, display, slider and cassette routines (reported); E-mu's debug PROMs run 14 hardware tests ([the debug package](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#the-debug-package), documented); the [Lemus em-drums-d](https://github.com/lemus-dev/lemus/tree/main/machines/drumulator) plug-in runs OS 3.00 on an emulated board (reported) |
| I12 | Hazards | Debug tests T6, T7 and T9 overwrite the battery RAM (documented: [the debug package](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#the-debug-package)); a battery RAM changed while off shows bAd and must be cleared ([B4](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#B4)); ERASE, CASSETTE, ENTER clears everything ([K3](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#K3)) |
| I13 | How a custom build gets in | a new EPROM in socket 12K, undone by refitting the old one (documented: [U1](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#U1), inferred: [U3](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#U3)); a new kit needs a program matched to its sample layout, as on the [HKA D8KM](https://hkadesign.org.uk/d8km.html) board ([U2](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md#U2)) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none as built; E-mu's **RS-232 External Computer Control mode**, documented in the service manual, restated in full, with clock, gate and tape sockets | [midi-documented.md](https://wiki.jamtronix.com/drumulator/midi-documented/index.md) |
| S2 | Undocumented MIDI | the factory MIDI retrofit plays notes through the computer-control mode on P3.00 (reported); OS 3.00 reads the MIDI bits in software, with a CTC interrupt and a timed loop, by [Lemus's notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md) (reported); our partial read did not reach that code | [midi-undocumented.md](https://wiki.jamtronix.com/drumulator/midi-undocumented/index.md) |
| S3 | Hardware and memory map | complete at block level from the service manual: Z80, CTC, E-mu's register-file sound controller; the program at `0x0000`–`0x1FFF` (code); RAM, interrupt and port addresses from an emulator's notes (reported) | [hardware.md](https://wiki.jamtronix.com/drumulator/hardware/index.md) |
| S4 | Boot and firmware update | software history, version display, the POOF memory clear, **E-mu's debug PROM set with 14 tests**; OS 3.00's reset and boot entry, and a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/drumulator/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | storage and cassette operations; byte layout not decoded | [file-formats.md](https://wiki.jamtronix.com/drumulator/file-formats/index.md) |
| S6 | Menu map | the modes, value pages, cassette, hidden modes and debug PROM, from the service manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/drumulator/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Hold EXT CLOCK and press RUN/STOP**: the panel goes dark and the unit plays sounds from 9,600-baud serial bytes on its CLK/CASS IN jack, one byte a hit (high four bits the level, low four the sound); ENTER returns. It was fitted to every unit | documented ([E-mu, Drumulator service manual, 1983](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| F2 | **Hold MEM and press and hold CASSETTE** to show the software revision | documented ([service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| F3 | **Hold EXT CLOCK and press and hold RECORD** for a PADS mode the manual calls unimplemented | documented ([service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| F4 | Software P2.00 (6 Oct 1983) replaced P1.05 (5 Apr 1983), adding 64 songs and a song edit mode | documented ([service manual, ECO 058](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| F5 | E-mu's later MIDI retrofit is MIDI In only and plays notes; with the final P3.00 software the notes are taken in the computer-control mode of F1, and the MIDI channel is the same number as the external clock divider | reported ([HKA Design, D8KM manual](https://www.hkadesign.org.uk/d8km/d8km_manual.pdf); [HKA Design](https://hkadesign.org.uk/d8km.html)) |
| F6 | E-mu's debug set (a program PROM for 12K and a sound PROM for 1E) runs 14 numbered tests, from lamps and keys to RAM retention, test waves through each channel, filters and the CTC | documented ([service manual](https://manuals.fdiskc.com/tree/EMU/EMU%20Drumulator%20Service%20Manual.pdf)) |
| F7 | Sound comes from E-mu's register-file controller: 16-bit registers in two 2114 RAMs, a microcode PROM, eight channels sharing one companding converter, a level converter and eight sample-and-holds, the design carried into the [SP-12](https://wiki.jamtronix.com/sp-12/index.md) and [SP-1200](https://wiki.jamtronix.com/sp-1200/index.md) | documented; the lineage inferred |
| F8 | OS 3.00's reset at `0x0000` jumps over E-mu's 1984 copyright text to the boot routine at `0x006A`; the copyright is the image's only text, since the panel shows only digits and lights | code |
| F9 | `RST 38` at `0x0038` is a two-byte jump, used as a one-byte call 18 times in the boot code; `RST 08` at `0x0008` is a 92-byte routine | code |
| F10 | OS 3.00 takes MIDI with no UART: in the EXT CLOCK + RUN/STOP mode a CTC channel interrupts on each byte's start edge and the program reads the eight bits from an input port 32 µs apart; notes 35–60 play the sounds, the level is the velocity divided by eight, and note 60 is the click | reported ([Lemus firmware notes](https://github.com/lemus-dev/lemus/blob/main/machines/drumulator/docs/firmware.md)); our read did not reach this code |

Related: [SP-12](https://wiki.jamtronix.com/sp-12/index.md), its successor, also a Z80 with a CTC; [Emulator](https://wiki.jamtronix.com/emulator/index.md) and [Emulator II](https://wiki.jamtronix.com/emulator-ii/index.md), E-mu's Z80 samplers of the same years; [DMX](https://wiki.jamtronix.com/dmx/index.md) and [Drumtraks](https://wiki.jamtronix.com/drumtraks/index.md), its rivals of 1983–84.

## Sources

[sources.md](https://wiki.jamtronix.com/drumulator/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
