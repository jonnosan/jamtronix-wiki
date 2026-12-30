# SP-12

| ID | Item | Value |
|---|---|---|
| I1 | Maker | E-mu Systems |
| I2 | Model(s) covered | the SP-12 sampling drum machine and the SP-12 Turbo (more sample and sequence memory, by a factory kit). The [SP-1200](https://wiki.jamtronix.com/sp-1200/index.md) followed it |
| I3 | Firmware studied | OS 2.6 (Turbo), dated 1/20/87, two EPROM images, 16 KB and 8 KB; and E-mu's debug EPROM, a 32 KB image whose text reads Diagnostic 1.8 ([R1–R3](https://wiki.jamtronix.com/sp-12/sources/index.md#firmware-builds-read)). Addresses in this folder are for 2.6 as the Z80 sees it. Hardware also from E-mu's service manual (version 1.1, 1985); the panel and MIDI as documented from the owner's manual (version 2.3, 1985) |
| I4 | Units examined | none |
| I5 | Findings as of | 30 Dec 2026 |
| I6 | Study level | firmware read |
| I7 | Released | shown as "Drumulator II" in February 1985 and launched at the summer NAMM show of 1985; replaced by the SP-1200 in August 1987 (reported: [Wikipedia](https://en.wikipedia.org/wiki/E-mu_SP-12); [Sound On Sound, Sep 2002](https://www.soundonsound.com/music-business/30-years-emu)) |
| I8 | Latest official firmware | not found. 2.4 added JL Cooper MIDIdisk support by May 1986 (reported: [Electronics & Music Maker, May 1986](https://www.muzines.co.uk/articles/emulator-sp12-updates/1684)); owners name 2.6 as an EPROM upgrade from 2.4 (reported: [SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html)); the 2.6 image read here is dated 1/20/87 and carries a 1985 copyright (code) |
| I9 | Program storage | 24 KB of program EPROM on the main board (documented: [service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)); owners describe an OS upgrade as two chips ([V1](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#V1), reported); sequences and user sounds in battery-backed RAM ([P3](https://wiki.jamtronix.com/sp-12/hardware/index.md#P3)) |
| I10 | Update path | New program EPROMs, with no loader (documented); owners name 2.6 as an EPROM upgrade from 2.4 ([U1](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#U1), reported: [SP-1200 owners' forum](https://www.tapatalk.com/groups/sp1200/sp-12-os-upgrade-t1187.html)) |
| I11 | Tools to start with | Ghidra's built-in Z80, the two 2.6 images at `0x0000` and `0x4000` ([J1–J3](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#ghidra-quick-start), code); E-mu's debug EPROM runs 17 hardware tests from IC114 ([V2](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#V2), documented); [SP12 Sound ROM Creator Tools](https://zine.r-massive.com/?p=5771) for the sound ROMs (reported); the [Lemus em-drums-12](https://github.com/lemus-dev/lemus/tree/main/machines/sp12) plug-in runs OS 2.6 on an emulated board (reported) |
| I12 | Hazards | not known: no harmful message or power-on key is recorded; see [boot sequence](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#boot-sequence); the MIDI protocol of the [SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/) is not published |
| I13 | How a custom build gets in | New program EPROMs (inferred); refitting the originals undoes it (inferred); the debug EPROM shows the board boots other code from IC114 ([B1](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md#B1), documented) |

## Status

| ID | Part | Status | File |
|---|---|---|---|
| S1 | Documented MIDI | partial: channel, modes, note map and pitch keys from the owner's manual; no chart or SysEx in the documents read | [midi-documented.md](https://wiki.jamtronix.com/sp-12/midi-documented/index.md) |
| S2 | Undocumented MIDI | a SysEx receive path in 2.6 that checks E-mu's ID `18`, command set not traced (code); Song Select picks a song (code); a Mac librarian's MIDI transfers are reported, their protocol not found | [midi-undocumented.md](https://wiki.jamtronix.com/sp-12/midi-undocumented/index.md) |
| S3 | Hardware and memory map | block level from the service manual; the program map and the I/O ports of the panel, CTC and SIO from 2.6 (code) | [hardware.md](https://wiki.jamtronix.com/sp-12/hardware/index.md) |
| S4 | Boot and firmware update | program in EPROMs; updates by chip swap; **E-mu's debug EPROM with 17 tests**; a Ghidra quick start for 2.6 | [boot-and-firmware.md](https://wiki.jamtronix.com/sp-12/boot-and-firmware/index.md) |
| S5 | File and filesystem formats | cassette and Commodore 1541 disk; the sound-ROM layout, reported by [R-Massive](https://zine.r-massive.com/?p=5771) | [file-formats.md](https://wiki.jamtronix.com/sp-12/file-formats/index.md) |
| S6 | Menu map | modules, functions and Special functions from the owner's manual; the debug EPROM's tests from the service manual; no script can navigate it | [menu-map.md](https://wiki.jamtronix.com/sp-12/menu-map/index.md) |

## Main findings

| ID | Finding | Tag |
|---|---|---|
| F1 | **E-mu's debug EPROM**: fitted in place of the program chip IC114, it boots on a minimum of parts and offers 17 numbered tests, from buttons and sliders to CTC, SIO, sound memory, MIDI, cassette, SMPTE, the battery-backed memory, DAC trim and the Commodore disk port | documented ([E-mu, SP-12 service manual 1.1, 1985](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)) |
| F2 | The SP-12 stores to a Commodore 1541 floppy drive by behaving as a Commodore 64 on the Commodore serial bus, and to cassette at 2400 baud through its SMPTE circuit | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)) |
| F3 | A Z80A at 3.3 MHz with 24 KB of program EPROM and battery-backed RAM; the factory sounds are in ROM, users' samples in battery-backed static RAM | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)) |
| F4 | Each factory sound is stored as an 8-bit high byte in one ROM and a 4-bit nibble in another, three bytes for two samples; replacement sound ROMs have been made with tools that encode WAV files | documented ([service manual](https://web.archive.org/web/20240702212643/https://www.theemus.com/documentation/sp12/SP12_Service_Manual.pdf)); reported ([R-Massive](https://zine.r-massive.com/?p=5771)) |
| F5 | The [SP-12 Librarian](http://www.watersedgesoftware.com/05Solutions/SP-12Librarian/) for the Mac saves and loads sounds and sequences over MIDI and can set ROM sounds' tuning and decay beyond the panel's range; the protocol is not published | reported |
| F6 | Sources disagree on the sample memory (1.2 s by E-mu's service manual, just under 2 s by a 1986 review, 2.2 s by Wikipedia; 5 s with the Turbo) and on the rate: 27,500 samples a second in [E-mu's owner's manual 2.3](https://web.archive.org/web/20061008234008/http://www.emulatorarchive.com/assets/PDF/SP-12%20User%20Manual.pdf), which measures its truncation and loop times by it (documented); 26.04 kHz by most others, and 27.5 kHz for the factory ROMs by [R-Massive](https://zine.r-massive.com/?p=5771) (reported) | documented; reported |
| F7 | **SysEx in 2.6**: the MIDI parser takes `F0`, checks the next byte for E-mu's ID `18` and moves to a receive state machine; its command set is not traced, and no SysEx sending was found | code |
| F8 | Notes 36–67 play the 32 sound locations and 68–83 are the pitch keys, which bears out C1 = note 36 in the manual's map; CC `7B`–`7D` set the mode; Song Select below 100 picks a song | code |
| F9 | No test or service menu was found in 2.6; service is by E-mu's debug EPROM in the program socket, and the image read reports itself as Diagnostic 1.8, where the service manual describes 1.6 | code; documented |

Related: [SP-1200](https://wiki.jamtronix.com/sp-1200/index.md), which imports SP-12 tapes and shares its playback circuit.

Across models: [E-mu samplers compared](https://wiki.jamtronix.com/topics/compare-emu-emulators/index.md); [sampler disk formats and their tools](https://wiki.jamtronix.com/topics/topic-sampler-disk-formats/index.md).

## Sources

[sources.md](https://wiki.jamtronix.com/sp-12/sources/index.md). Provenance tags are explained in the [top-level README](https://wiki.jamtronix.com/about/index.md#provenance).
