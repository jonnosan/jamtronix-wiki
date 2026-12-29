# Alesis D4 and DM5

| ID | Item | Value |
|---|---|---|
| I1 | Maker | Alesis |
| I2 | Model(s) covered | the **D4** (1991), a 1U drum module with 12 trigger inputs and 21 drum sets, and the **DM5** (1995, Alesis's product code D5), the same design with better DACs, a second ASIC and larger sound ROMs. Both share the [HR-16](https://wiki.jamtronix.com/hr-16/index.md)'s and [SR-16](https://wiki.jamtronix.com/sr-16/index.md)'s 8031 CPU and DM3 sound chip; the [DM Pro](https://wiki.jamtronix.com/dm-pro/index.md) is the next Alesis module |
| I3 | Firmware studied | the **D4's 1.04** was read here (a 65,536-byte image, [R1](https://wiki.jamtronix.com/d4/sources/index.md#R1)); addresses in this folder are for it. Not the DM5: the image holds no DM5 text and no DM5 image was read. Versions from the [D4/DM5 service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=20) (V1.00, 17 Oct 1995): D4 1.01 to 1.04, DM5 1.01 |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | D4 1991: 1.01, the first production software, is dated 15 Sep 1991 (documented); reviewed Nov 1991 (reported: [Sound On Sound](https://www.muzines.co.uk/articles/the-beat-box/7521)). DM5 1995: its 1.01 is dated 22 Sep 1995 (documented) |
| I8 | Latest official firmware | D4 1.04, 19 Mar 1992; DM5 1.01, 22 Sep 1995, as of the service manual (documented: service manual, [D4](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=21), [DM5](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=22)); no later DM5 version found |
| I9 | Program storage | D4: one 27C512 EPROM in a 28-pin socket at U5 (documented); the DM5's software EPROM is U15, type not given; its parts list has one 28-pin socket, position not given ([V2](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#V2)) |
| I10 | Update path | EPROM swap only (inferred); no loader, update message or card is documented ([U1](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#U1)) |
| I11 | Tools to start with | Ghidra's built-in `8051:BE:16` for the 80C31; the D4 image loads flat at `0x0000`, not scrambled (code; [Ghidra quick start](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#ghidra-quick-start)); no emulator of the D4; [MAME alesis](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis.cpp) has the HR-16's board and a partial [DM3AG model](https://github.com/mamedev/mame/blob/master/src/mame/alesis/alesis_a.cpp) (reported); for the SysEx and NRPNs, the editors [Edisyn's D4/DM5 editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/alesisd4), the [JSynthLib AlesisDM5 driver](https://jsynthlib.sourceforge.net/apidocs/org/jsynthlib/synthdrivers/AlesisDM5/package-summary.html) and [suavekeith/Alesis_DM5_Editor](https://github.com/suavekeith/Alesis_DM5_Editor) |
| I12 | Hazards | a received single-drumset dump stores itself over that set at once (documented); OUTPUT+VOICE at power-on erases everything ([K2](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#K2)); NRPN `2F` stores, on the DM5 like STORE ([X17](https://wiki.jamtronix.com/d4/midi-documented/index.md#X17)) |
| I13 | How a custom build gets in | a new 27C512 at U5, undone by refitting the old chip (inferred); save the System (All) dump first ([U2](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md#U2)); no custom program is known |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | complete: the service manual's MIDI implementation (D4 1.04 and DM5 1.01): the SysEx frame, every opcode, the data layouts, the NRPN parameter list and the identity reply | [midi-documented.md](https://wiki.jamtronix.com/d4/midi-documented/index.md) |
| S2 | Undocumented MIDI | none found in the 1.04 code read so far; its SysEx dispatch is not traced, so the reserved opcodes `06`–`1F` and `35`–`3F` are still open | [midi-undocumented.md](https://wiki.jamtronix.com/d4/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level, chips and sockets from the service manual's circuit description and parts lists; the I/O decoding rule, no full memory map | [hardware.md](https://wiki.jamtronix.com/d4/hardware/index.md) |
| S4 | Boot and firmware update | software history with dates; **power-on keys for the self tests and reinitialising**; EPROM swaps only; the 1.04 image's start, test screens and a Ghidra quick start | [boot-and-firmware.md](https://wiki.jamtronix.com/d4/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | battery-backed SRAM only; the drum set, trigger setup, program table and system info layouts, as Alesis documents them | [file-formats.md](https://wiki.jamtronix.com/d4/file-formats/index.md) |
| S6 | Menu map | the DM5's function buttons and pages from its reference manual, the self tests from the service manual; NRPNs move the display and cursor, SysEx `04` writes text on it, nothing reads it back | [menu-map.md](https://wiki.jamtronix.com/d4/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **NRPN editing moves the panel**: a valid NRPN number (`63` = 0, `62` = 00–32) selects the parameter as if from the front panel, the display and cursor follow, and Data Entry, Increment or Decrement then change it. The list includes drumset naming, Store (`2F`) and recall of the factory sets (`30`–`32`) | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=25), [NRPN list](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=27)) |
| F2 | **SysEx `04` writes 32 characters to the LCD** for about five seconds, then the old display returns: a way for a host to show text on the unit | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=30)) |
| F3 | **The identity reply is also sent unasked at power-on**: family `06 00` (D4) or `13 00` (DM5), member `00 00` on the D4 (the DM5's member is not given), then the software version and revision; so a host can learn the model and version just by listening | documented |
| F4 | D4: program in one 27C512 EPROM on an 80C31 at 12 MHz with 8 KB of battery-backed SRAM; the D4's CPU, EPROM, SRAM, DAC and ASIC are all socketed | documented ([parts list](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=16), [sockets](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=17)) |
| F5 | **Hidden service routines**: MIDI+DRUMSET at power-on runs the self test (RAM, ROM checksum, LEDs, MIDI loop-back, outputs, triggers, buttons, DAC trim); the DM5 has a selectable test mode on DRUMSET+GROUP | documented ([service manual](https://www.manualslib.com/manual/1662669/Alesis-D4.html?page=12)) |
| F6 | The trigger inputs are read by software: a successive-approximation ADC built from the 8031's port outputs, buffered and summed through a binary-weighted resistor network into an LM311 comparator, behind two 4051 multiplexers | documented |
| F7 | The DM3 sound chip runs at 12 MHz here, faster than the SR-16's 8 MHz, and extra latches add two address bits per voice to pick one of six mask ROMs; the DM5 does this in its D56IFT ASIC | documented |
| F9 | **1.04 read**: reset jumps to `0x0075`, the serial (MIDI) interrupt is at `0x0023`; the image is not address-scrambled, unlike the [HR-16](https://wiki.jamtronix.com/hr-16/index.md)'s; its text includes the self-test screens at `0x5590` (RAM, EPROM, LEDs, MIDI in/out, DAC offset, check levels, each trigger, each of the four outputs) and the SysEx backup messages | code |
| F8 | No custom firmware or emulator is known; the published editors are [Edisyn's D4/DM5 editor](https://github.com/eclab/edisyn/tree/master/edisyn/synth/alesisd4), the [JSynthLib AlesisDM5 driver](https://jsynthlib.sourceforge.net/apidocs/org/jsynthlib/synthdrivers/AlesisDM5/package-summary.html) and [suavekeith/Alesis_DM5_Editor](https://github.com/suavekeith/Alesis_DM5_Editor). Neither unit is on [altstrument](https://altstrument.org/) or under [awesome-music-gear-firmware: Alesis](https://github.com/Lapin/awesome-music-gear-firmware#alesis), which lists the SR18 only (checked 28 Dec 2026) | reported |

Related: [HR-16](https://wiki.jamtronix.com/hr-16/index.md) and [SR-16](https://wiki.jamtronix.com/sr-16/index.md) (same CPU and sound chip), [DM Pro](https://wiki.jamtronix.com/dm-pro/index.md) (the next Alesis module).

## Sources

[sources.md](https://wiki.jamtronix.com/d4/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
