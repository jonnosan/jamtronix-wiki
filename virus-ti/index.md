# Access Virus TI, TI2 and Snow

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Access Music Electronics, Germany |
| I2 | Model(s) covered | the Virus TI (Desktop, 61-key Keyboard and 37-key Polar), the Virus TI Snow (a small desktop) and the Virus TI2 (Desktop, Keyboard and Polar), which take one update package (forms reported, [Wikipedia](https://en.wikipedia.org/wiki/Access_Virus)); the TI and TI2 run the same DSP image, the Snow its own. The earlier Virus A, B, C, Rack, Rack XL and Classic are on their own page, [Access Virus](https://wiki.jamtronix.com/virus/index.md) |
| I3 | Firmware studied | **the OS 5.1.7.00 USB update package read**: its three DSP programs decoded and disassembled. It holds no code for the control microcontroller, so that half was not read; addresses in this folder are for the 5.1.7.00 DSP image of the TI and TI2 |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | the TI in November 2005, the Snow in February 2008, the TI2 in 2009 (reported, [Wikipedia](https://en.wikipedia.org/wiki/Access_Virus), [Sweetwater](https://www.sweetwater.com/insync/updates-upgrades-277/)) |
| I8 | Latest official firmware | not confirmed; 5.1.7.00 is the build read, and only older OS versions are described in public sources |
| I9 | Program storage | The control MCU keeps its OS in its own flash, not in the package; the package carries three 1 MiB DSP boot images and preset banks (code: [V1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#V1), [T3](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T3)); where the unit keeps them was not examined |
| I10 | Update path | A USB update package for Access's Control Center software; three nested IFF layers around the DSP images (code: [T1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T1)); how the unit installs and checks it was not examined ([U1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | DSP56300 disassembly once the package is unpacked (code), with our [quick start](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#ghidra-quick-start) and [labels file](https://github.com/jonnosan/jtx-undocumented-midi-details/blob/main/virus-ti/ghidra-labels.csv); the layers are in [T1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T1)–[T4](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T4); [Gearmulator](https://github.com/dsp56300/gearmulator)'s OsTIrus runs the stock DSP programs with the control MCU's side rewritten in C++ (reported) |
| I12 | Hazards | not known; how an update is checked and written, and whether a failed one can be redone, were not examined ([U1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#U1)) |
| I13 | How a custom build gets in | not known; the DSP image decodes and re-packs (code), but the record checksum and the update's integrity check are open, and a whole-unit build would also need the control MCU's flash, which the package lacks; running the stock firmware on a host, as OsTIrus does, is the practical route ([CF1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#CF1)–[CF3](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#CF3), inferred) |

The update package carries no control-MCU code, so what this folder says about the MCU's MIDI and USB handling is
reported from [Gearmulator](https://github.com/dsp56300/gearmulator)'s C++ reimplementation of that MCU, not read from
Access's own code; "code" here means the DSP image in the package.

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | none found for the TI: no Access SysEx document for it was read; the frame and message numbers it shares with the classic models are on the [Access Virus](https://wiki.jamtronix.com/virus/midi-documented/index.md) page, and how OS 5.1.7.00 handles them is from [Gearmulator](https://github.com/dsp56300/gearmulator) | [midi-documented.md](https://wiki.jamtronix.com/virus-ti/midi-documented/index.md) |
| S2 | Undocumented MIDI | two extended parameter pages, live-edit bytes, unnamed control parameters, TI-only globals and the DSP's messages to the host, from [Gearmulator](https://github.com/dsp56300/gearmulator) and [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex); no remote panel in the stock protocol, though a hidden message in the control MCU's code, which was not read, can't be ruled out | [midi-undocumented.md](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md) |
| S3 | Hardware and memory map | the DSP's memory and I/O from its code; the control MCU's mailboxes from [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex); no schematic or service manual | [hardware.md](https://wiki.jamtronix.com/virus-ti/hardware/index.md) |
| S4 | Boot and firmware update | the update package's three layers, the DSP boot image and boot stream, custom-firmware feasibility; the install procedure not examined | [boot-and-firmware.md](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the update package's members: display images, DSP firmwares, preset records, updater assets | [file-formats.md](https://wiki.jamtronix.com/virus-ti/file-formats/index.md) |
| S6 | Menu map | not mapped: the panel is run by the control MCU, whose code is not in the package; a script can't navigate it | [menu-map.md](https://wiki.jamtronix.com/virus-ti/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **The update package carries no control-MCU code**: its 52 members are 43 display images, three DSP firmwares (TI, TI2, Snow) and six updater assets; the MCU keeps its OS in its own flash ([V1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#V1)) | code (OS 5.1.7.00) |
| F2 | **The DSP image is the classic Virus boot stream in a new wrapper**: three nested IFF layers unpack to a 1 MiB image, a short boot program plus host-port chunks with the same commands `0`–`4` as the A to C ([B3](https://wiki.jamtronix.com/virus/boot-and-firmware/index.md#B3)); the DSP enters at P:`0x0D0C` ([T1](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T1)–[T4](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T4)) | code; the classic commands reported ([dsp563c/dsp563c-tools](https://github.com/dsp563c/dsp563c-tools)) |
| F3 | **The TI and TI2 run one DSP image**, byte for byte; the Snow has a separate DSP firmware, and whether it differs in engine code or only in tables was not worked out ([T5](https://wiki.jamtronix.com/virus-ti/boot-and-firmware/index.md#T5)) | code |
| F4 | **The synthesis engine runs from external memory**: 384 functions, 10,433 instructions; the start-up code sets the address attribute registers and jumps to P:`0x51F8F`, in unified external SRAM from `0x40000` ([A1](https://wiki.jamtronix.com/virus-ti/hardware/index.md#A1), [A2](https://wiki.jamtronix.com/virus-ti/hardware/index.md#A2)) | code |
| F5 | **No remote panel in the stock protocol**: no message returns the display or presses a key ([H2](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#H2)), though a hidden message in the control MCU's code, which was not read, can't be ruled out; a factory or test mode can't be judged without the control MCU's code ([H1](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#H1)) | code (the DSP image); reported ([Gearmulator](https://github.com/dsp56300/gearmulator), [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| F6 | **Undocumented SysEx is present**: parameter pages `6E` and `6F`, live-edit bytes, unnamed control parameters, a block of TI-only globals and a preset-format upgrade back-channel from the DSP ([X1](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#X1)–[X6](https://wiki.jamtronix.com/virus-ti/midi-undocumented/index.md#X6)) | reported ([Gearmulator](https://github.com/dsp56300/gearmulator), [redconfetti/access-virus-ti-sysex](https://github.com/redconfetti/access-virus-ti-sysex)) |
| F7 | **The stock DSP programs run in emulation**: [Gearmulator](https://github.com/dsp56300/gearmulator)'s OsTIrus runs them with the control MCU rewritten in C++; its container decoder and loader are the reference for the package format | reported ([Gearmulator](https://github.com/dsp56300/gearmulator)) |
| F8 | No custom firmware for the TI is known; [altstrument](https://altstrument.org/) and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware) have no Access entry | reported (both lists, 28 Dec 2026) |

Relatives: the classic [Access Virus](https://wiki.jamtronix.com/virus/index.md) (A, B, C, Rack, Rack XL, Classic) has the same SysEx frame and DSP boot commands on one 8051-family microcontroller and one DSP56300-family chip; the [Microwave II](https://wiki.jamtronix.com/microwave/index.md), [Nord Rack 2](https://wiki.jamtronix.com/nord-rack-2/index.md) and [Novation A-Station](https://wiki.jamtronix.com/a-station/index.md) run on the same DSP family.

## Sources

[sources.md](https://wiki.jamtronix.com/virus-ti/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
