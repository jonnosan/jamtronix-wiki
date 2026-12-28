# Roland JP-8080 (JP-8000 family)

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Roland Corporation |
| I2 | Model(s) covered | the JP-8080, a 6U rack and desktop virtual analogue synth with a vocoder and external input (1998), and its keyboard predecessor the JP-8000 (1996), which shares the sound engine on one fewer DSP |
| I3 | Firmware studied | **JP-8000 1.05 read** (512 KB, the main target) and **JP-8080 1.04 read** (917,504 bytes, cross-checked): one firmware family with the same codename, strings and self-test; addresses in this folder are the JP-8000 1.05 image's unless marked, and those credited to [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib) are its; builds in [sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md#firmware-builds-read) |
| I4 | Units examined | none |
| I5 | Findings as of | 29 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | JP-8000 1996, JP-8080 1998 (reported: [Wikipedia](https://en.wikipedia.org/wiki/Roland_JP-8000)) |
| I8 | Latest official firmware | JP-8000: operating system 1.05, an SMF update from Roland (documented: [Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)); JP-8080: 1.04 is the newest named (reported: [jp8080-plugin](https://github.com/williamhayesyoung/jp8080-plugin)); no Roland update found |
| I9 | Program storage | One plain program image at address 0: 512 KB on the JP-8000; on the JP-8080 a 917,504-byte image (code) in 1 MB of program space (reported), so whether the top 128 KB is blank or was not read is open; the self-test names a flash ROM (code); see [V1](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#V1) |
| I10 | Update path | JP-8000: an SMF of SysEx played into MIDI In (documented); in the boot code, an updater takes the OS in DT1 framing `F0 41 dev 00 06 12` into RAM at `0x210000`, under `0x80000` bytes on the JP-8000, with a byte checksum (code: [U4](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#U4), [U5](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#U5)); how it is entered, whether the JP-8080 build has it, and whether a failed update can be redone, are open; JP-8080: no update published ([U2](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | H8/300H disassembly, advanced mode, big-endian, for the H8/3002 (reported); [Ghidra](https://github.com/NationalSecurityAgency/ghidra)'s H8 support decompiles it (code); `h8300-elf` with `-mh` to build; [Gearmulator](https://github.com/dsp56300/gearmulator)'s JE-8086 runs both models' stock program on an H8/300H core and emulated ESP chips (reported) |
| I12 | Hazards | A received bulk dump replaces the user area (documented); factory reset erases it ([K1](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#K1), documented); the factory test has a destructive Factory Preset/Reset page ([K4](https://wiki.jamtronix.com/jp-8080/menu-map/index.md#K4), code); the OS updater shares DT1's framing and its screens warn it erases user data ([X3](https://wiki.jamtronix.com/jp-8080/midi-undocumented/index.md#X3), code); memory is battery-backed SRAM ([P4](https://wiki.jamtronix.com/jp-8080/hardware/index.md#P4), documented) |
| I13 | How a custom build gets in | Feasible in principle, not done; a plain image with no encryption or signature seen, an updater that takes a new OS over MIDI, and a known CPU (reported); the update stream's layout and checksum are not worked out, recovery from a failed update is not established, and no image was built ([CF1](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#CF1)–[CF5](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md#CF5)); no custom firmware exists for either (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete for the JP-8080: Roland's MIDI implementation 1.00 with the address map (system, temporary performance, user patches and performances, motion data), RQ1 and DT1, the Identity Reply, CCs, clock; the code's receiver headers, Device ID use and RQ1 replies agree with it | [midi-documented.md](https://wiki.jamtronix.com/jp-8080/midi-documented/index.md) |
| S2 | Undocumented MIDI | from the code: the OS updater on DT1's framing; no display read or key press exists; where the JP-8080 keeps its system parameters in RAM, from [Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.cpp) | [midi-undocumented.md](https://wiki.jamtronix.com/jp-8080/midi-undocumented/index.md) |
| S3 | Hardware and memory map | CPU an H8/3002, H8/300H family (reported); a memory map from the JP-8000 1.05 code (vectors, ROM tables, MIDI buffers, key-matrix latch, OS buffer, panel and LCD) beside [Gearmulator](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/je8086/jeLib)'s; the ESP chips from [The Usual Suspects](https://theusualsuspects.io/technical/je8086), their instruction set from [giulioz's 39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps) and Gearmulator's [ESP interpreter](https://github.com/dsp56300/gearmulator/tree/main/source/ronaldo/custom_chips/esp); the ESP programs not analysed | [hardware.md](https://wiki.jamtronix.com/jp-8080/hardware/index.md) |
| S4 | Boot and firmware update | the boot path and self-test, the factory test's two power-on key combinations (as key-matrix positions), the built-in SysEx updater, custom-firmware feasibility; the JP-8000's SMF update | [boot-and-firmware.md](https://wiki.jamtronix.com/jp-8080/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | patch and performance sizes, SmartMedia cards; not decoded | [file-formats.md](https://wiki.jamtronix.com/jp-8080/file-formats/index.md) |
| S6 | Menu map | the JP-8080's play pages, the eight EDIT groups and the factory reset, from Roland's manual; the self-test and the factory test's pages from the code; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/jp-8080/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **Sound is made by Roland's ESP chips** (Toshiba-made TC170C140), four on the JP-8000 and five on the JP-8080, under a Hitachi H8/3002 at 16 MHz; nothing else in the voice is a standard part | reported ([Gearmulator](https://github.com/dsp56300/gearmulator/blob/main/source/ronaldo/je8086/jeLib/je8086.h), [39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps)) |
| F2 | **The ESP has been reverse-engineered to bit accuracy**: from die images and by driving the chip's test routines, giulioz and The Usual Suspects worked out its instruction set; the stock program now runs in [Gearmulator](https://github.com/dsp56300/gearmulator)'s JE-8086 and in a browser ([giulioz/je8086-web](https://github.com/giulioz/je8086-web)) | reported ([39C3 talk](https://media.ccc.de/v/39c3-from-silicon-to-darude-sand-storm-breaking-famous-synthesizer-dsps), [Hackaday](https://hackaday.com/2025/12/29/39c3-recreating-sandstorm)) |
| F3 | **Every parameter is addressable by Roland DT1 SysEx**: model ID `00 06`, an address map from system settings to motion data, and an Identity Reply with family `06 01` | documented ([JP-8080 owner's manual](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf)) |
| F4 | The JP-8000's operating system was updated by Roland as a standard MIDI file (1.05, the last) | documented ([Roland](https://www.roland.com/us/support/by_product/jp-8000/updates_drivers/)) |
| F5 | The JP-8080 has a second MIDI input, REMOTE KBD IN, that plays the arpeggiator and RPS like the panel and always takes SysEx | documented ([owner's manual](https://static.roland.com/assets/media/pdf/JP-8080_OM.pdf)) |
| F6 | No custom firmware is known; [altstrument](https://altstrument.org/) has no JP entry and [awesome-music-gear-firmware](https://github.com/Lapin/awesome-music-gear-firmware#roland)'s Roland heading has none | reported (both lists, 28 Dec 2026) |
| F7 | **A factory test opens with keys held at power-on**: MIDI, switch and LED, bend, ribbon, A/D, hold, LCD and sound tests, card and input on the JP-8080, and a destructive factory reset page; two key combinations, known as key-matrix positions, not yet as buttons | code |
| F8 | **An OS updater is built into the JP-8000's boot code**, taking the new OS in Roland's DT1 framing, `F0 41 dev 00 06 12`, under 512 KB with a byte checksum (whether the JP-8080 build has it was not checked); no encryption or signature was seen in the image, so a custom build looks feasible, but the stream layout is not worked out | code; the feasibility inferred |
| F9 | **No remote panel**: the LCD's data port is write-only and no message reads the display or presses a key | code |

Relatives: the [Access Virus](https://wiki.jamtronix.com/virus/index.md), [Nord Rack 2](https://wiki.jamtronix.com/nord-rack-2/index.md) and [Microwave II](https://wiki.jamtronix.com/microwave/index.md) are the same era's virtual analogue racks, all on Motorola DSPs rather than custom chips.

## Sources

[sources.md](https://wiki.jamtronix.com/jp-8080/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
