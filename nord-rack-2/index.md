# Clavia Nord Rack 2 (Nord Lead 2 family)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Clavia DMI AB, Sweden (now Nord Keyboards) |
| I2 | Model(s) covered | the Nord Rack 2 and its keyboard twin the Nord Lead 2 (1997), virtual analogue, 16 voices, four parts; and their successors the Nord Lead 2X and Nord Rack 2X (2003), 20 voices, more memory, no card slot, which is where most hardware facts here come from |
| I3 | Firmware studied | none read. Nord Lead 2 OS 1.06 is the last (Clavia); the 2X image named by [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp) and read by [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md); addresses here are for that 2X image |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | Nord Lead 2 1997 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Nord_Lead)); Nord Lead 2X 2003 (documented: [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)) |
| I8 | Latest official firmware | Nord Lead 2 and Rack 2: OS 1.06, dated 1 January 2003 by Clavia, sold as a replacement chip and now out of stock (documented: [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)); 2X: final OS 1.00, no updates (documented: [Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2x/downloads)); Clavia gives 1 January 2003 on both pages, so the date is likely a placeholder (inferred) |
| I9 | Program storage | Nord Lead 2: an OS chip Clavia sold as a swap-in "EEPROM" (documented); 2X: a 512 KB ROM (reported); see [V1](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#V1) |
| I10 | Update path | Chip replacement only (documented); no MIDI or card update is documented for any model ([U1](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | CPU32 (68331) and DSP56300 disassembly for the 2X (reported); [Gearmulator](https://github.com/dsp56300/gearmulator)'s Nodal Red 2x runs the stock 2X OS (reported); no emulator for the Nord Lead 2 is confirmed |
| I12 | Hazards | Bank dumps replace a whole bank without asking (documented); the OS chip must be pulled and refitted, so socket wear and static ([U2](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#U2), inferred) |
| I13 | How a custom build gets in | A reprogrammed OS chip in the socket (inferred); undone by refitting the original chip (inferred); see [U2](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md#U2) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for what Clavia publishes: CCs for every knob, patch, percussion-kit and performance dumps and their requests, the all-controllers request | [midi-documented.md](https://wiki.jamtronix.com/nord-rack-2/midi-documented/index.md) |
| S2 | Undocumented MIDI | for the 2X, from [Gearmulator's firmware analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md): message types the OS takes beyond the manual, and parameters a dump can't change | [midi-undocumented.md](https://wiki.jamtronix.com/nord-rack-2/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the 2X's chips, clocks and memory map from [The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/claudia/n2x/n2xLib) and [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp); the Nord Lead 2's DSPs reported only | [hardware.md](https://wiki.jamtronix.com/nord-rack-2/hardware/index.md) |
| S4 | Boot and firmware update | the 2X's ROM-to-RAM boot; the chip-swap update | [boot-and-firmware.md](https://wiki.jamtronix.com/nord-rack-2/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | patch and performance dump layout; the PCMCIA card and the 2X's EEPROM, not decoded | [file-formats.md](https://wiki.jamtronix.com/nord-rack-2/file-formats/index.md) |
| S6 | Menu map | the play modes, Shift functions and Special pages from Clavia's manuals; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/nord-rack-2/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The 2X is a 68331 with two DSP56362s**: 512 KB ROM, 256 KB RAM, user memory in a 64 KB serial EEPROM; the DSPs on the 68331's bus at `200000` | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x), [MAME](https://github.com/mamedev/mame/blob/master/src/mame/skeleton/nordlead.cpp)) |
| F2 | **The stock 2X OS runs in emulation**: [Gearmulator](https://github.com/dsp56300/gearmulator)'s Nodal Red 2x boots an owner's 2X image on emulated 68331 and DSPs | reported ([The Usual Suspects](https://theusualsuspects.io/technical/nodalred2x)) |
| F3 | **The 2X OS takes more SysEx than Clavia lists**: per-part dumps (`33`–`36`), a second multi-dump type (`3D`), and a request (`1C`) that makes it send a part's controllers as CCs | reported ([Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| F4 | **No SysEx sets master tune or the MIDI system settings** on the 2X: a multi dump restores eight system bytes after it is copied in | reported ([Gearmulator's analysis](https://github.com/dsp56300/gearmulator/blob/main/doc/n2x_firmware_sysex_analysis.md)) |
| F5 | The Nord Lead 2's OS was only ever updated by swapping a chip; 1.06 is the last | documented ([Nord Keyboards](https://www.nordkeyboards.com/legacy-products/nord-lead-2/downloads)) |
| F6 | No custom firmware is known for the Nord Lead 2 family; [altstrument](https://altstrument.org/) lists only later Nords, and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) has no Clavia heading | reported (both lists, 28 Dec 2026) |

Relatives: the [Access Virus](https://wiki.jamtronix.com/virus/index.md) and [Microwave II](https://wiki.jamtronix.com/microwave/index.md) are on the same DSP family; the Microwave II has the same 68331 host CPU.

## Sources

[sources.md](https://wiki.jamtronix.com/nord-rack-2/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
