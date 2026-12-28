# Yamaha RX5

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Yamaha Corporation |
| I2 | Model(s) covered | the **RX5** Digital Rhythm Programmer: 24 internal 12-bit voices, a Waveform Data Cartridge slot (28 more), 12 RAM copies, 24 pads, 12 individual outputs, a RAM4 data cartridge. The **RX11** and **RX15** (1984, per [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymrx15.cpp)) are earlier, different machines and appear only as related models |
| I3 | Firmware studied | none read. The program is on two EPROMs; a third-party dump of both exists in an archive of EPROM images (reported), not read; no version number is known |
| I4 | Units examined | none |
| I5 | Findings as of | 28 Dec 2026 |
| I6 | Study level | documents only |
| I7 | Released | 1986 (documented: the [owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf)'s MIDI chart is dated 1986; reported: [Wikipedia](https://en.wikipedia.org/wiki/Yamaha_RX-5), [Vintage Synth Explorer](https://www.vintagesynth.com/yamaha/rx5)); reviewed April 1987 ([Sound On Sound](https://www.muzines.co.uk/articles/yamaha-rx5/1956), [Music Technology](https://www.muzines.co.uk/articles/yamaha-rx5/1993)) |
| I8 | Latest official firmware | not found |
| I9 | Program storage | Two banked 32 KB program EPROMs, IC21 and IC77 (documented); labelled 512AV100 and 512BV100, both mapped at `0x8000`–`0xFFFF`, ROM #1 at reset ([firmware images](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#firmware-images), [H2](https://wiki.jamtronix.com/rx5/hardware/index.md#H2)); patterns and songs in battery-backed RAM ([P3](https://wiki.jamtronix.com/rx5/hardware/index.md#P3)) |
| I10 | Update path | None known: only replacing the EPROMs changes the program (inferred); the manual gives no update route ([U1](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#U1)); sounds change with the wave cartridge ([U2](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#U2)) |
| I11 | Tools to start with | Ghidra's 6809 setting for the HD63B09E (inferred from the documented CPU, [P1](https://wiki.jamtronix.com/rx5/hardware/index.md#P1)); the circuit diagram gives the whole address map ([memory map](https://wiki.jamtronix.com/rx5/hardware/index.md#memory-map), documented); [jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom) and [gligli/rx5usb](https://github.com/gligli/rx5usb) for wave cartridges (reported); no emulator known, nor of the YM3907 and YM3908 ([F2](#F2)) |
| I12 | Hazards | A received bulk dump erases all memory first (documented); with Receive Bulk set ([midi-documented.md](https://wiki.jamtronix.com/rx5/midi-documented/index.md#D12)); ACCENT 1 at power-on reloads the preset patterns and songs ([K1](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#K1)); -1/NO + +1/YES + START initialises everything ([K2](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md#K2), reported) |
| I13 | How a custom build gets in | New EPROMs in place of IC21 and IC77 (inferred); refitting the originals undoes it (inferred); whether they are socketed is not stated; [MaxPastushkov/RXProg](https://github.com/MaxPastushkov/RXProg) replaces the SRAM, not the program (reported) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: Yamaha's MIDI jobs and chart restated (notes in two modes, program change, song select, clock, bulk dump and request); the SysEx bytes are not published in the manual | [midi-documented.md](https://wiki.jamtronix.com/rx5/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found; the bulk dump format is unpublished | [midi-undocumented.md](https://wiki.jamtronix.com/rx5/midi-undocumented/index.md) |
| S3 | Hardware and memory map | **CPU, chips and the full address map** from Yamaha's overall circuit diagram | [hardware.md](https://wiki.jamtronix.com/rx5/hardware/index.md) |
| S4 | Boot and firmware update | power-on keys (preset reload documented, full reset reported), cartridge check; EPROM swaps only | [boot-and-firmware.md](https://wiki.jamtronix.com/rx5/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | the Waveform Data Cartridge's header and 32-byte voice records, from owners' tools; data cartridge and tape jobs | [file-formats.md](https://wiki.jamtronix.com/rx5/file-formats/index.md) |
| S6 | Menu map | modes and jobs from the owner's manual, MIDI jobs one by one; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/rx5/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **A Hitachi HD63B09E (6809) runs it**, with two banked 32 KB program EPROMs at `0x8000`–`0xFFFF`, three 8 KB RAMs from `0x2000`, a 4 KB cartridge window at `0x1000` and all I/O in page 0: the YM3802 MIDI chip at `0x00`, two YM3907 sound chips at `0x20` and `0x40`, the LCD at `0x60`, the slider ADC, and the cartridge, switch and LED latches at `0xC0`–`0xDF` | documented ([RX5 overall circuit diagram](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha-rx5-service-manual.pdf)) |
| F2 | The sound side is Yamaha's own: **two YM3907 ("ADG") and one YM3908 ("WDP")**, two 1-Mbit wave mask ROMs, and **twelve YM3014 DACs**, one per output channel. No emulation of the YM3907 or YM3908 is known | documented (circuit diagram); emulation not found |
| F3 | **The Waveform Data Cartridge format is decoded by owners**: 128 KB banks with a short header, a voice count and 32-byte voice records (pitch, 8- or 12-bit flag, loop, start, loop and end addresses, envelope, bend, level, output channel, six-character name) and two checksums; [gligli/rx5usb](https://github.com/gligli/rx5usb) is a programmable cartridge and [jacobvosmaer/rx5rom](https://github.com/jacobvosmaer/rx5rom) builds and splits images | reported |
| F4 | **ACCENT 1 held at power-on** reloads the preset patterns (00–54) and songs (00–02); a full initialise with **-1/NO, +1/YES and START** held at power-on is reported by [Polynominal](https://www.polynominal.com/site/studio/gear/drum/yamaha_rx5/yamaha_rx5.html) | documented ([owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf)); the reset reported |
| F5 | MIDI job #09 **sends a bulk dump request** and waits; job #10 sends. Both need the device number (job #08) on; a received bulk dump erases all memory first. The SysEx bytes are not printed in the owner's manual | documented ([owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf)) |
| F6 | In **tunable note** mode each MIDI channel plays one voice chromatically over notes 36–96, and program change is recognised (choosing the voice, inferred); in note number mode each note plays its assigned voice (0–127) | documented ([owner's manual](https://usa.yamaha.com/files/download/other_assets/3/317313/RX5E.pdf)) |
| F7 | [MaxPastushkov/RXProg](https://github.com/MaxPastushkov/RXProg) replaces the RX5's, RX11's or RX15's SRAM with an STM32 so the memory can be read and written over USB; [MaxPastushkov/rx5cart](https://github.com/MaxPastushkov/rx5cart) is an untested RAM4 replacement | reported |

Related: the [TX16W](https://wiki.jamtronix.com/tx16w/index.md) and [A5000](https://wiki.jamtronix.com/a5000/index.md), later Yamaha samplers; the RX5's 63B09E is the same CPU family as the TX16W's filter processor. Of the RX family, [MAME](https://github.com/mamedev/mame/blob/master/src/mame/yamaha/ymrx15.cpp) has an RX15 skeleton (HD6303X and the YM2154 "RYP4" sound chip), so the RX15 is a different design from the RX5 (inferred).

## Sources

[sources.md](https://wiki.jamtronix.com/rx5/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
