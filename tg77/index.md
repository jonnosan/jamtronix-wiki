# Yamaha TG77

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha |
| I2 | Model(s) covered | the TG77 RCM tone generator (three rack units), the SY77 workstation without keys, sequencer or disk drive. The family: the SY77 (1989) and the larger SY99 (1991), which share its AFM and AWM2 voice architecture and its SysEx (reported: [nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77)) |
| I3 | Firmware studied | none read; no TG77 version list was found. No addresses in this folder are for a build |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1990 (reported: [soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)); [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_TG77) gives 1989, with the SY77 |
| I8 | Latest official firmware | not found |
| I9 | Program storage | 27C010 EPROMs on the DM board, or a 2 Mbit mask ROM on some boards (reported: owners in a [Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)); jumpers pick which |
| I10 | Update path | An EPROM swap (inferred); Yamaha published no update or loader for owners ([U1](https://wiki.jamtronix.com/tg77/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | H8/500 disassembly for the H8/532, e.g. [MAME's h8500 core](https://github.com/mamedev/mame/tree/master/src/devices/cpu/h8500) (reported); no emulator of the TG77 or SY77 exists, and [c4ashley/ghidra-h8-500](https://github.com/c4ashley/ghidra-h8-500) adds the CPU to Ghidra |
| I12 | Hazards | A received bulk dump replaces internal voices and multis unless Bulk Protect is on (documented); a battery change loses internal memory; units with missing EPROMs boot blank ([V1](https://wiki.jamtronix.com/tg77/boot-and-firmware/index.md#V1)) |
| I13 | How a custom build gets in | New EPROMs in the program sockets (inferred); undone by refitting the originals; none has been made |

Rows I9 to I13 are the device's firmware starter: the wiki shows each one's first clause, up to the first `;`, in a box
at the top of the device page.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Yamaha's MIDI data format for the TG77 summarised: bulk dump and parameter change headers, the program-change table, receive switches | [midi-documented.md](https://wiki.jamtronix.com/tg77/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; no firmware read | [midi-undocumented.md](https://wiki.jamtronix.com/tg77/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the CPU from an owner's report, the Yamaha chips by part number only; no memory map | [hardware.md](https://wiki.jamtronix.com/tg77/hardware/index.md) |
| S4 | Boot and firmware update | program chips; an SY77 test-menu report; no TG77 key combinations confirmed | [boot-and-firmware.md](https://wiki.jamtronix.com/tg77/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the MCD64 data card and waveform cards; layouts not decoded | [file-formats.md](https://wiki.jamtronix.com/tg77/file-formats/index.md) |
| S6 | Menu map | the three modes and the Utility jobs from the owner's manual, with page-jump numbers summarised; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/tg77/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | The CPU is a Hitachi H8/532 (an HD6475328, the one-time-programmable version) on a 20 MHz crystal, a member of the H8/500 family also used by Roland's SC-55 and JV-880 and by Alesis's QS series | reported (an owner in a [Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| F2 | The program is in 27C010 EPROMs (the service manual lists five sockets, IC130–IC133 among them) or, on some boards, a mask ROM with a gate and jumpers rerouting the chip selects | reported ([Yamaha Musicians thread](https://yamahamusicians.com/forum/threads/how-to-fix-a-not-totally-dead-tg77.16042/)) |
| F3 | Sound is Yamaha's RCM: 16 AFM voices (six-operator FM, 45 algorithms) and 16 AWM2 sample voices from 112 waves, with four effect blocks; the custom chips are YM7102, YM7103, YM7107 and YM7119, two of each, and three YM3029 DACs | documented (architecture); chips reported ([soundprogramming.net](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)) |
| F4 | SysEx: bulk dumps `F0 43 0n 7A` with an ASCII header such as `LM  8101VC` for voices, and parameter changes `F0 43 1n 34`; the SY77 and SY99 use the same formats | documented ([TG77 MIDI data format](https://soundprogramming.net/synthesizers/yamaha/yamaha-tg-77/)); family reported ([nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77)) |
| F5 | No emulator, custom firmware or firmware study of the TG77, SY77 or SY99 was found. Editors exist: [nseaSeb/Sysex77](https://github.com/nseaSeb/Sysex77), [chriswareham/sy77](https://github.com/chriswareham/sy77), [abudd1094/TG77_Interface](https://github.com/abudd1094/TG77_Interface). Neither [altstrument](https://altstrument.org/) nor [awesome-music-gear-firmware: Yamaha](https://github.com/Lapin/awesome-music-gear-firmware#yamaha) has an entry | reported |

## Sources

[sources.md](https://wiki.jamtronix.com/tg77/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
